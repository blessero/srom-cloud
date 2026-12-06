"""Image tagging: spec validation (every pick tagged once, anchors found once), the verdict lines, no overwrite,
ES3 of the two InDesign scripts, and the post-import check never following the cursor in a headless run."""
import json, os, subprocess, sys, tempfile
import docx
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import image_tags

res = []
def t(name, ok, detail=""):
    res.append(ok); print(("PASS " if ok else "FAIL ") + name + ("" if ok else "\n   " + str(detail)[:800]))

d = tempfile.mkdtemp()
doc = docx.Document()
doc.add_paragraph("Pierwszy akapit o Romach w roku 1498.")
doc.add_paragraph("Drugi akapit o Grellmannie i jego książce.")
doc.save(os.path.join(d, "a.docx"))
open(os.path.join(d, "a_postimport.jsx"), "w").write("//x")
json.dump({"items": [{"id": "S1-a", "pick": "1", "cls": "A"}, {"id": "S1-b", "pick": "2", "cls": "D"},
                     {"id": "S9-x", "pick": "x", "cls": "A"}]}, open(os.path.join(d, "sheet.json"), "w"))
base = {"name": "T", "docx": "a.docx", "sheet": "sheet.json", "author": "A", "affiliation": "U", "title": "T",
        "running_head": "A – T"}
def spec(markers, **extra):
    p = os.path.join(d, "tags.json")
    json.dump(dict(base, markers=markers, **extra), open(p, "w"))
    return p
def run(p, *args):
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "image_tags.py"), p, *args], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr

good = [{"after": "w roku 1498", "lines": [["S1-a"]]}, {"after": "o Grellmannie", "lines": [["S1-b"]]}]
code, out = run(spec(good), "--check")
t("a good spec passes with the counts", code == 0 and "TAGS CHECK OK 2 markers (1 główne, 1 dodatkowe)" in out, out)
s, bad, _ = image_tags.load(spec(good))
t("tier and pick come from the sheet", image_tags.expected(s) == [("A", "S1-a", "1"), ("D", "S1-b", "2")], image_tags.expected(s))
t("tier colours come from the contact sheet template", s["colors"]["A"] == "#2f7d4f" and len(s["colors"]) >= 5, s["colors"])
for name, markers, want in [
        ("a pick left out", good[:1], "S1-b: picked in the sheet, no marker"),
        ("an unpicked item", good + [{"after": "jego książce", "lines": [["S9-x"]]}], "S9-x: not picked"),
        ("an item twice", [good[0], {"after": "o Grellmannie", "lines": [["S1-b", "S1-a"]]}], "S1-a: tagged 2x"),
        ("an anchor not in the text", [good[0], {"after": "nie ma", "lines": [["S1-b"]]}], "anchor found 0x"),
        ("an anchor found twice", [good[0], {"after": "akapit o", "lines": [["S1-b"]]}], "anchor found 2x"),
        ("two entries on one paragraph", [good[0], {"after": "Pierwszy akapit", "lines": [["S1-b"]]}], "same paragraph")]:
    code, out = run(spec(markers), "--check")
    t(f"{name} fails", code == 1 and want in out and "TAGS FAIL" in out, out)
open(os.path.join(d, "T.indd"), "w").write("MB's work")
code, out = run(spec(good))
t("an existing .indd is never overwritten", code == 1 and "not overwritten" in out and open(os.path.join(d, "T.indd")).read() == "MB's work", out)
jsx = [os.path.join(ROOT, "indesign", f) for f in ("srom_image_tags.jsx", "srom_run_on.jsx")]
tmp = []
for f in jsx:   # acorn does not read the #target directive
    p = os.path.join(d, os.path.basename(f))
    open(p, "w", encoding="utf-8").write(open(f, encoding="utf-8").read().replace("#target indesign", ""))
    tmp.append(p)
r = subprocess.run(["node", os.path.join(ROOT, "tests", "es3check.mjs"), *tmp], capture_output=True, text=True)
t("the InDesign scripts are valid ES3", "JSX-DONE" in r.stdout, r.stdout + r.stderr)
tpl = open(os.path.join(ROOT, "indesign", "srom_postimport.jsx.tpl"), encoding="utf-8").read()
t("post-import check ignores the cursor when run headless on SROM_RUNDOC",
  'if (typeof SROM_RUNDOC !== "undefined") { return null; }' in tpl)
n, ok = len(res), sum(res)
print(f"IMAGETAGS ALL PASS {n}/{n}" if ok == n else f"IMAGETAGS FAILED {n - ok}/{n}")
