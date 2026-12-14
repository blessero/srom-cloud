#!/usr/bin/env python3
"""srom-przeglad-skladu: read-only inventory of an InDesign layout (images, caption frames, tags, anchor pages).

  python3 layout_map.py <file.indd> [--anchors "phrase|phrase"] [--pages 2,6,14] [--timeout 300]

Runs layout_map.jsx in InDesign through osascript. A document that is not open is opened without a window and closed
unsaved; an open one is read as it stands (unsaved changes are reported, not saved). Needs InDesign on this Mac.
"""
import argparse, glob, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("indd"); ap.add_argument("--anchors", default=""); ap.add_argument("--pages", default="")
    ap.add_argument("--timeout", type=int, default=300)
    a = ap.parse_args()
    if not os.path.isfile(a.indd):
        sys.exit("no such file: %s" % a.indd)
    apps = sorted(glob.glob("/Applications/Adobe InDesign*/Adobe InDesign*.app"))
    if not apps:
        sys.exit("InDesign not found")
    name = os.path.basename(apps[-1])[:-4]
    q = lambda s: s.replace("\\", "\\\\").replace('"', '\\"')
    script = ['with timeout of %d seconds' % a.timeout,
              'tell application "%s" to do script (POSIX file "%s") language javascript with arguments {"%s", "%s", "%s"}'
              % (name, q(os.path.join(HERE, "layout_map.jsx")), q(os.path.abspath(a.indd)), q(a.anchors), q(a.pages)),
              'end timeout']
    cmd = ["osascript"] + sum([["-e", s] for s in script], [])
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=a.timeout + 30)
    except subprocess.TimeoutExpired:
        sys.exit("TIMEOUT: InDesign did not answer in %d s; it may still be working (check it before running again)" % a.timeout)
    print(r.stdout.strip() or r.stderr.strip())
    sys.exit(r.returncode)

if __name__ == "__main__":
    main()
