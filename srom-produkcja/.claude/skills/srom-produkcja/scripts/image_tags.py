#!/usr/bin/env python3
"""Image tagging (assets / illustrations / photos): a fresh InDesign file of one article, no images, with a marker
{id} + square + tier letter where each picked image goes. references/image-tagging.md.

  image_tags.py <work/<id>/sklad/tags.json> --check     validate the spec (anywhere)
  image_tags.py <work/<id>/sklad/tags.json>             build <name>.indd + .idml next to the spec (Mac, InDesign)

Verdict: TAGS CHECK OK / TAGS OK / TAGS FAIL. Never overwrites an existing .indd or .idml."""
import argparse, json, os, re, shutil, subprocess, sys, zipfile
from collections import Counter
from lxml import etree

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHEET_TEMPLATE = os.path.join(SKILL, "..", "srom-ikonograf", "assets", "template", "kontaktowka.html")
SQUARES = {"1": "#1fa34a", "2": "#f5c400"}          # główne green, dodatkowe yellow (MB, 06.12.2026)
NEED = ("name", "docx", "author", "affiliation", "title", "running_head", "markers")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def tier_colours():
    """the contact sheet's own tier colours (srom-ikonograf), so a tag looks like its row there"""
    return dict(re.findall(r"--([A-F]):(#[0-9a-fA-F]{6})", open(SHEET_TEMPLATE, encoding="utf-8").read()))


def docx_paragraphs(path):
    """body paragraphs as InDesign will search them: a footnote reference is a character (U+0004) in the line"""
    root = etree.fromstring(zipfile.ZipFile(path).read("word/document.xml"))
    out, notes = [], 0
    for p in root.iter(W + "p"):
        s = ""
        for e in p.iter(W + "t", W + "footnoteReference", W + "tab"):
            if e.tag == W + "t":
                s += e.text or ""
            elif e.tag == W + "tab":
                s += "\t"
            else:
                s += "\x04"
                notes += 1
        out.append(s)
    return out, notes


def load(spec_path):
    """-> (spec with absolute paths and resolved markers, problems, docx footnote count)"""
    here = os.path.dirname(os.path.abspath(spec_path))
    spec = json.load(open(spec_path, encoding="utf-8"))
    bad = [f"spec: no '{k}'" for k in NEED if not spec.get(k)]
    if bad:
        return spec, bad, 0
    at = lambda p: os.path.normpath(os.path.join(here, p))
    spec["docx"] = at(spec["docx"])
    spec["sheet"] = at(spec.get("sheet", "../ikonografia/kontaktowka.json"))
    spec["postimport"] = at(spec.get("postimport", os.path.splitext(spec["docx"])[0] + "_postimport.jsx"))
    bad = [f"not found: {spec[k]}" for k in ("docx", "sheet", "postimport") if not os.path.exists(spec[k])]
    if bad:
        return spec, bad, 0
    items = {i["id"]: i for i in json.load(open(spec["sheet"], encoding="utf-8"))["items"]}
    picked = {k for k, i in items.items() if str(i.get("pick")) in SQUARES}
    paras, notes = docx_paragraphs(spec["docx"])
    colours = tier_colours()
    used, anchored, markers = Counter(), Counter(), []
    for m in spec["markers"]:
        hits = [n for n, p in enumerate(paras) for _ in re.finditer(re.escape(m["after"]), p)]
        if len(hits) != 1:
            bad.append(f"anchor found {len(hits)}x (needs 1; a footnote number inside it counts as a break): {m['after']}")
        else:
            anchored[hits[0]] += 1
        lines = []
        for line in m["lines"]:
            out = []
            for i in line:
                used[i] += 1
                if i not in picked:
                    bad.append(f"{i}: not picked in the sheet (główne or dodatkowe)")
                elif items[i].get("cls") not in colours:
                    bad.append(f"{i}: no rights tier in the sheet")
                else:
                    out.append([items[i]["cls"], i, str(items[i]["pick"])])
            lines.append(out)
        markers.append({"after": m["after"], "lines": lines})
    bad += [f"{i}: tagged {n}x" for i, n in used.items() if n > 1]
    bad += [f"{i}: picked in the sheet, no marker" for i in sorted(picked - set(used))]
    bad += [f"two entries tag the same paragraph: put their lines in one ({paras[n][:60]})" for n, c in anchored.items() if c > 1]
    spec.update(markers=markers, colors=colours, squares=SQUARES, page_start=spec.get("page_start", 1),
                template=os.path.join(SKILL, "indesign", "SROM_szablon_v3.idml"))
    return spec, bad, notes


def expected(spec):
    return [tuple(x) for m in spec["markers"] for line in m["lines"] for x in line]


