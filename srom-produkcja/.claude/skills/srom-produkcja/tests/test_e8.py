"""E8 — kanon § 7.1: non-author notes (title note, "– przyp. tłum.", "– przyp. red.") form one asterisk series,
set by hand above the numbered notes. They must leave the Word footnotes (an InDesign story has one footnote
sequence): a marker * in its character style in the text, the notes as paragraphs at the end of the DOCX
(title note first), and nothing of them in the numbered sequence, the Ibidem logic or the note numbers."""
import os, re, sys, json, subprocess, tempfile, zipfile
from lxml import etree
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FX = os.path.join(ROOT, "tests", "fixtures")
REFS = os.path.join(FX, "kanon_refs.json")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
cfg = json.load(open(os.path.join(ROOT, "config", "styles.json"), encoding="utf-8"))
AST_P, AST_C = cfg["paragraph"]["asterisk_note"], cfg["character"]["asterisk_ref"]
res = []
def t(name, ok, detail=""):
    ok = bool(ok); res.append(ok); print(("PASS " if ok else "FAIL ") + name + ("" if ok else "\n   " + str(detail)[:1500]))

def build(md, extra=()):
    out = tempfile.mkdtemp()
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build.py"), md, "--refs", REFS, "--out", out, *extra],
                       capture_output=True, text=True)
    stem = os.path.splitext(os.path.basename(md))[0]
    rep = open(os.path.join(out, stem + "_report.md"), encoding="utf-8").read()
    return r.returncode, out, stem, rep

def ptext(p):
    return "".join(x.text or "" for x in p.iter(W + "t"))

code, out, stem, rep = build(os.path.join(FX, "e8.md"))
t("build PASS with title, translator, editorial and multi-paragraph non-author notes", code == 0, rep[:1500])
z = zipfile.ZipFile(os.path.join(out, stem + ".docx"))
sty = etree.fromstring(z.read("word/styles.xml"))
id2name = {s.get(W + "styleId"): s.find(W + "name").get(W + "val") for s in sty.iter(W + "style") if s.find(W + "name") is not None}
doc = etree.fromstring(z.read("word/document.xml"))
fn = etree.fromstring(z.read("word/footnotes.xml"))
notes = [f for f in fn.iter(W + "footnote") if f.get(W + "type") is None]
ntexts = [ptext(f) for f in notes]
t("numbered footnotes are the author's notes only (3)", len(notes) == 3, ntexts)
t("no '– przyp. tłum./red.' note among the numbered footnotes", not any(re.search(r"przyp\. (tłum|red)\.\s*$", x) for x in ntexts), ntexts)
t("author's note closed by '[… – przyp. tłum.]' stays numbered (note 3)", "wydanie polskie" in ntexts[2], ntexts)
marks = [r for r in doc.iter(W + "r") if r.find(W + "rPr/" + W + "rStyle") is not None
         and id2name.get(r.find(W + "rPr/" + W + "rStyle").get(W + "val")) == AST_C]
t("three markers * in the character style for the asterisk series", len(marks) == 3 and all(ptext(r) == "*" for r in marks),
  [ptext(r) for r in marks])
paras = list(doc.iter(W + "p"))
def pname(p):
    ps = p.find(W + "pPr/" + W + "pStyle")
    return id2name.get(ps.get(W + "val")) if ps is not None else None
ast = [ptext(p) for p in paras if pname(p) == AST_P]
t("asterisk notes: title note first, then in text order, each opening '* '",
  len(ast) == 5 and ast[0].startswith("* Pierwodruk") and ast[1].startswith("* Por.") and ast[2].startswith("* Uwaga redakcji")
  and ast[3].startswith("* Pierwszy akapit") and not ast[4].startswith("*") and ast[4].startswith("Drugi akapit"), ast)
t("asterisk notes are the last paragraphs of the document (after the bibliography)",
  [pname(p) for p in paras[-5:]] == [AST_P] * 5, [pname(p) for p in paras[-6:]])
t("title note no longer at the top of the text", pname(paras[0]) != AST_P, pname(paras[0]))
t("no Ibidem inside an asterisk note (short form instead)", not any("Ibidem" in a for a in ast) and "Cyganie na polskich drogach, s. 16" in ast[1], ast[1])
t("numbered note after a non-author note: Ibidem judged on the numbered series (the * note between does not count; "
  "Kanon § 7.3, MB 09.12.2026)", ntexts[1] == "Ibidem, s. 17.", (ntexts[1], rep[rep.find("## Ibidem replaced"):][:300]))
