#!/usr/bin/env python3
"""
cover_page.py — the online edition's metadata page, put in front of the article's PDF (MB, 03.10.2026).

    python3 cover_page.py volumes/<vol>/srom_master_v3.csv <article_id> <article.pdf> --out <dir> [--proof]
        → <dir>/<pdf_file>   cover page + the article, ready to upload
    python3 cover_page.py volumes/<vol>/srom_master_v3.csv <article_id> --out <dir> [--proof]
        → <dir>/<article_id>_okladka.pdf   the cover page alone, to look at

One source: the master CSV row (master_schema.md). No InDesign: PyMuPDF draws the page at the journal's trim size
(165 × 235 mm) on MB's template 2 grid (SROM_okladka_szablon_MB2.idml, 07.10.2026) in design B (MB 21.10.2026): the
website's typography and red, all other type 88 % black = RGB 66 66 65, so it reads as a digital add-on, not a printed
page. Faces by role, as on studiaromologica.pl (spec: srom-produkcja docs/COVER-PAGE-DESIGN-SPEC.md):
  Epilogue Regular/SemiBold — titles, names, all running text; Fraunces 9pt Regular/Italic — the English title and titles
  of works (italic, Kanon); IBM Plex Mono Medium — labels in caps tracked .14 em, and the identifier block.
The fonts are in assets/cover/fonts (OFL). MuPDF ignores CSS letter-spacing, so the tracked labels use SROMLabelMono-Medium
(Plex Mono Medium + 140 units per advance, renamed for the OFL); the Fraunces cuts have their rvrn forms in the cmap, or
the PDF text layer of every Fraunces line is garbled; and the four Epilogue/Fraunces cuts have no 'liga' feature, as MuPDF
writes ligature glyphs into the text layer wrongly (fi → U+FB01, ff → U+0239 „diȹerent”; template 2 had the same). Short words (4 letters or fewer) never end a line of a title.
The final PDF also gets links (DOI, ORCID, licence,
the original's DOI, the journal's site), page labels (cover i; the article keeps its printed page numbers) and the
metadata of pdf_metadata.py (Info dictionary + XMP with PRISM).

Before the cover goes in, the article PDF's text layer is repaired (fix_actualtext.py, pikepdf: InDesign's accent glyphs
read as U+FFFD; the pages render as before, tags kept), and /Lang (the CSV's `language`, else pl) and
ViewerPreferences/DisplayDocTitle are set where the export lacks them (Cowork C6, 06.10.2026). After saving, a
self-check line reads the written file back: U+FFFD left, pages, tagged, /Lang, DisplayDocTitle, DOI in XMP.

File size (MB, 13.10.2026): the cover adds next to nothing. PyMuPDF embeds the fonts anew for every text block (12 full
copies, 1.2 MB); the cover's fonts are therefore cut down to the glyphs used (subset_fonts, on the cover alone: never on
the article, whose fonts and text layer are untouched), and the final save merges identical objects (garbage=4) and packs
the small objects into object streams as InDesign's export does (use_objstms). Checked against the former output on vol. 18
no. 5 (7.39 → 5.91 MB, the original export 5.99 MB): every page renders pixel-identical, content streams, ToUnicode maps
and font programs of the article are byte-identical, same text and character positions (MuPDF and poppler), structure tree,
Info, XMP, links, labels and bookmarks.

Two blocks with fixed edges (MB, 07.10.2026). Header: Polish title at TITLE_Y, citation ending at CITE_BOTTOM; the gaps
between title, English title, authors, translator + original and citation stretch (up to 2×) or shrink (down to ½) so
texts with and without translator lines fill the same block. Authors' e-mails come from volumes/autorzy.tsv (`kontakt`),
matched by ORCID, else by name.
One page, strictly (MB, 04.10.2026): the two abstract blocks (Polish, then English, each with its keywords) are not
frames of a fixed height. The Polish one starts at ABSTRACT_TOP, the English one follows it at the template's gap,
and the English one may grow down to ABSTRACT_BOTTOM (218 mm from the top; the footer starts below it). The keywords stand 14 pt (baseline to baseline) under the last line. The type is
6.8 pt in both (design B; template 2 had 7.2); only if the text still does not fit, both go down to 6.6 pt (never below, never one
without the other). If it does not fit at 6.6 pt, the run stops and names the overflow. The header, footer and leading never change.
Texts without abstracts (reviews, chronicles) get the header alone.

Identifier marks (MB 28.11.2026; spec § Identifier marks): a small monochrome ORCID iD icon before each ORCID, a ROR
icon after each institution that has a ROR ID in volumes/ror.tsv (linked to ror.org), and, for an article whose deposit
carries Crossmark (generate_crossref_xml.crossmark_for: the switch set and its volume not in CROSSMARK_EXCLUDE; on a --proof
always, to show the design), Crossref's "Check for updates" button under the
identifier block, above the title, linked to the Crossmark dialog (domain=pdf, date_stamp = pub_date_online), with the
Crossmark fields in the XMP. The icons are vector PDFs in assets/cover (converted unaltered from the publishers' SVGs; the
ORCID iD recoloured to the ink). The text keeps a run of no-break spaces where an icon goes, so the line breaks around it
and the text layer reads clean; the icon is drawn into that gap after the layout.

A printed field holding a placeholder (10.XXXXX, todo…, TODO) or left empty stops the run, so a page with a fake DOI
is never written; --proof prints it as it stands, marks the page PODGLĄD and names the file *_proof.pdf.
"""
import argparse, csv, html, io, os, re, sys
from datetime import datetime, timezone

