#!/usr/bin/env python3
"""
generate_crossref_xml.py — Studia Romologica
CSV (srom_master_v3.csv) -> Crossref deposit XML (schema 5.4.0), one file per volume.

Usage:
    python3 generate_crossref_xml.py srom_master_v3.csv [output.xml]
    python3 generate_crossref_xml.py --ror srom_master_v3.csv      # fill volumes/ror.tsv from ROR (see below)

References (<citation_list>, Kanon § 13.1): volumes/<vol>/citations/<article_id>.json — the build's
<stem>_citations.json (srom-produkcja build.py), copied there at INJECT. An article without one is deposited
without references (listed on screen); references can be added later by a redeposit.
Affiliations: each institution of an affiliation ("A; B", "A / B") is its own <institution>; its ROR ID comes from
volumes/ror.tsv (institution as written in authors_struct, TAB, https://ror.org/…, ROR name, source). --ror adds
the institutions not yet in the file, with ROR's own confident match ("chosen") or empty: check the file before
a deposit.

Crossmark (28.11.2026, MB): with CROSSMARK_POLICY_DOI set, every article of a volume not in CROSSMARK_EXCLUDE carries
<crossmark> (vols 17–18 stay out until their Feb–Mar 2027 back-fill; every later deposit — vol. 19 on, back volumes 16 → 13 —
has it from its first deposit) (policy DOI, the site as
its domain, not exclusive) and its licence program moves inside it (<custom_metadata>: schema 5.4.0 allows the licence
program either there or bare, not both). Empty = no Crossmark, as before. Set it only after the policy page's own DOI
is registered:
    python3 generate_crossref_xml.py --policy [output.xml]    # the policy page as a dataset (dataset_type crossmark_policy)
cover_page.py draws the Crossmark button on the PDF cover by the same switch.
Website ROR links: --ror-php <ror.tsv> <srom-scholarly.php> rewrites the plugin's institution → ROR map from ror.tsv.

Before first use, fill in the CONFIG block (prefix, depositor, e-mail).
Upload the result at https://doi.crossref.org (admin tool) or test first at
https://test.crossref.org with the same credentials.
"""
import csv, os, sys, html, datetime, pathlib, json, re, urllib.parse, urllib.request

# ---------------- CONFIG ----------------
DEPOSITOR_NAME  = "Studia Romologica / Komitet Opieki nad Zabytkami Kultury Żydowskiej w Tarnowie"
DEPOSITOR_EMAIL = "michalbartosz@studiaromologica.pl"   # deposit reports go here
REGISTRANT      = "Komitet Opieki nad Zabytkami Kultury Żydowskiej w Tarnowie"
JOURNAL_TITLE   = "Studia Romologica"
ISSN_PRINT      = "1689-4758"
LANG_DEFAULT    = "pl"
# Crossmark (MB 28.11.2026). The policy page's DOI: set it only once that DOI is registered (--policy deposit), since
# every article deposit then points at it. Empty = no Crossmark in the deposit, no button on the PDF cover.
# On since 28.11.2026 (policy page published, MB): its DOI must be registered (--policy deposit) before any other deposit.
# The environment variables are for tests and trial runs only.
CROSSMARK_POLICY_DOI = os.environ.get("SROM_CROSSMARK_POLICY_DOI", "10.68100/crossmark-policy")
# Volumes whose deposits do NOT carry Crossmark (deposited before it): no <crossmark>, no PDF button, no site button
# (srom-scholarly.php SROM_CROSSMARK_EXCLUDE, kept equal by test_muplugin.py). A volume leaves this list only with the
# redeposit that adds it (vols 17–18: GEN-150, Feb–Mar 2027).
CROSSMARK_EXCLUDE = {int(v) for v in os.environ.get("SROM_CROSSMARK_EXCLUDE", "17,18").split(",") if v.strip()}
CROSSMARK_POLICY_PLAN = "10.68100/crossmark-policy"
CROSSMARK_POLICY_URL = "https://studiaromologica.pl/polityka-aktualizacji/"
CROSSMARK_DOMAIN = "studiaromologica.pl"
# -----------------------------------------

E = lambda s: html.escape((s or "").strip(), quote=True)