t("DOCX verification lines for the series pass", "[x] asterisk markers in the text = translator/editorial notes: markers 3 / notes 3" in rep
  and "[x] asterisk notes at the end = notes + title note" in rep and "[x] no translator/editorial note among the numbered" in rep, rep[:2500])
# notes for a laid-out document (MB, 09.12.2026): <stem>_przypisy.jsx carries the numbered notes with their styles,
# is ES3, and retypes a note in place: italic title back in Kursywa, the footnote number and separator untouched
pj = os.path.join(out, stem + "_przypisy.jsx")
pjs = open(pj, encoding="utf-8").read() if os.path.exists(pj) else ""
r_ = subprocess.run(["node", os.path.join(ROOT, "tests", "es3check.mjs"), pj], capture_output=True, text=True)
t("_przypisy.jsx written, valid ES3, 3 numbered notes", pjs.count("\n  [") + pjs.count("\n[") >= 3 and r_.returncode == 0, r_.stdout + r_.stderr)
r_ = subprocess.run(["node", os.path.join(ROOT, "tests", "przypisy_run.mjs"), pj, json.dumps([[0, "Stary *tekst* przypisu, s. 99."]])],
                    capture_output=True, text=True)
got = json.loads(r_.stdout)[0] if r_.returncode == 0 else {"text": r_.stderr[-500:]}
t("_przypisy.jsx retypes a note: the build's text and italics, number and separator kept",
  got.get("prefix") and got.get("same") and got["text"].startswith("J. Ficowski, *Cyganie na polskich drogach*"), got)
q = open(os.path.join(out, stem + "_pytania.md"), encoding="utf-8").read()
t("page-less citation inside a translator note -> query row with note '*'", re.search(r"\| redakcja \| odwołanie do całości dzieła[^|]*\| \* \| mroz1998", q), q)
r_ = subprocess.run(["node", os.path.join(ROOT, "tests", "przypisy_run.mjs"), pj,
                     json.dumps([[0, "Stary *tekst* przypisu, s. 99.", "* Nota tłumacza – przyp. tłum."]])], capture_output=True, text=True)
got = json.loads(r_.stdout)[0] if r_.returncode == 0 else {"text": r_.stderr[-500:]}
t("_przypisy.jsx: an asterisk note seated at the head of the footnote stays as it is, the note under it is retyped",
  got.get("kept") and got.get("same") and got["text"].startswith("J. Ficowski, *Cyganie na polskich drogach*"), got)
gw, gr = (os.path.join(ROOT, "indesign", n) for n in ("srom_gwiazdki.jsx", "srom_gwiazdki_run.jsx"))
g = open(gw, encoding="utf-8").read()
t("srom_gwiazdki.jsx: one general script, its style names are the config's; no per-article script is written",
  f'AST_CHAR = "{AST_C}"' in g and f'AST_PARA = "{AST_P}"' in g and not os.path.exists(os.path.join(out, stem + "_gwiazdki.jsx")))
t("gwiazdki.sh saves only on RESULT: OK and refuses an open document", "if (run(d)) { report(d); d.save();" in open(gr, encoding="utf-8").read()
  and "is open in InDesign" in open(gr, encoding="utf-8").read())
pi = open(os.path.join(out, stem + "_postimport.jsx"), encoding="utf-8").read()
t("_postimport.jsx expects 3 markers and 4 asterisk notes", "var AST_MARKS = 3;" in pi and "var AST_NOTES = 4;" in pi, pi[:600])
r = subprocess.run(["node", os.path.join(ROOT, "tests", "es3check.mjs"), gw, gr, os.path.join(out, stem + "_postimport.jsx")],
                   capture_output=True, text=True)
t("the three scripts valid ES3", "JSX-DONE" in r.stdout and r.stdout.count("acorn es3") + r.stdout.count("fallback") == 3, r.stdout)

# without non-author notes: nothing changes
code, out, stem, rep = build(os.path.join(FX, "sample_article.md"))
t("article without non-author notes: PASS, series checks 0 / 0", code == 0
  and "markers 0 / notes 0" in rep, rep[:1200])

# label and formula must agree (check.py, run by the build)
d = tempfile.mkdtemp()
bad = os.path.join(d, "bad.md")
open(bad, "w", encoding="utf-8").write("Tekst[^r1].\n\n[^r1]: Uwaga bez formuły.\n")
code, out, stem, rep = build(bad)
t("[^r1] without '– przyp. red.' fails the build", code == 1 and "[^r1] must end with the formula" in rep, rep[:800])