import pymupdf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pdf_metadata import build as metadata, licence_name, placeholder  # noqa: E402
import generate_crossref_xml as crossref  # noqa: E402  (ROR map, the Crossmark switch and its PDF link)

MM = 72 / 25.4
W, H = 165 * MM, 235 * MM                      # SROM trim size (InDesign template: 467.72 × 666.14 pt)
# geometry in pt, from MB's template (frames' top-left corners; text frames grow downwards)
LX, TX, RX = 17.0, 70.9, 433.7                 # label column · text column · right edge
LOGO = (320.4, 17.7, 433.7, 63.9)              # x0 y0 x1 y1
INFO_Y, TITLE_Y, CITE_BOTTOM, ABSTRACT_TOP = 18.9, 83.8, 269.7, 283.3
FOOT_DATES, FOOT_LIC, OA = 629.3, 640.5, (17.0, 639.8, 62.2, 656.1)
BAR = 4.25                                     # red bars at both edges, full height
GAP = {"title_en": 14, "author": 8.3, "author2": 6, "translator": 9, "cite": 10.1,
       "abstract": 13.6, "abstract_en": 13.4}  # least gap, frame to frame; header gaps stretch up to 2×
ABSTRACT_BOTTOM = 218 * MM                     # the English abstract may grow down to here (MB, 04.10.2026)
ABSTRACT_LEAD, KEYWORDS_GAP = 9.6, 4          # pt: leading of the abstracts; extra space above the keywords line
ABSTRACT_SIZES = (6.8, 6.6)                    # pt, both abstracts; 6.6 only when 6.8 does not fit. Epilogue 6.8 = template 2's
                                               # Plex Sans 7.2 in x-height and set width, so the page holds the same text
RED = (223 / 255, 38 / 255, 30 / 255)          # the website's red #DF261E (MB 21.10.2026; template 2 had RGB 227 0 11)
INK = "#424241"                                # 88 % black (CMYK 0 0 0 88 → RGB 66 66 65, InDesign's conversion)
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "cover")
FONT_DIRS = [d for d in (os.environ.get("SROM_FONT_DIR"), os.path.join(ASSETS, "fonts")) if d]
FONTS = {"normal": "Epilogue-Regular.ttf", "semi": "Epilogue-SemiBold.ttf", "serif": "Fraunces9pt-Regular.ttf",
         "serif_it": "Fraunces9pt-Italic.ttf", "mono": "IBMPlexMono-Medium.ttf", "label": "SROMLabelMono-Medium.ttf"}
SITE = "https://studiaromologica.pl"
SEP = "\u00a0\u00a0\u00a0|\u00a0\u00a0 "          # "   |   " as in the template; breaks only after the bar
EMAILS = {}                                    # ORCID or name → e-mail, from volumes/autorzy.tsv (main() loads it)
# type scale, pt (size, leading); design B (MB 21.10.2026)
INFO = (7.5, 10.5)            # Plex Mono Medium: journal · ISSN · pages · DOI
TITLE = (15, 17.5)            # Epilogue SemiBold, red
TITLE_EN = (12, 15)           # Fraunces 9pt Regular
AUTHOR = (11.5, 15)           # name Epilogue SemiBold, red; ORCID and e-mail 7.5 Epilogue
META = (8, 10.5)              # Epilogue: affiliation, translator, original, citation
LABEL, LABEL_IN = 7, 6        # column labels ABSTRAKT / ABSTRACT; inline labels JAK CYTOWAĆ, SŁOWA KLUCZOWE …
ITAL = 1.05                   # Fraunces Italic inside Epilogue (x-height 0.470 vs 0.531 em)
FOOT = (6, 8.5)               # Epilogue
SHORT = 4                     # a title word of this many letters or fewer never ends a line (MB 21.10.2026)
# identifier marks (MB 28.11.2026): small, monochrome, vector
ORCID_ICON = "orcid_id.pdf"   # the iD ring in the ink; "orcid_id_green.pdf" = ORCID's own green (its guidelines prefer it)
ROR_ICON, CROSSMARK_ICON = "ror_icon.pdf", "crossmark_bw_horizontal.pdf"   # ROR in black (MB 28.11.2026)
ICON = {"orcid": (6.5, 7.5), "ror": (7.5, 8)}   # icon height, size of the text it sits in (pt); the ROR icon's own
                                                # white margin included (its letters are about half of it)
ICON_GAP = 2.0                # pt between the icon and the text after it (ORCID) or before it (ROR)
CROSSMARK_W, CROSSMARK_GAP = 62, 6.5   # button width (pt; height follows its 222:48 ratio); gap under the DOI line