def print_date_xml(d, indent):
    """<publication_date media_type="print"> from pub_date_print (YYYY-MM-DD), else "" (Cowork C15, 14.10.2026).
    Crossref takes 1–10 publication dates; with both, the earlier one (print, for a volume printed before it went
    online) becomes the work's issued date, so DOI-based citations give the printed volume's year."""
    y_only = re.fullmatch(r"(\d{4})", (d or "").strip())
    if y_only:                                   # a back volume known by its year only (MB 19.10.2026, C19)
        return (f'{indent}<publication_date media_type="print">\n'
                f'{indent}  <year>{y_only.group(1)}</year>\n'
                f'{indent}</publication_date>\n')
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", (d or "").strip())
    if not m:
        return ""
    y, mo, da = m.groups()
    return (f'{indent}<publication_date media_type="print">\n'
            f'{indent}  <month>{mo}</month><day>{da}</day><year>{y}</year>\n'
            f'{indent}</publication_date>\n')

def parse_authors(s):
    """'Given|Surname|Affiliation|ORCID ;; ...' -> list of dicts"""
    out = []
    for a in (s or "").split(";;"):
        a = a.strip()
        if not a: continue
        given, surname, aff, orcid = (p.strip() for p in a.split("|"))
        out.append(dict(given=given, surname=surname, aff=aff, orcid=orcid))
    return out

ROR = {}   # institution as written -> ROR ID (volumes/ror.tsv)


def institutions(aff):
    """'Wydział Historii, Gonzaga University; Instytut …' -> one entry per institution"""
    return [x.strip() for x in re.split(r";\s+|\s+/\s+", aff or "") if x.strip()]


def load_ror(csv_path):
    f = pathlib.Path(csv_path).resolve().parent.parent / "ror.tsv"
    if f.exists():
        for ln in f.read_text(encoding="utf-8").splitlines()[1:]:
            c = ln.split("\t")
            if len(c) > 1 and c[1].startswith("https://ror.org/"):
                ROR[c[0].strip()] = c[1].strip()
    return f


def citations_xml(csv_path, article_id):
    f = pathlib.Path(csv_path).resolve().parent / "citations" / f"{article_id}.json"
    if not f.exists():
        return "", False
    out = ["    <citation_list>"]
    for i, c in enumerate(json.loads(f.read_text(encoding="utf-8")), 1):
        doi = f"<doi>{E(c['doi'])}</doi>" if c.get("doi") else ""
        out.append(f'      <citation key="ref{i}">{doi}<unstructured_citation>{E(c["text"])}</unstructured_citation></citation>')
    return "\n".join(out + ["    </citation_list>"]) + "\n", True


def ror_fill(csv_path):
    """add every institution of authors_struct/translators_struct not yet in ror.tsv, with ROR's chosen match"""
    f = load_ror(csv_path)
    known = set()
    if f.exists():
        known = {ln.split("\t")[0].strip() for ln in f.read_text(encoding="utf-8").splitlines()[1:]}
    rows = list(csv.DictReader(open(csv_path, encoding="utf-8-sig")))
    todo = sorted({i for r in rows for col in ("authors_struct", "translators_struct") for a in parse_authors(r.get(col))
                   for i in institutions(a["aff"]) if not i.startswith("[") and i not in known})
    new = []
    for inst in todo:
        u = "https://api.ror.org/v2/organizations?" + urllib.parse.urlencode({"affiliation": inst})
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "SROM (mailto:" + DEPOSITOR_EMAIL + ")"}), timeout=40) as resp:
            items = json.load(resp).get("items", [])
        ch = next((i for i in items if i.get("chosen")), None)
        name = next((n["value"] for n in ch["organization"]["names"] if "ror_display" in n["types"]), "") if ch else ""
        new.append(f"{inst}\t{ch['organization']['id'] if ch else ''}\t{name}\t"
                   f"{'ROR affiliation match (chosen) ' if ch else 'no confident ROR match '}{datetime.date.today():%d.%m.%Y}")
        print(new[-1])
    with open(f, "a", encoding="utf-8") as fh:
        if not known:
            fh.write("institution\tror\tror_name\tsource\n")
        fh.write("".join(x + "\n" for x in new))
    print(f"ROR: {len(new)} added to {f} ({sum(1 for x in new if 'ror.org' in x)} with an ID) — check them before a deposit")


