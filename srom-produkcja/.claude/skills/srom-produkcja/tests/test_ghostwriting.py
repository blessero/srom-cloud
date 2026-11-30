"""srom-ghostwriting build_redline.py: a spec of (orig, new) blocks becomes a Word file whose reject view is the
author's text and accept view is the edit, paragraph for paragraph; comments anchor; --stats reports the share of
the author's words kept and the comment counts; a comment id without an anchor stops the build."""
import os, re, subprocess, sys, tempfile, zipfile, html
from xml.dom import minidom
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(os.path.dirname(ROOT), "srom-ghostwriting", "scripts", "build_redline.py")
res = []
def t(name, ok, detail=""):
    ok = bool(ok); res.append(ok); print(("PASS " if ok else "FAIL ") + name + ("" if ok else "\n   " + str(detail)[:1500]))

D = tempfile.mkdtemp()
spec = os.path.join(D, "spec.py")
open(spec, "w", encoding="utf-8").write('''# -*- coding: utf-8 -*-
BLOCKS = [
 ("title", "Tytuł - próbny", "Tytuł – próbny"),
 ("h1", "1. Wprowadzenie", "Wprowadzenie"),
 ("p", "Projekt pokazał, że Romowie współtworzyli treści. Drugie zdanie zostaje.",
       "⟪c0⟫Projekt zakładał, że Romowie będą współtworzyć treści.⟪/c0⟫ Drugie zdanie zostaje."),
 ("p", "Akapit do usunięcia.", None),
 ("p", None, "Akapit dodany przez *redakcję*."),
 ("table", [[("A", None), ("B", None)], [("1-2", "1–2"), ("x", None)]]),
]
COMMENTS = {0: "Uwaga 1: tekst tego nie pokazuje."}
''')
out = os.path.join(D, "out.docx")
r = subprocess.run([sys.executable, B, spec, out, "--date", "2026-11-30T22:00:00Z"], capture_output=True, text=True)
t("builds", r.returncode == 0 and os.path.exists(out), r.stderr)
z = zipfile.ZipFile(out)
try:
    for n in z.namelist(): minidom.parseString(z.read(n))
    t("every part is well-formed XML", True)
except Exception as e:
    t("every part is well-formed XML", False, e)
x = z.read("word/document.xml").decode()
def view(side):
    s = x
    if side == "orig": s = re.sub(r"<w:ins [^>]*>.*?</w:ins>", "", s, flags=re.S).replace("w:delText", "w:t")
    else: s = re.sub(r"<w:del [^>]*>.*?</w:del>", "", s, flags=re.S)
    ps = [html.unescape("".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", p, flags=re.S))) for p in re.findall(r"<w:p>(.*?)</w:p>", s, flags=re.S)]
    return [p for p in ps if p.strip()]
r = subprocess.run([sys.executable, B, spec, "--texts", D], capture_output=True, text=True)
for side, f in (("orig", "orig.txt"), ("new", "new.txt")):
    want = [l for l in open(os.path.join(D, f), encoding="utf-8").read().split("\n") if l.strip()]
    t(f"{side} view = {f}", view(side) == want, (view(side), want))
t("comment anchored", 'w:commentReference w:id="0"' in x and "tekst tego nie pokazuje" in z.read("word/comments.xml").decode())
t("title property from the first block", "Tytuł – próbny – redakcja" in z.read("docProps/core.xml").decode())
r = subprocess.run([sys.executable, B, spec, "--stats"], capture_output=True, text=True)
t("--stats", re.search(r"kept \d+% of the author's words", r.stdout) and "comments 1, avg 6 words" in r.stdout, r.stdout + r.stderr)
open(spec, "a", encoding="utf-8").write('COMMENTS[7] = "bez kotwicy"\n')
r = subprocess.run([sys.executable, B, spec, os.path.join(D, "bad.docx")], capture_output=True, text=True)
t("unanchored comment stops the build", r.returncode != 0 and "missing [7]" in (r.stderr + r.stdout), r.stderr)

n = len(res); print(f"GHOSTWRITING ALL PASS {n}/{n}" if all(res) else f"GHOSTWRITING FAILED {n - sum(res)}/{n}"); sys.exit(0 if all(res) else 1)