# Polish names of the CC 4.0 licences (official Polish translation).
CC_PL = {"by": "Uznanie autorstwa", "by-sa": "Uznanie autorstwa – Na tych samych warunkach",
         "by-nd": "Uznanie autorstwa – Bez utworów zależnych", "by-nc": "Uznanie autorstwa – Użycie niekomercyjne",
         "by-nc-sa": "Uznanie autorstwa – Użycie niekomercyjne – Na tych samych warunkach",
         "by-nc-nd": "Uznanie autorstwa – Użycie niekomercyjne – Bez utworów zależnych"}

CSS = """
@font-face {font-family: epi; src: url(%(normal)s);}
@font-face {font-family: epi6; src: url(%(semi)s);}
@font-face {font-family: fra; src: url(%(serif)s);}
@font-face {font-family: frai; src: url(%(serif_it)s);}
@font-face {font-family: mono; src: url(%(mono)s);}
@font-face {font-family: lab; src: url(%(label)s);}
* {margin: 0; padding: 0; color: #424241;}
body, p {font-family: epi;}
p {margin: 0;}
.nw {white-space: nowrap;}
.red {color: #df261e;}
.n {font-family: epi6;} .s {font-family: fra;} .i {font-family: frai;} .m {font-family: mono;} .l {font-family: lab;}
"""


def esc(s):
    return html.escape(s or "", quote=True)


def nbsp(s):
    """Kanon § 3.3: no line break after one-letter words, s. t. z. nr r. w. sygn. k. and initials, nor before %
    (InDesign does it by GREP style; the cover is not set in InDesign)."""
    s = re.sub(r"(?<![\w.])([aiouwzAIOUWZ]|[stzrwk]\.|nr|sygn\.|[A-ZĄĆĘŁŃÓŚŹŻ]\.) ", "\\1\u00a0", s or "")
    s = re.sub(r"(?<![\w.])([aiouwzAIOUWZ]|[A-ZĄĆĘŁŃÓŚŹŻ]\.) ", "\\1\u00a0", s)        # a second one-letter word in a row
    return s.replace(" %", "\u00a0%")


def pl(s):
    return esc(nbsp(s))


def font_dir():
    for d in FONT_DIRS:
        if all(os.path.exists(os.path.join(d, f)) for f in FONTS.values()):
            return d
    sys.exit(f"ABORT: cover fonts ({', '.join(FONTS.values())}) not found in {', '.join(FONT_DIRS)}.")


def load_emails(path):
    """volumes/autorzy.tsv → {ORCID: e-mail, name as printed: e-mail}; {} if the file is missing."""
    out = {}
    if os.path.exists(path):
        for r in csv.DictReader(open(path, encoding="utf-8-sig"), delimiter="\t"):
            m = re.search(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", r.get("kontakt") or "")
            if m:
                for k in (r.get("orcid"), r.get("osoba")):
                    if k and k.strip():
                        out[k.strip()] = m.group(0)
    return out


def email(name, orcid):
    if orcid in EMAILS:
        return EMAILS[orcid]
    return next((v for k, v in EMAILS.items() if not k.startswith("http") and (k == name or k.endswith(" " + name))), "")


def authors(row):
    """[(name, affiliation, orcid, e-mail)] from authors_struct; falls back to the display columns."""
    out = []
    for a in (row.get("authors_struct") or "").split(";;"):
        f = [x.strip() for x in a.split("|")] + ["", "", "", ""]
        if f[0] or f[1]:
            name = f"{f[0]} {f[1]}".strip()
            out.append((name, f[2], f[3], email(name, f[3])))
    return out or [(row.get("authors_display", ""), row.get("affiliation_display", ""), row.get("orcid_display", ""), "")]


def translators(row):
    return [f"{f[0]} {f[1]}".strip() for f in ([x.strip() for x in t.split("|")] + ["", ""]
            for t in (row.get("translators_struct") or "").split(";;")) if f[0] or f[1]]


def date_pl(iso):
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", iso or "")
    return f"{m.group(3)}.{m.group(2)}.{m.group(1)}" if m else (iso or "")      # Kanon § 3.5: dd.mm.rrrr


def keywords(s):
    return "; ".join(k.strip() for k in re.split(r"[;,]", s or "") if k.strip())   # Kanon § 1 pt 9: semicolon


def licence(row):
    """(short name, full Polish name, deed URL) from license_url; ("", "", "") if it is not a CC licence URL."""
    url = row.get("license_url", "")
    m = re.search(r"licenses/([a-z-]+)/(\d\.\d)", url)
    if not m:
        return "", "", ""
    code, ver = m.group(1), m.group(2)
    short = licence_name(url, row.get("license", ""))
    return (short, f"Creative Commons {CC_PL.get(code, code.upper())} {ver} ({short})",
            f"https://creativecommons.org/licenses/{code}/{ver}/deed.pl")


def check(row):
    """What the page prints; a placeholder or a gap is a problem (fatal unless --proof)."""
    probs = []
    for k in ("title_pl", "title_en", "authors_display", "volume", "year", "pages"):
        if not row.get(k) or placeholder(row.get(k)):
            probs.append(f"{k} empty")
    if placeholder(row.get("doi")):
        probs.append(f"doi is a placeholder: {row.get('doi') or 'empty'}")
    if not re.fullmatch(r"\d{4}(-\d{2}-\d{2})?", row.get("pub_date_print", "")):        # year only: back volumes (C19)
        probs.append(f"pub_date_print not YYYY or YYYY-MM-DD: {row.get('pub_date_print') or 'empty'}")
    if placeholder(row.get("editorial_period")) and (row.get("editorial_period") or "").strip():
        probs.append(f"editorial_period is a placeholder: {row.get('editorial_period')}")   # empty is allowed (vol. 18, MB 08.10.2026): the line is left out
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row.get("pub_date_online", "")):
        probs.append(f"pub_date_online not YYYY-MM-DD: {row.get('pub_date_online') or 'empty'}")
    if not licence(row)[0] and (row.get("license") or "").upper() != "NONE":      # NONE: no licence (C19)
        probs.append(f"license_url not a CC licence: {row.get('license_url') or 'empty'}")
    have = [k for k in ("abstract_pl", "abstract_en", "keywords_pl", "keywords_en") if row.get(k)]
    if have and len(have) < 4:
        probs.append("missing: " + ", ".join(sorted({"abstract_pl", "abstract_en", "keywords_pl", "keywords_en"} - set(have))))
    # a translation without translators_struct is normal: editorial translations are unsigned (Kanon § 12.2.3, MB 22.10.2026)
    return probs