def contributor_xml(authors, translators=()):
    """Authors first (the first one sequence="first"), then translators (always "additional")."""
    parts = []
    people = [(a, "first" if i == 0 else "additional", "author") for i, a in enumerate(authors)]
    people += [(t, "additional", "translator") for t in translators]
    for a, role, contrib in people:
        parts.append(f'      <person_name sequence="{role}" contributor_role="{contrib}">')
        parts.append(f'        <given_name>{E(a["given"])}</given_name>')
        parts.append(f'        <surname>{E(a["surname"])}</surname>')
        if a["aff"] and not a["aff"].startswith("["):
            inst = "".join(f'<institution><institution_name>{E(i)}</institution_name>'
                           + (f'<institution_id type="ror">{E(ROR[i])}</institution_id>' if i in ROR else "") + '</institution>'
                           for i in institutions(a["aff"]))
            parts.append(f'        <affiliations>{inst}</affiliations>')
        if a["orcid"].startswith("https://orcid.org/"):
            parts.append(f'        <ORCID authenticated="false">{E(a["orcid"])}</ORCID>')
        parts.append('      </person_name>')
    return "\n".join(parts)

def contributors_block(r, authors, translators):
    # <contributors>: the people; for an unsigned text (empty authors_struct) the display name as an organisation
    # (C19: vol. 17's conference report); nothing when there is no one at all
    if authors or translators:
        return f"    <contributors>\n{contributor_xml(authors, translators)}\n    </contributors>\n"
    org = (r.get("authors_display") or "").strip()
    if org:
        return (f'    <contributors>\n      <organization sequence="first" contributor_role="author">{E(org)}</organization>\n'
                f'    </contributors>\n')
    return ""

def crossmark_pdf_url(doi, date_stamp):
    """The Crossmark button's link in a PDF (Crossref, Participating in Crossmark, step 5): date_stamp = the day of the
    PDF's last major version, for SROM the online publication date (pub_date_online) until a correction says otherwise."""
    return f"https://crossmark.crossref.org/dialog?doi={doi}&domain=pdf&date_stamp={date_stamp}"


def crossmark_for(row):
    """The policy DOI this article's deposit carries, or "": the switch is set and its volume is not in CROSSMARK_EXCLUDE."""
    v = str(row.get("volume") or "").strip()
    return CROSSMARK_POLICY_DOI if CROSSMARK_POLICY_DOI and v.isdigit() and int(v) not in CROSSMARK_EXCLUDE else ""


def crossmark_xml(lic_xml, policy):
    """<crossmark> when a policy DOI is given: the licence program goes inside, in <custom_metadata> (5.4.0: crossmark OR
    the bare programs); without one, the licence program as before."""
    if not policy:
        return lic_xml
    inner = "".join("    " + ln + "\n" for ln in lic_xml.splitlines()) if lic_xml else ""
    return ('    <crossmark>\n'
            f'      <crossmark_policy>{E(policy)}</crossmark_policy>\n'
            f'      <crossmark_domains><crossmark_domain><domain>{E(CROSSMARK_DOMAIN)}</domain></crossmark_domain></crossmark_domains>\n'
            '      <crossmark_domain_exclusive>false</crossmark_domain_exclusive>\n'
            + (f'      <custom_metadata>\n{inner}      </custom_metadata>\n' if inner else "")
            + '    </crossmark>\n')