# printed numbers (--pair-src / query rows): the * series takes no number
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import check
src = os.path.join(d, "src.md"); tgt = os.path.join(d, "tgt.md")
open(src, "w", encoding="utf-8").write("A[^a1] b[^a2] c[^a3].\n\n[^a1]: X.\n\n[^a2]: Y.\n\n[^a3]: Z.\n")
open(tgt, "w", encoding="utf-8").write("A[^a1] t[^t1] b[^a2] r[^r1] c[^a3].\n\n[^a1]: X.\n\n[^t1]: T – przyp. tłum.\n\n"
                                      "[^a2]: Y.\n\n[^r1]: R – przyp. red.\n\n[^a3]: Z.\n")
t("printed numbers skip translator/editorial notes", check.printed_numbers(src, tgt) == {"a1": 1, "a2": 2, "a3": 3},
  check.printed_numbers(src, tgt))

# Kanon § 7.3 short titles (09.12.2026, [Pahulich]): a work cited twice whose title has a subtitle needs a title-short
# (final build fails, --draft warns); a title-short cut from the title ends with "…"; no full stop after the "…"
sd_ = tempfile.mkdtemp()
md_ = os.path.join(sd_, "st.md")
open(md_, "w", encoding="utf-8").write("Zdanie[^1] i dalej[^2], wreszcie[^3].\n\n[^1]: [@nsp2021, s. 4].\n\n"
                                       "[^2]: [@ficowski1985, s. 5].\n\n[^3]: [@nsp2021].\n")
R_ = json.load(open(REFS, encoding="utf-8"))
def refs_with(short):
    p_ = os.path.join(sd_, "r.json")
    json.dump([dict(x, **({"title-short": short} if x["id"] == "nsp2021" and short else {})) for x in R_], open(p_, "w", encoding="utf-8"))
    return p_
def build_r(refs_, extra=()):
    out_ = tempfile.mkdtemp()
    r_ = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build.py"), md_, "--refs", refs_, "--out", out_, *extra],
                        capture_output=True, text=True)
    return r_.returncode, open(os.path.join(out_, "st_report.md"), encoding="utf-8").read(), out_
c_, rep_, _ = build_r(refs_with(None))
c2_, rep2_, _ = build_r(refs_with(None), ["--draft"])
t("title with a subtitle, cited twice, no title-short: final build fails, --draft warns",
  c_ != 0 and "@nsp2021 has a subtitle but no title-short" in rep_ and c2_ == 0 and "no title-short" in rep2_, rep_[:900])
c_, rep_, _ = build_r(refs_with("Narodowy Spis Powszechny"))
t("title-short cut without …: named with the fix", c_ != 0 and "cuts the title without …" in rep_, rep_[:900])
c_, rep_, o_ = build_r(refs_with("Narodowy Spis Powszechny…"))
txt_ = open(os.path.join(o_, "st.txt"), encoding="utf-8").read() if os.path.exists(os.path.join(o_, "st.txt")) else ""
t("short title ending in …: no full stop after it at the end of a note", c_ == 0 and "Powszechny…\n" in txt_.replace("*", "")
  and "…." not in txt_, txt_[-400:])

# Kanon § 7.3 (09.12.2026): lead-ins inside the citation ("[Zob. @key]", "[Cyt. za @key]") keep Ibidem, lower case
cz_ = os.path.join(sd_, "cz.md")
open(cz_, "w", encoding="utf-8").write("Tekst[^1] dalej[^2] i „cytat”[^3] koniec.\n\n[^1]: [@ficowski1985, s. 4].\n\n"
                                       "[^2]: [Zob. @ficowski1985, s. 5].\n\n[^3]: [Cyt. za @ficowski1985, s. 6].\n")
o_ = tempfile.mkdtemp()
r_ = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build.py"), cz_, "--refs", REFS, "--out", o_],
                    capture_output=True, text=True)
tz_ = open(os.path.join(o_, "cz.txt"), encoding="utf-8").read() if os.path.exists(os.path.join(o_, "cz.txt")) else r_.stdout + r_.stderr
t("'[Zob. @key]' and '[Cyt. za @key]' after the same work: 'Zob. ibidem', 'Cyt. za ibidem'",
  "[2] Zob. ibidem, s. 5." in tz_ and "[3] Cyt. za ibidem, s. 6." in tz_, tz_[-500:])

n, ok = len(res), sum(res)
print(f"E8 ALL PASS {n}/{n}" if ok == n else f"E8 FAILED {n - ok}/{n}")