class Pen:
    """Writes HTML blocks on one page; put() returns the y below the block and fails rather than shrink the type."""

    def __init__(self, page, fdir):
        self.page, self.fdir = page, fdir
        self.arch = pymupdf.Archive(fdir)
        self.css = CSS % FONTS
        self.scratch = pymupdf.open().new_page(width=W, height=H)

    def put(self, x0, y, x1, body, bottom=None, page=None):
        r = pymupdf.Rect(x0, y, x1, bottom or H)
        spare, _ = (page or self.page).insert_htmlbox(r, body, css=self.css, archive=self.arch, scale_low=1)
        if spare < 0:
            raise ValueError("does not fit")
        return r.y1 - spare - 2.0               # PyMuPDF's block is 2 pt taller than InDesign's frame (measured on MB's template)

    def height(self, x0, x1, body):
        return self.put(x0, 0, x1, body, page=self.scratch)


def slot(kind):
    """A run of no-break spaces in the mono face, as wide as the icon plus its gap; the icon is drawn into it later."""
    h, size = ICON[kind]
    w = h * icon_ratio(kind) + ICON_GAP
    n = max(1, -int(-w // (0.6 * size)))           # Plex Mono: every advance 0.6 em
    return f'<span class="m" style="font-size:{w / (0.6 * n):.3f}pt">{chr(0xA0) * n}</span>'


_ICONS = {}
def icon_doc(kind):
    f = {"orcid": ORCID_ICON, "ror": ROR_ICON, "crossmark": CROSSMARK_ICON}[kind]
    if f not in _ICONS:
        _ICONS[f] = pymupdf.open(os.path.join(ASSETS, f))
    return _ICONS[f]


def icon_ratio(kind):
    r = icon_doc(kind)[0].rect
    return r.width / r.height


def marks(row):
    """[(kind, url)] in the order the header prints them: per author the ORCID (author line), then the ROR ID of
    each institution of the affiliation found in ror.tsv."""
    out = []
    for name, aff, orcid, mail in authors(row):
        if orcid.startswith("https://orcid.org/"):
            out.append(("orcid", orcid))
        if aff and not aff.startswith("["):
            out += [("ror", crossref.ROR[i]) for i in crossref.institutions(aff) if i in crossref.ROR]
    return out


def affiliation(aff):
    """The affiliation with a ROR slot after each institution that has a ROR ID (separators as written)."""
    if aff.startswith("["):
        return pl(aff)
    parts = re.split(r"(;\s+|\s+/\s+)", aff)
    return "".join(pl(x) if k % 2 else pl(x) + (slot("ror") if x.strip() in crossref.ROR else "") for k, x in enumerate(parts))


def draw_marks(page, want):
    """Find the slots (spans of no-break spaces in the mono face) in reading order and draw each wanted icon, linked,
    into its slot. A count that does not match stops the run: an icon never goes to the wrong person."""
    slots = [s for b in page.get_text("rawdict")["blocks"] for l in b.get("lines", []) for s in l["spans"]
             if "Mono" in s["font"] and s["chars"] and all(c["c"] == "\u00a0" for c in s["chars"])]
    if len(slots) != len(want):
        raise SystemExit(f"ABORT: {len(want)} identifier icon(s) wanted, {len(slots)} slot(s) on the page")
    for s, (kind, url) in zip(slots, want):
        h, size = ICON[kind]
        w = h * icon_ratio(kind)
        x0 = s["bbox"][0] + (0 if kind == "orcid" else ICON_GAP)
        cy = s["origin"][1] - 0.36 * size              # the middle of the capitals of the text beside it
        r = pymupdf.Rect(x0, cy - h / 2, x0 + w, cy + h / 2)
        page.show_pdf_page(r, icon_doc(kind), 0)
        page.insert_link({"kind": pymupdf.LINK_URI, "from": r, "uri": url})


def crossmark_on(row, proof=False):
    """The button only where the deposit carries Crossmark; a proof shows it regardless (design preview, never uploaded)."""
    return proof or bool(crossref.crossmark_for(row))


def crossmark(page, row, y):
    """Crossref's "Check for updates" button (black-and-white, horizontal), unaltered but for its size, at the text
    column's left edge under the identifier block, above the title; linked to the Crossmark dialog."""
    w = CROSSMARK_W
    r = pymupdf.Rect(TX, y + CROSSMARK_GAP, TX + w, y + CROSSMARK_GAP + w / icon_ratio("crossmark"))
    page.show_pdf_page(r, icon_doc("crossmark"), 0)
    page.insert_link({"kind": pymupdf.LINK_URI, "from": r,
                      "uri": crossref.crossmark_pdf_url(row.get("doi", ""), row.get("pub_date_online", ""))})
    return r


def a(href, text):
    return f'<a href="{esc(href)}" style="color:#424241; text-decoration:none">{text}</a>'


def p(size, lead, body, cls="", extra=""):
    return f'<p{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} style="font-size:{size}pt; line-height:{lead}pt{extra}">{body}</p>'


def lab(text, red=True, size=LABEL_IN):
    """An inline label in caps (the tracking is in the font), then a word space; never a colon."""
    return f'<span class="l{" red" if red else ""}" style="font-size:{size}pt">{esc(text.upper()).replace(" ", chr(0xA0))}</span>\u00a0 '


def ital(text):
    return f'<span class="i" style="font-size:{ITAL}em">{text}</span>'


def title_words(s):
    """Titles (MB 21.10.2026): a word of SHORT letters or fewer is tied to the next word, so it never ends a line;
    the last word has no next word, so it is never left alone on the last line. Punctuation-only tokens (a dash) are
    not words. Applied after nbsp(), on the title in the header only."""
    toks = re.split(r"( )", s or "")
    for k in range(0, len(toks) - 2, 2):
        n = len(re.sub(r"\W", "", toks[k].split("\u00a0")[-1]))   # the last word of a group already tied by nbsp()
        if 0 < n <= SHORT:
            toks[k + 1] = "\u00a0"
    return "".join(toks)


def band(pen, row):
    """Red bars, the info block at the left and the logo at the right."""
    for x in (0, W - BAR):
        pen.page.draw_rect(pymupdf.Rect(x, 0, x + BAR, H), color=None, fill=RED)
    box = pymupdf.Rect(*LOGO)
    pen.page.show_pdf_page(box, pymupdf.open(os.path.join(ASSETS, "sr_logo.pdf")), 0)
    pen.page.insert_link({"kind": pymupdf.LINK_URI, "from": box, "uri": SITE})
    doi_url = f"https://doi.org/{row.get('doi', '')}"
    land = row.get("landing_url", "")      # the text stays the DOI URL (Crossref display rule); the link goes to our stable page
    info = [f'{esc(row.get("journal_title") or "Studia Romologica")} {esc(row.get("volume"))}/{esc(row.get("year"))}',
            f'ISSN {esc(row.get("issn") or "1689-4758")}',
            f'Strony {esc(row.get("pages"))}' if row.get("pages") else "",
            a(land if land.startswith("http") and not placeholder(land) else doi_url, esc(doi_url))]
    return pen.put(TX, INFO_Y, LOGO[0] - 6, "".join(p(*INFO, s, "m") for s in info if s))


def header(pen, row):
    """Titles, authors, translator + original, citation between TITLE_Y and CITE_BOTTOM; returns the y below."""
    au = authors(row)
    blocks = [(0, p(*TITLE, esc(title_words(nbsp(row.get("title_pl")))), "n red")),
              (GAP["title_en"], p(*TITLE_EN, esc(title_words(row.get("title_en"))), "s"))]
    for i, (name, aff, orcid, mail) in enumerate(au):
        oid = (slot("orcid") if orcid.startswith("https://orcid.org/") else "") + a(orcid, esc(orcid)) if orcid else ""
        ids = [x for x in (oid, a(f"mailto:{mail}", esc(mail)) if mail else "") if x]
        line = lambda ids: p(*AUTHOR, f'<span class="n red">{esc(name)}</span><span style="font-size:7.5pt">{"".join(SEP + x for x in ids)}</span>')
        body = line(ids)
        if len(ids) == 2 and pen.height(TX, RX, body) > AUTHOR[1] + 1:      # too long for one line: the e-mail goes under it
            body = line(ids[:1]) + p(7.5, META[1], ids[1])
        if aff:
            body += p(*META, affiliation(aff))
        blocks.append((GAP["author"] if i == 0 else GAP["author2"], body))
    extra = ""
    tr = translators(row)
    if tr:
        extra += p(*META, lab("Tłumaczenie", red=False) + esc(", ".join(tr)))
    if row.get("is_translation") == "TAK" and (row.get("original_source") or row.get("original_doi")):   # Kanon § 12.2.9: no first publication, no line
        od = row.get("original_doi", "")
        od = f"https://doi.org/{od}" if od and not placeholder(od) else ""
        orig = ", ".join(x for x in (ital(esc(row.get("original_title"))) if row.get("original_title") else "",
                                     pl(row.get("original_source")), a(od, esc(od)) if od else "") if x)   # Kanon § 3.3 here too
        extra += p(*META, lab("Pierwodruk", red=False) + orig)
    rw = (row.get("reviewed_work") or "").strip()      # C36: a review names the work it reviews, as printed on its first page
    if rw:
        extra += p(*META, lab("Recenzja", red=False) + re.sub(r"\*([^*]+)\*", lambda m: ital(m.group(1)), pl(rw)))
    if extra:
        blocks.append((GAP["translator"], extra))
    cite = (lab("Jak cytować") + f'{esc(", ".join(x[0] for x in au))}, {ital(pl(row.get("title_pl")))}, '
            f'„{esc(row.get("journal_title") or "Studia Romologica")}”, {esc(row.get("year"))}, t.\u00a0{esc(row.get("volume"))}'
            + (f', <span class="nw">s.\u00a0{esc(row.get("pages"))}.</span>' if row.get("pages") else "."))   # a range never splits at its dash
    blocks.append((GAP["cite"], p(*META, cite)))
    gaps = [g for g, _ in blocks]
    slack = CITE_BOTTOM - TITLE_Y - sum(pen.height(TX, RX, b) for _, b in blocks) - sum(gaps)
    k = max(0.5, min(2, 1 + slack / sum(gaps)))     # stretch to fill the block, up to 2×; shrink to ½, then run over
    y = TITLE_Y
    for g, b in blocks:
        y = pen.put(TX, y + g * k, RX, b)
    return y


def abstract(pen, row, key, y, size):
    """Label in the left column, abstract and keywords in the text column; the block is as tall as its text
    (down to ABSTRACT_BOTTOM at most); returns the y below."""
    label, kw = {"pl": ("Abstrakt", "Słowa kluczowe"), "en": ("Abstract", "Keywords")}[key]
    text = pl if key == "pl" else esc
    pen.put(LX, y + 0.2, TX - 4, p(LABEL, ABSTRACT_LEAD, esc(label.upper()), "l red"))   # baseline on the abstract's first
    body = (p(size, ABSTRACT_LEAD, text(row.get("abstract_" + key)), extra="; text-align:justify")
            + p(size, ABSTRACT_LEAD, lab(kw) + text(keywords(row.get("keywords_" + key))),
                extra=f"; margin-top:{KEYWORDS_GAP}pt"))      # flush left: justified keyword lines gape in Epilogue
    return pen.put(TX, y, RX, body, bottom=ABSTRACT_BOTTOM)


def footer(pen, row):
    pen.page.show_pdf_page(pymupdf.Rect(*OA), pymupdf.open(os.path.join(ASSETS, "open_access.pdf")), 0)
    dates = [f"Data publikacji: {date_pl(row.get('pub_date_print'))}",
             f"Data publikacji online: {date_pl(row.get('pub_date_online'))}",
             f"Okres redakcji: {nbsp(row.get('editorial_period'))}" if (row.get("editorial_period") or "").strip() else ""]
    pen.put(TX, FOOT_DATES, RX, p(*FOOT, esc(SEP.join(d for d in dates if d))))
    short, name, deed = licence(row)
    who = (row.get("copyright_holder") or "").strip() or ", ".join(x[0] for x in authors(row))   # C19: the publisher, or a holder with its own year
    year = "" if re.match(r"\d{4}\b", who) else esc(row.get("year")) + " "
    body = f'© {year}{esc(who)}.'
    if short:
        body += f" Artykuł w\u00a0otwartym dostępie na licencji {a(deed, esc(name))}"
    elif (row.get("license") or "").upper() == "NONE":
        body += " Wszelkie prawa zastrzeżone; artykuł udostępniony bezpłatnie."
    pen.put(TX, FOOT_LIC, RX, p(*FOOT, body))


def page(row, size, fdir, cm=False):
    doc = pymupdf.open()
    pen = Pen(doc.new_page(width=W, height=H), fdir)
    yb = band(pen, row)
    if cm and not placeholder(row.get("doi")):
        if crossmark(pen.page, row, yb).y1 > TITLE_Y - 2:
            raise SystemExit(f"ABORT: {row.get('article_id')}: the Crossmark button would touch the title")
    y = header(pen, row)
    for i, k in enumerate(k for k in ("pl", "en") if row.get("abstract_" + k)):
        y = abstract(pen, row, k, max(ABSTRACT_TOP, y + GAP["abstract"]) if i == 0 else y + GAP["abstract_en"], size)
    footer(pen, row)
    draw_marks(pen.page, marks(row))
    return doc


def cover(row, proof=False):
    """The cover as a one-page PyMuPDF document; the abstracts take 6.8 pt, then 6.6 pt, then the run stops."""
    fdir = font_dir()
    for size in ABSTRACT_SIZES:
        try:
            doc = page(row, size, fdir, crossmark_on(row, proof))
            break
        except ValueError:
            pass
    else:
        sys.exit(f"ABORT: {row.get('article_id')}: the cover does not fit on one page even at {ABSTRACT_SIZES[-1]} pt "
                 f"(abstracts {len(row.get('abstract_pl', ''))} + {len(row.get('abstract_en', ''))} characters, "
                 f"the English one may end at {ABSTRACT_BOTTOM / MM:.0f} mm). Shorten an abstract.")
    if proof:
        doc[0].insert_text((LX, 120), "PODGLĄD", fontsize=10, color=RED,
                           fontname="plex", fontfile=os.path.join(fdir, FONTS["normal"]))
    try:
        doc.subset_fonts()                      # the cover only; the text is read back from its own ToUnicode, so extraction is unchanged
    except Exception as e:                      # a PyMuPDF without it: the page is the same, only the file is larger
        print(f"note: cover fonts not subset ({e})", file=sys.stderr)
    return doc, size


def xmp(meta, row, cm=False):
    """XMP packet: Dublin Core, rights, and the PDF/PRISM fields of pdf_metadata.build(); with Crossmark on, its four
    fields (Crossref: crossmark:DOI, crossmark:MajorVersionDate, pdfx:doi, pdfx:CrossmarkMajorVersionDate)."""
    e = lambda s: html.escape(s or "", quote=False)
    props = "".join(f"<{k}>{e(v)}</{k}>" for _, k, v in meta["props"] if k != "dc:identifier")
    ident = next((v for _, k, v in meta["props"] if k == "dc:identifier"), "")
    creators = "".join(f"<rdf:li>{e(a[0])}</rdf:li>" for a in authors(row))
    subjects = "".join(f"<rdf:li>{e(k)}</rdf:li>" for k in meta["keywords"])
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    doi, mv = row.get("doi", ""), row.get("pub_date_online", "")
    cmx = (f"<crossmark:DOI>{e(doi)}</crossmark:DOI><crossmark:MajorVersionDate>{e(mv)}</crossmark:MajorVersionDate>"
           f"<pdfx:doi>{e(doi)}</pdfx:doi><pdfx:CrossmarkMajorVersionDate>{e(mv)}</pdfx:CrossmarkMajorVersionDate>"
           if cm and doi and not placeholder(doi) else "")
    return f"""<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
<rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:xmpRights="http://ns.adobe.com/xap/1.0/rights/"
 xmlns:pdf="http://ns.adobe.com/pdf/1.3/" xmlns:prism="http://prismstandard.org/namespaces/basic/2.0/" xmlns:xmp="http://ns.adobe.com/xap/1.0/"
 xmlns:crossmark="http://crossref.org/crossmark/2.0/" xmlns:pdfx="http://ns.adobe.com/pdfx/1.3/">
<dc:format>application/pdf</dc:format>
<dc:title><rdf:Alt><rdf:li xml:lang="x-default">{e(meta["title"])}</rdf:li></rdf:Alt></dc:title>
<dc:creator><rdf:Seq>{creators}</rdf:Seq></dc:creator>
<dc:description><rdf:Alt><rdf:li xml:lang="x-default">{e(meta["subject"])}</rdf:li></rdf:Alt></dc:description>
<dc:subject><rdf:Bag>{subjects}</rdf:Bag></dc:subject>
<dc:language><rdf:Bag><rdf:li>{e(row.get("language") or "pl")}</rdf:li></rdf:Bag></dc:language>
<dc:rights><rdf:Alt><rdf:li xml:lang="x-default">{e(meta["notice"])}</rdf:li></rdf:Alt></dc:rights>
{f"<dc:identifier>{e(ident)}</dc:identifier>" if ident else ""}
<xmpRights:Marked>True</xmpRights:Marked><xmpRights:WebStatement>{e(meta["licenceUrl"])}</xmpRights:WebStatement>
<xmp:MetadataDate>{now}</xmp:MetadataDate>
{props}{cmx}
</rdf:Description></rdf:RDF></x:xmpmeta>
<?xpacket end="w"?>"""


def prepare(path, row):
    """The article PDF with its text layer repaired and /Lang, DisplayDocTitle set where missing;
    returns (PyMuPDF document, report line, warnings)."""
    try:
        import pikepdf
        from fix_actualtext import repair
    except ImportError:
        sys.exit("ABORT: pikepdf missing (the text-layer repair needs it): pip install -r srom-produkcja/requirements.txt")
    pdf, warn = pikepdf.open(path), []
    spans, maps, wrapped = repair(pdf)
    lang = (row.get("language") or "pl").strip()
    if "/Lang" not in pdf.Root:
        pdf.Root.Lang = pikepdf.String(lang)
    elif str(pdf.Root.Lang).split("-")[0].lower() != lang.split("-")[0].lower():
        warn.append(f"the PDF's /Lang is {pdf.Root.Lang}, the CSV's language is {lang}")
    vp = pdf.Root.get("/ViewerPreferences")
    if vp is None:
        pdf.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
    elif "/DisplayDocTitle" not in vp:
        vp.DisplayDocTitle = True
    buf = io.BytesIO()
    pdf.save(buf)
    return (pymupdf.open("pdf", buf.getvalue()),
            f"text layer: {spans} accent glyph(s) moved into their ActualText span, {maps} accent code(s) mapped, {wrapped} doubled accent(s) wrapped", warn)


def selfcheck(path, doi, cm_url=""):
    """One line read back from the written file. U+FFFD as pdftotext counts it: MuPDF without its default
    TEXT_CID_FOR_UNKNOWN_UNICODE, which would hide the replacement character."""
    d = pymupdf.open(path)
    cat = d.pdf_catalog()
    key = lambda k: d.xref_get_key(cat, k)[1]
    fffd = sum(pg.get_text(flags=pymupdf.TEXT_PRESERVE_WHITESPACE | pymupdf.TEXT_MEDIABOX_CLIP).count("\ufffd") for pg in d)
    tagged = key("MarkInfo/Marked") == "true" and key("StructTreeRoot") != "null"
    return (f"self-check: U+FFFD {fffd} · pages {len(d)} · tagged {'yes' if tagged else 'no'} · /Lang {key('Lang')}"
            f" · DisplayDocTitle {key('ViewerPreferences/DisplayDocTitle')}"
            f" · DOI in XMP {'yes' if doi and f'<prism:doi>{doi}</prism:doi>' in d.get_xml_metadata() else 'no'}"
            f" · Crossmark {('link' if cm_url in {l.get('uri') for l in d[0].get_links()} else 'MISSING') if cm_url else 'off'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("master"); ap.add_argument("article_id"); ap.add_argument("article_pdf", nargs="?")
    ap.add_argument("--out", default="."); ap.add_argument("--proof", action="store_true")
    a = ap.parse_args()
    rows = [{k.lstrip("\ufeff"): v for k, v in r.items()} for r in csv.DictReader(open(a.master, encoding="utf-8"))]
    row = next((r for r in rows if r["article_id"] == a.article_id), None)
    if row is None:
        sys.exit(f"ABORT: {a.article_id}: no such row in {a.master}")
    EMAILS.update(load_emails(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(a.master))), "autorzy.tsv")))
    crossref.load_ror(a.master)                        # volumes/ror.tsv: the ROR icons
    probs = check(row)
    if probs and not a.proof:
        sys.exit(f"ABORT: {a.article_id}: " + "; ".join(probs) + ". Fill the master CSV (or run with --proof).")
    doc, size = cover(row, a.proof)
    n = len(doc)
    os.makedirs(a.out, exist_ok=True)
    tag = "_proof" if a.proof else ""
    if not a.article_pdf:
        path = os.path.join(a.out, f"{a.article_id}_okladka{tag}.pdf")
        doc.save(path, garbage=4, deflate=True)
    else:
        art, fixed, warn = prepare(a.article_pdf, row)
        probs += warn
        r0 = art[0].rect
        if abs(r0.width - W) > 1 or abs(r0.height - H) > 1:
            probs.append(f"article page is {r0.width / MM:.1f} × {r0.height / MM:.1f} mm, not 165 × 235 "
                         "(export without bleed and marks)")
        span = [int(x) for x in (row.get("pages_from"), row.get("pages_to")) if (x or "").isdigit()]
        dropped = 0                 # C19: an export may end on the blank verso the volume prints; pages_to is the last text page
        while len(span) == 2 and len(art) > span[1] - span[0] + 1 and not art[-1].get_text().strip() \
                and not art[-1].get_images() and not art[-1].get_drawings():
            art.delete_page(-1); dropped += 1
        if dropped:
            fixed += f"; {dropped} blank trailing page(s) dropped"
        if len(span) == 2 and len(art) != span[1] - span[0] + 1:
            probs.append(f"article PDF has {len(art)} pages, the CSV says {span[0]}–{span[1]} ({span[1] - span[0] + 1})")
        art.insert_pdf(doc, start_at=0)                    # the article's bookmarks and links keep their pages
        first = int(row["pages_from"]) if (row.get("pages_from") or "").isdigit() else 1
        art.set_page_labels([{"startpage": 0, "prefix": "", "style": "r", "firstpagenum": 1},
                             {"startpage": n, "prefix": "", "style": "D", "firstpagenum": first}])
        meta, warn = metadata(row)
        art.set_metadata({"title": meta["title"], "author": meta["author"], "subject": meta["subject"],
                          "keywords": "; ".join(meta["keywords"]), "creator": "Studia Romologica (srom-quant cover_page.py)",
                          "producer": f"PyMuPDF {pymupdf.VersionBind}"})
        art.set_xml_metadata(xmp(meta, row, crossmark_on(row, a.proof)))
        path = os.path.join(a.out, re.sub(r"\.pdf$", "", row.get("pdf_file") or a.article_id) + tag + ".pdf")
        art.save(path, garbage=4, deflate=True, use_objstms=1)
        print(fixed)
        cm_url = crossref.crossmark_pdf_url(row.get("doi", ""), row.get("pub_date_online", "")) if crossmark_on(row, a.proof) else ""
        print(selfcheck(path, row.get("doi", ""), cm_url))
        print(f"size: {os.path.getsize(path) / 1e6:.2f} MB (the article alone {os.path.getsize(a.article_pdf) / 1e6:.2f} MB)")
    print(f"written {path}"
          + "".join(f"\n!! {x}" for x in probs))
    print("RESULT: PROOF — not for upload" if a.proof else
          f"RESULT: CHECK — {len(probs)} warning(s) above before upload" if probs else "RESULT: OK")


if __name__ == "__main__":
    main()