def article_xml(r, pub_y, pub_m, pub_d, cites=""):
    lang = r.get("language") or LANG_DEFAULT
    authors = parse_authors(r.get("authors_struct"))
    translators = parse_authors(r.get("translators_struct"))  # optional column; empty/absent -> none
    abstracts = []
    if r.get("abstract_pl"):
        abstracts.append(f'    <jats:abstract xml:lang="pl"><jats:p>{E(r["abstract_pl"])}</jats:p></jats:abstract>')
    if r.get("abstract_en"):
        abstracts.append(f'    <jats:abstract xml:lang="en"><jats:p>{E(r["abstract_en"])}</jats:p></jats:abstract>')

    # translated articles: original_language_title + isTranslationOf relation (if original DOI known).
    # language="en" only when the original title is (the start of) the English title, letters and digits compared;
    # otherwise (a German original, vol. 19; a Spanish one sent to us, Kanon § 12.2.9) no column names the language and
    # the attribute, optional in 5.4.0, is left out rather than guessed.
    orig_title_xml = ""
    if r.get("is_translation") == "TAK" and r.get("original_title"):
        nt = lambda x: re.sub(r"\W+", "", (x or "").casefold())
        ot, te = nt(r["original_title"]), nt(r.get("title_en"))
        ola = ' language="en"' if ot and te and (te.startswith(ot) or ot.startswith(te)) else ""
        orig_title_xml = f'\n      <original_language_title{ola}>{E(r["original_title"])}</original_language_title>'
    rel_xml = ""
    if r.get("original_doi"):
        rel_xml = (
            '    <program xmlns="http://www.crossref.org/relations.xsd">\n'
            '      <related_item>\n'
            f'        <intra_work_relation relationship-type="isTranslationOf" identifier-type="doi">{E(r["original_doi"])}</intra_work_relation>\n'
            '      </related_item>\n'
            '    </program>\n')
    lic_xml = ""
    if (r.get("license_url") or "").startswith("http"):
        lic_xml = (
            '    <program xmlns="http://www.crossref.org/AccessIndicators.xsd" name="AccessIndicators">\n'
            '      <free_to_read/>\n'
            f'      <license_ref applies_to="vor" start_date="{pub_y}-{pub_m}-{pub_d}">{E(r["license_url"])}</license_ref>\n'
            '    </program>\n')
    elif (r.get("license") or "").upper() == "NONE":      # free to read, no licence (back volumes, C19)
        lic_xml = ('    <program xmlns="http://www.crossref.org/AccessIndicators.xsd" name="AccessIndicators">\n'
                   '      <free_to_read/>\n'
                   '    </program>\n')

    return f"""  <journal_article publication_type="full_text" language="{lang}">
    <titles>
      <title>{E(r["title_pl"])}</title>{orig_title_xml}
    </titles>
{contributors_block(r, authors, translators)}{chr(10).join(abstracts)}
{print_date_xml(r.get("pub_date_print"), "    ")}    <publication_date media_type="online">
      <month>{pub_m}</month><day>{pub_d}</day><year>{pub_y}</year>
    </publication_date>
    <pages>
      <first_page>{E(r["pages_from"])}</first_page>
      <last_page>{E(r["pages_to"])}</last_page>
    </pages>
{crossmark_xml(lic_xml, crossmark_for(r))}{rel_xml}    <doi_data>
      <doi>{E(r["doi"])}</doi>
      <resource content_version="vor">{E(r["landing_url"])}</resource>
      <collection property="crawler-based">
        <item crawler="iParadigms"><resource>{E(r["pdf_url"])}</resource></item>
      </collection>
    </doi_data>
{cites}  </journal_article>"""

def head_xml(batch_id, now):
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<doi_batch xmlns="http://www.crossref.org/schema/5.4.0"
           xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
           xmlns:jats="http://www.ncbi.nlm.nih.gov/JATS1"
           version="5.4.0"
           xsi:schemaLocation="http://www.crossref.org/schema/5.4.0 https://www.crossref.org/schemas/crossref5.4.0.xsd">
<head>
  <doi_batch_id>{batch_id}</doi_batch_id>
  <timestamp>{now:%Y%m%d%H%M%S}</timestamp>
  <depositor>
    <depositor_name>{E(DEPOSITOR_NAME)}</depositor_name>
    <email_address>{E(DEPOSITOR_EMAIL)}</email_address>
  </depositor>
  <registrant>{E(REGISTRANT)}</registrant>
</head>
"""


def policy_xml(doi=None, url=CROSSMARK_POLICY_URL, now=None):
    """The Crossmark policy page as Crossref asks for it: a <database> "… Crossmark Policy Statement" holding one
    dataset of type crossmark_policy, with its own DOI resolving to the page (one page, Polish and English)."""
    doi = doi or CROSSMARK_POLICY_DOI or CROSSMARK_POLICY_PLAN
    now = now or datetime.datetime.now()
    return head_xml(f"srom-crossmark-policy-{now:%Y%m%d%H%M%S}", now) + f"""<body>
<database>
  <database_metadata language="{LANG_DEFAULT}">
    <titles><title>{E(JOURNAL_TITLE)} Crossmark Policy Statement</title></titles>
    <publisher><publisher_name>{E(REGISTRANT)}</publisher_name></publisher>
  </database_metadata>
  <dataset dataset_type="crossmark_policy">
    <titles><title>Polityka aktualizacji treści (Crossmark) – {E(JOURNAL_TITLE)}</title></titles>
    <database_date><publication_date><month>{now:%m}</month><day>{now:%d}</day><year>{now:%Y}</year></publication_date></database_date>
    <doi_data>
      <doi>{E(doi)}</doi>
      <resource>{E(url)}</resource>
    </doi_data>
  </dataset>
