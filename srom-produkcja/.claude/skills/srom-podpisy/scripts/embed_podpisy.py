#!/usr/bin/env python3
"""srom-podpisy: embed work/<id>/ikonografia/podpisy.md into the article's InDesign file as text boxes on the pasteboard.

  python3 embed_podpisy.py <id> [--page 11=28 ...] [--indd PATH] [--no-save] [--dry-run]

One box per caption and one per translation / pull-quote section, on a layer "Podpisy – robocze (poza stroną)", beside the
page of the illustration (left of even pages, right of odd pages), stacked from the top. Style "Podpisy" (Kanon § 10),
translations and pull quotes flush left. Inline *…* in podpisy.md -> character style Kursywa; licence names (CC BY-SA 4.0 …)
-> hyperlinks to their licence text. A box's first line is a bold label. Re-running replaces the layer (edits made in the
boxes are lost). Needs InDesign on this Mac. Refuses a file that is open with unsaved changes.
"""
import argparse, glob, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
def _work():
    d = HERE
    while d != os.path.dirname(d):
        w = os.path.join(d, "workspace", "srom-produkcja", "work")
        if os.path.isdir(w):
            return w
        d = os.path.dirname(d)
    sys.exit("work/ folder not found above the skill; set SROM_WORK")


WORK = os.environ.get("SROM_WORK") or _work()
LAYER = "Podpisy – robocze (poza stroną)"
LIC = re.compile(r"CC (BY(?:-NC)?(?:-SA)?(?:-ND)?) (\d\.\d)(?: ([A-Z]{2}))?")


def inline(line):
    """'a *b* c' -> [[text, italic]]"""
    out, pos = [], 0
    for m in re.finditer(r"\*([^*]+)\*", line):
        if m.start() > pos:
            out.append([line[pos:m.start()], 0])
        out.append([m.group(1), 1])
        pos = m.end()
    if pos < len(line):
        out.append([line[pos:], 0])
    return out


def parse(path, pagefix):
    txt = open(path, encoding="utf-8").read().split("## Notes for MB")[0]
    frames = []
    for b in re.split(r"\n---\n", txt):
        b = b.strip()
        m = re.match(r"\*\*Il\. (\d+)\*\* \(s\. (\d+)(?:–(\d+))?([^)]*)\) · (.+)", b)
        if not m:
            continue
        il, page = int(m.group(1)), pagefix.get(int(m.group(1)), int(m.group(2)))
        head = "Il. %d (s. %s%s%s) · %s" % (il, m.group(2), "–" + m.group(3) if m.group(3) else "", m.group(4), m.group(5).strip())
        codes = re.findall(r"[SX]\d+\S*?-[a-z]", m.group(5))
        span = [int(m.group(2)), int(m.group(3) or m.group(2))]
        secs = [[None, []]]
        for ln in b.split("\n", 1)[1].strip().split("\n"):
            ln = ln.strip()
            if not ln:
                continue
            lm = re.fullmatch(r"\*(.+):\*", ln)
            if lm:
                secs.append([lm.group(1), []])
            else:
                secs[-1][1].append(ln)
        for lab, lines in [s for s in secs if s[1]]:
            if lab is None:
                kind, flab = "caption", head + " — podpis"
            elif lab.startswith("Ramka z przekładem"):
                kind, flab = "translation", head + " — przekład: " + lab
            elif lab.startswith("Podpis"):
                kind, flab = "caption", head + " — " + lab[0].lower() + lab[1:]
            else:
                kind, flab = "quote", head + " — " + lab[0].lower() + lab[1:]
            text, ranges, links, left = flab, [[0, len(flab), "b"]], [], [True]
            for ln in lines:
                runs = inline(ln)
                text += "\r"
                pos = len(text)
                for t, it in runs:
                    if it:
                        ranges.append([pos, pos + len(t), "i"])
                    pos += len(t)
                    text += t
                note = bool(runs and runs[0][1] and runs[0][0].rstrip().endswith(":"))
                left.append(kind != "caption" or note)
            for lm in LIC.finditer(text):
                kindc = lm.group(1).lower()
                url = "https://creativecommons.org/licenses/%s/%s/%s" % (kindc, lm.group(2), (lm.group(3).lower() + "/") if lm.group(3) else "")
                links.append([lm.start(), lm.end(), url])
            frames.append(dict(il=il, page=page, span=span, kind=kind, codes=codes, text=text, ranges=ranges, links=links, left=left))
    return frames


def find_indd(art):
    cands = [p for p in glob.glob(os.path.join(WORK, art, "sklad", "*.indd"))
             if "backup" not in os.path.basename(p).lower() and not os.path.basename(p).startswith("~")]
    if len(cands) != 1:
        sys.exit("need exactly one InDesign file in work/%s/sklad (found %s); use --indd" % (art, cands))
    return cands[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("id")
    ap.add_argument("--page", action="append", default=[], help="N=P: put Il. N beside page P (when the layout moved)")
    ap.add_argument("--indd")
    ap.add_argument("--no-save", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    fix = {int(k): int(v) for k, v in (x.split("=") for x in a.page)}
    md = os.path.join(WORK, a.id, "ikonografia", "podpisy.md")
    indd = a.indd or find_indd(a.id)
    frames = parse(md, fix)
    print("%d boxes from %s" % (len(frames), md))
    if a.dry_run:
        for f in frames:
            print(" Il.%d %s p.%d, %d italic runs, %d links" % (f["il"], f["kind"], f["page"], sum(r[2] == "i" for r in f["ranges"]), len(f["links"])))
        return
    tmp = tempfile.mkdtemp(prefix="podpisy_")
    shutil.copy2(indd, os.path.join(tmp, os.path.basename(indd)))
    print("backup of the .indd: %s" % tmp)
    spec = os.path.join(tmp, "spec.json")
    json.dump(dict(indd=indd, layer=LAYER, pstyle="Podpisy", save=not a.no_save, frames=frames), open(spec, "w"), ensure_ascii=True)
    apps = sorted(glob.glob("/Applications/Adobe InDesign*/Adobe InDesign*.app"))
    if not apps:
        sys.exit("InDesign not found")
    name = os.path.basename(apps[-1])[:-4]
    jsx = os.path.join(HERE, "embed_podpisy.jsx")
    script = 'tell application "%s" to do script (POSIX file "%s") language javascript with arguments {"%s"}' % (name, jsx, spec)
    r = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