def idrun(jsx, *args):
    al = ", ".join(json.dumps(a) for a in args)
    r = subprocess.run(["osascript", "-e", "with timeout of 1800 seconds",
                        "-e", f'tell application id "com.adobe.InDesign" to do script (POSIX file {json.dumps(jsx)}) language javascript with arguments {{{al}}}',
                        "-e", "end timeout"], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    return (r.stdout + r.stderr).strip()


def check_pdf(pdf, spec):
    """the tags as printed: every code once with its tier, squares counted by colour"""
    import pymupdf
    d = pymupdf.open(pdf)
    got = Counter((c, i) for i, c in re.findall(r"\{([^}\n]+)\}\s*(?:■|n)?\s*([A-F])(?![\w-])", "\n".join(p.get_text() for p in d)))
    want = Counter((c, i) for c, i, _ in expected(spec))
    bad = [] if got == want else [f"PDF tags differ: missing {sorted(want - got)}, extra {sorted(got - want)}"]
    squares = Counter()
    for p in d:
        for b in p.get_text("dict")["blocks"]:
            for line in b.get("lines", []):
                for s in line["spans"]:
                    if "Dingbats" in s["font"]:
                        squares["#%06x" % s["color"]] += len(s["text"].strip())
    want_sq = Counter(SQUARES[k] for _, _, k in expected(spec))
    if squares != want_sq:
        bad.append(f"PDF squares {dict(squares)}, expected {dict(want_sq)}")
    return bad


def build(spec_path, spec, notes):
    here = os.path.dirname(os.path.abspath(spec_path))
    work = os.path.join(here, "_work")
    indd, idml = (os.path.join(here, spec["name"] + e) for e in (".indd", ".idml"))
    for f in (indd, idml):
        if os.path.exists(f):
            return [f"exists, not overwritten (new 'name' in the spec, or move it): {f}"], ""
    os.makedirs(work, exist_ok=True)
    cfg = os.path.join(work, "config.json")
    json.dump(spec, open(cfg, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    jsx = os.path.join(SKILL, "indesign", "srom_image_tags.jsx")
    imp, report = os.path.join(work, "import_check.indd"), os.path.join(work, "layout.txt")
    pdf = os.path.join(work, "check.pdf")
    post_txt = os.path.join(work, "import_check_postimport.txt")
    for f in (imp, report, pdf, post_txt):          # a stale report must never pass for this run's
        if os.path.exists(f):
            os.remove(f)

    def stage(out, mode):
        r = idrun(jsx, cfg, out, report, mode, idml, pdf)
        log = open(report, encoding="utf-8").read() if os.path.exists(report) else r
        return log, [l for l in log.splitlines() if l.startswith(("ERROR", "FONT", "CLOSE ERROR"))]

    log, bad = stage(imp, "import")
    if bad or not os.path.exists(imp):
        return bad or [log], ""
    post = os.path.join(work, os.path.basename(spec["postimport"]))
    shutil.copy(spec["postimport"], post)
    # a script generated before 06.12.2026 follows the text cursor, even one in another open document
    src = open(post, encoding="utf-8").read()
    open(post, "w", encoding="utf-8").write(src.replace("var sel = selectedStory();", "var sel = null;"))
    idrun(os.path.join(SKILL, "indesign", "srom_run_on.jsx"), imp, post)
    text = open(post_txt, encoding="utf-8").read() if os.path.exists(post_txt) else ""
    if "RESULT: OK" not in text.replace("\r", "\n"):
        return [f"post-import check not clean: {post_txt}"], ""
    log, bad = stage(indd, "full")
    m = re.search(r"RESULT: pages (\d+), overset (\d+), footnotes (\d+), images (\d+)", log)
    if bad or not m:
        return bad or [log], ""
    pages, over, fn, images = map(int, m.groups())
    if over:
        bad.append(f"{over} overset stories")
    if fn != notes:
        bad.append(f"footnotes {fn} in the layout, {notes} in the DOCX")
    if images:
        bad.append(f"{images} images in the document")
    bad += check_pdf(pdf, spec)
    return bad, f"{pages} pp., {indd}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec")
    ap.add_argument("--check", action="store_true", help="validate only; no InDesign, nothing written")
    a = ap.parse_args()
    spec, bad, notes = load(a.spec)
    info = ""
    if not bad and not a.check:
        bad, info = build(a.spec, spec, notes)
    if bad:
        print("\n".join(bad))
        print(f"TAGS FAIL {len(bad)}")
        return 1
    k = Counter(x[2] for x in expected(spec))
    print(f"{'TAGS CHECK OK' if a.check else 'TAGS OK'} {sum(k.values())} markers ({k['1']} główne, {k['2']} dodatkowe)"
          + (f", {info}" if info else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