</database>
</body>
</doi_batch>
"""


def ror_php(tsv, plugin):
    """Rewrite the mu-plugin's institution → ROR map (between ROR-MAP-BEGIN and ROR-MAP-END) from ror.tsv."""
    rows = []
    for ln in pathlib.Path(tsv).read_text(encoding="utf-8").splitlines()[1:]:
        c = ln.split("\t")
        if len(c) > 1 and re.fullmatch(r"https://ror\.org/0[a-z0-9]{6}[0-9]{2}", c[1].strip()):
            rows.append((c[0].strip(), c[1].strip()))
    q = lambda x: "'" + x.replace("\\", "\\\\").replace("'", "\\'") + "'"
    block = "".join(f"    {q(i)} => {q(u)},\n" for i, u in sorted(rows))
    src = pathlib.Path(plugin).read_text(encoding="utf-8")
    new, n = re.subn(r"(// ROR-MAP-BEGIN[^\n]*\n).*?([ \t]*// ROR-MAP-END)", lambda m: m.group(1) + block + m.group(2),
                     src, flags=re.S)
    if n != 1:
        sys.exit(f"ABORT: {plugin}: no single ROR-MAP-BEGIN … ROR-MAP-END block")
    pathlib.Path(plugin).write_text(new, encoding="utf-8")
    print(f"ROR map: {len(rows)} institution(s) written into {plugin}" + ("" if new != src else " (unchanged)"))


def main():
    if sys.argv[1:2] == ["--ror"]:
        return ror_fill(sys.argv[2])
    if sys.argv[1:2] == ["--ror-php"]:
        return ror_php(sys.argv[2], sys.argv[3])
    if sys.argv[1:2] == ["--policy"]:
        out = sys.argv[2] if len(sys.argv) > 2 else "crossref_deposit_crossmark_policy.xml"
        pathlib.Path(out).write_text(policy_xml(), encoding="utf-8")
        doi = CROSSMARK_POLICY_DOI or CROSSMARK_POLICY_PLAN
        print(f"OK: {out} (policy DOI {doi} → {CROSSMARK_POLICY_URL}). Deposit it before any article deposit.")
        return
    src = sys.argv[1] if len(sys.argv) > 1 else "srom_master_v3.csv"
    load_ror(src)
    rows = list(csv.DictReader(open(src, encoding="utf-8-sig")))
    if not rows:
        sys.exit("Empty CSV.")
    r0 = rows[0]
    if "XXXXX" in r0["doi"]:
        sys.exit("ABORT: DOI prefix still 10.XXXXX — fill in the real prefix in the CSV first.")
    import re
    for r in rows:
        if not re.fullmatch(r"[a-z0-9]{8}", r["doi_suffix"]):
            sys.exit(f"ABORT: doi_suffix '{r['doi_suffix']}' ({r['article_id']}) is not a final 8-char lowercase suffix.")
    try:
        pub_y, pub_m, pub_d = r0["pub_date_online"].split("-")
        int(pub_d)
    except ValueError:
        sys.exit("ABORT: pub_date_online must be YYYY-MM-DD (currently: %r)" % r0["pub_date_online"])

    now = datetime.datetime.now()
    batch_id = f"srom-{r0['volume']}-{now:%Y%m%d%H%M%S}"
    parts, norefs = [], []
    for r in rows:
        cites, has = citations_xml(src, r["article_id"])
        if not has:
            norefs.append(r["article_id"])
        parts.append(article_xml(r, pub_y, pub_m, pub_d, cites))
    articles = "\n".join(parts)

    xml = head_xml(batch_id, now) + f"""<body>
<journal>
  <journal_metadata language="{LANG_DEFAULT}">
    <full_title>{E(JOURNAL_TITLE)}</full_title>
    <issn media_type="print">{ISSN_PRINT}</issn>
  </journal_metadata>
  <journal_issue>
{print_date_xml(r0.get("pub_date_print"), "    ")}    <publication_date media_type="online">
      <month>{pub_m}</month><day>{pub_d}</day><year>{pub_y}</year>
    </publication_date>
    <journal_volume><volume>{E(r0["volume"])}</volume></journal_volume>
  </journal_issue>
{articles}
</journal>
</body>
</doi_batch>"""
    out = sys.argv[2] if len(sys.argv) > 2 else f"crossref_deposit_srom_{r0['volume']}_{r0['year']}.xml"
    pathlib.Path(out).write_text(xml, encoding="utf-8")
    if norefs:
        print(f"note: no references file (citations/<article_id>.json) for {len(norefs)}: {', '.join(norefs)}")
    print(f"OK: {out} ({len(rows)} articles). Validate at https://www.crossref.org/02publishers/parser.html or deposit to test.crossref.org first.")

if __name__ == "__main__":
    main()
