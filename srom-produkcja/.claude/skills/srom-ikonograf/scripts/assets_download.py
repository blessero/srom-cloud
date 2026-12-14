"""Download the print-resolution images of an article, or of any group, into `Redakcja/2. Output/Illustrations/<Name>/`
(references/download.md). Run on the Mac (Cowork's shells reach no repository).

    assets_download.py <record dir> [--set review|picks | --ids S1-a,S4-b] [--name <Name>] [--dry-run]
    assets_download.py <record dir> --list <extra.tsv>        # files located by hand: name<TAB>url
    assets_download.py --list <list.tsv> --name <Name>        # any other group of images
    assets_download.py <record dir> --note <code> <url> <reason>   # log what a session could not get otherwise

`<record dir>` is `work/<id>/ikonografia/`. Files are named by the contact-sheet code, then the source's own file
name (`S4-b_<original>.tif`); a better copy (the row's `alt`, „lepsza kopia”) adds `_LK`, `_LK2` … after the code. `--set review` (default when the author review page exists)
takes its images, `--set picks` the rows MB marked główne or dodatkowe. A file already there is never overwritten.
Whatever cannot be had goes to `download_log.md` in the same folder; its line goes when the file arrives, and the log
goes when it is empty. A bot check is logged, never worked around; a host that answers 403 or 429 is left alone for
the rest of the run. Last line: `ASSETS <got> new, <there> already there, <missing> not downloaded -> <folder>`.
"""
import json, os, pathlib, re, subprocess, sys, time, urllib.parse

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import pobierz  # UA, REFUSED, label()

OUTPUT = HERE.parents[6] / "2. Output" / "Illustrations"
LOG = "download_log.md"
PAUSE = 3


def curl(url, out, headers):
    """(http status or '000', curl error text)."""
    r = subprocess.run(["curl", "-sSL", "--max-time", "600", "-A", pobierz.UA, "-o", str(out), "-D", str(headers), "-w", "%{http_code}", url],
                       capture_output=True, text=True)
    return r.stdout.strip() or "000", r.stderr.strip()[-160:] if r.returncode else ""


def kind(head):
    for ext, sig in ((".jpg", b"\xff\xd8"), (".png", b"\x89PNG"), (".tif", b"II*\0"), (".tif", b"MM\0*"),
                     (".gif", b"GIF8"), (".jp2", b"\0\0\0\x0cjP")):
        if head.startswith(sig):
            return ext
    return ".webp" if head[:4] == b"RIFF" and head[8:12] == b"WEBP" else ""


def why_not_image(head, url):
    h = head.lower()
    if re.search(rb"not a bot|captcha|challenge-platform|anubis|cf-chl|just a moment", h):
        return "bot check: open it in a browser and download by hand"
    if h.lstrip().startswith(b"<"):
        return "a web page, not an image file: find the file link on it"
    if head.startswith((b"%PDF", b"AT&TFORM", b"PK\x03\x04")):
        return "a PDF, DjVu or zip, not an image: the page has to be taken out of it"
    return "not an image file"


def commons(name):
    return "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name.replace(" ", "_"), safe="(),!'")


def culturalia(uuid, tmp):
    out = tmp / "entity.json"
    status, err = curl(f"https://culturalia.ro/api/core/v1/public-entities/{uuid}?lang=ro", out, tmp / "headers")
    if status != "200":
        return ""
    found = re.findall(r'"([^"]+/[^"]+\.(?:tiff?|jpe?g|png))"', out.read_text(encoding="utf-8", errors="replace"), re.I)
    paths = [p for p in found if re.match(r"\d{4}/", p)]
    return "https://resource.culturalia.ro/public/" + urllib.parse.quote(paths[0]) if paths else ""


def direct(url, tmp, offline=False):
    """A file URL for a known kind of object page; any other URL comes back as it is."""
    if m := re.search(r"commons\.wikimedia\.org/wiki/File:([^?#]+)", url):
        return commons(urllib.parse.unquote(m[1]))
    if m := re.search(r"digitale-sammlungen\.de/view/(bsb\d+)\?page=(\d+)", url):
        return f"https://api.digitale-sammlungen.de/iiif/image/v2/{m[1]}_{int(m[2]):05d}/full/full/0/default.jpg"
    if m := re.search(r"archive\.org/details/([^/?#]+)/page/(n\d+)", url):
        return f"https://archive.org/download/{m[1]}/page/{m[2]}.jpg"
    if m := re.search(r"digital\.bodleian\.ox\.ac\.uk/(?:inquire/p|objects)/([0-9a-f-]{36})", url):
        return f"https://iiif.bodleian.ox.ac.uk/iiif/image/{m[1]}/full/full/0/default.jpg"
    if m := re.search(r"culturalia\.ro/entities/([0-9a-f-]{36})", url):
        return url if offline else culturalia(m[1], tmp) or url
    return url


def row_url(row):
    """The row's main file: `full`, else from `src`, else from its object page."""
    if row.get("full"):
        return row["full"]
    src = row.get("src") or ""
    k, _, v = src.partition(":")
    if k == "commons":
        return commons(v)
    if k == "iiif":
        return v.rstrip("/") + "/full/full/0/default.jpg"
    if k == "ia":
        i, _, n = v.partition("/")
        return f"https://archive.org/download/{i}/page/{n}.jpg"
    if k == "mini":
        return v
    return row.get("page") or ""


def selected(rec, mode, ids):
    rows = {r["id"]: r for r in json.loads((rec / "kontaktowka.json").read_text(encoding="utf-8"))["items"]}
    review = rec / "author_review" / "review.json"
    if ids:
        want = ids
    elif mode == "review" or (not mode and review.exists()):
        R = json.loads(review.read_text(encoding="utf-8"))
        want = [i["id"] for s in R["sections"] for i in s["items"]]
    else:
        want = [i for i, r in rows.items() if r.get("pick") in ("1", "2")]
    unknown = [i for i in want if i not in rows]
    if unknown or not want:
        sys.exit("ASSETS FAILED: " + (f"no such code on the sheet: {', '.join(unknown)}" if unknown else
                                      "nothing selected (no review page, no picks): give --ids"))
    out = []
    for i in want:
        out.append((i, row_url(rows[i])))
        for n, a in enumerate(rows[i].get("alt") or []):
            out.append((f"{i}_LK{n + 1 if n else ''}", a.get("url", "")))
    return out


def read_list(path):
    out = []
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            f = [x.strip() for x in line.split("\t")]
            out.append((f[0], f[1] if len(f) > 1 else ""))
    return out


def read_log(p):
    rows = {}
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            f = [x.strip() for x in line.strip().strip("|").split(" | ")]
            if line.startswith("| ") and len(f) == 4 and f[0] != "code":
                rows[f[0]] = f[1:]
    return rows


def write_log(p, rows):
    if not rows:
        p.unlink(missing_ok=True)
        return
    cell = lambda s: s.replace("|", "%7C").replace("\n", " ")
    p.write_text(f"# Not downloaded: {p.parent.name}\n\nWritten by `assets_download.py`; a line goes when its file arrives."
                 " `_LK` = a better copy.\n\n| code | address | why | when |\n|---|---|---|---|\n"
                 + "".join(f"| {c} | {' | '.join(map(cell, v))} |\n" for c, v in sorted(rows.items())), encoding="utf-8")


def original(url, headers=""):
    """The source's own file name, without extension: Content-Disposition, else the address."""
    sent = (re.findall(r"filename\*=(?:UTF-8'')?\"?([^\";\r\n]+)", headers, re.I)
            or re.findall(r"filename=\"?([^\";\r\n]+)", headers, re.I))
    if sent:
        name = urllib.parse.unquote(sent[-1])
    else:
        parts = [urllib.parse.unquote(x) for x in urllib.parse.urlsplit(url).path.split("/") if x] or [""]
        name = parts[-1]
        if len(parts) >= 5 and re.match(r"(default|native)\.\w+$", name):  # IIIF: …/<id>/region/size/turn/default.jpg
            name = parts[-5]
        elif len(parts) >= 3 and parts[-2] == "page":  # Internet Archive: …/<item>/page/n194.jpg
            name = f"{parts[-3]}_{name}"
        elif len(parts) >= 2 and name in ("download", "file", "content"):
            name = parts[-2]
    name = re.sub(r"\.(jpe?g|png|tiff?|gif|jp2|webp|pdf)$", "", name.strip(), flags=re.I)
    name = re.sub(r"[/\x00-\x1f]", "-", name).strip(" .")
    return name.encode("utf-8")[:180].decode("utf-8", "ignore")


def there(folder, code):
    """Any file under this code; `S1-b_LK…` does not count as `S1-b`."""
    pat = re.compile(re.escape(code) + r"(?!_LK\d*[_.])(?:_.*)?\.(?:jpe?g|png|tiff?|gif|jp2|webp|pdf|psd)$")
    return any(pat.match(p.name) for p in folder.glob(code + "*"))


def main(argv):
    args, opt, note = [], {}, None
    it = iter(argv)
    for a in it:
        if a in ("--set", "--ids", "--name", "--list", "--outputs"):
            opt[a[2:]] = next(it)
        elif a in ("--dry-run", "--allow-file"):
            opt[a[2:]] = True
        elif a == "--note":
            note = (next(it), next(it), next(it))
        else:
            args.append(a)
    rec = pathlib.Path(args[0]).resolve() if args else None
    name = opt.get("name") or (pobierz.label(rec.parent.name) if rec else "")
    if not name or "/" in name or name.startswith("."):
        sys.exit("ASSETS FAILED: give a record folder or --name <folder name>")
    folder = pathlib.Path(opt.get("outputs") or OUTPUT) / name
    now = time.strftime("%d.%m.%Y %H:%M")
    if note:
        folder.mkdir(parents=True, exist_ok=True)
        log = read_log(folder / LOG)
        log[note[0]] = [note[1], note[2], now]
        write_log(folder / LOG, log)
        print(f"ASSETS noted {note[0]} -> {folder / LOG}")
        return 0
    if "list" in opt:
        items = read_list(opt["list"])
    elif rec:
        items = selected(rec, opt.get("set"), [x for x in opt.get("ids", "").split(",") if x])
    else:
        sys.exit("ASSETS FAILED: give a record folder or --list")
    if not opt.get("dry-run"):
        folder.mkdir(parents=True, exist_ok=True)
    log, got, had, missing, blocked = read_log(folder / LOG), 0, 0, 0, set()
    schemes = ("http://", "https://") + (("file://",) if opt.get("allow-file") else ())
    for code, url in items:
        if "/" in code or code.startswith("."):
            print(f"FAIL {code}: not a plain file name")
            missing += 1
            continue
        if there(folder, code):
            had += 1
            log.pop(code, None)
            continue
        tmp = folder / ".part"
        if opt.get("dry-run"):
            print(f"{code}\t{direct(url, tmp, offline=True)}")
            continue
        tmp.mkdir(exist_ok=True)
        file_url = direct(url, tmp)
        host = urllib.parse.urlsplit(file_url).netloc
        reason = ""
        if not url:
            reason = "no address on the sheet"
        elif not file_url.startswith(schemes) or any(h in file_url.lower() for h in pobierz.REFUSED):
            reason = "refused address (not http(s), or the journal's own site)"
        elif host and host in blocked:
            reason = "not tried: this site refused an earlier request in this run"
        else:
            part = tmp / "file"
            part.unlink(missing_ok=True)
            headers = tmp / "headers"
            headers.unlink(missing_ok=True)
            status, err = curl(file_url, part, headers)
            head = part.read_bytes()[:4000] if part.exists() else b""
            ext = kind(head)
            if err:
                reason = err
            elif status in ("403", "429"):
                blocked.add(host)
                reason = f"the site refused the request (HTTP {status}): download by hand in a browser"
            elif status not in ("200", "000"):
                reason = f"HTTP {status}"
            elif not ext:
                reason = why_not_image(head, file_url)
            else:
                sent = headers.read_text(encoding="utf-8", errors="replace") if headers.exists() else ""
                orig = original(file_url, sent)
                final = folder / ((code if orig in ("", code) else f"{code}_{orig}") + ext)
                os.replace(part, final)
                got += 1
                log.pop(code, None)
                print(f"ok   {final.name} {final.stat().st_size // 1024} KB")
            time.sleep(0 if file_url.startswith("file:") else PAUSE)
        if reason:
            missing += 1
            log[code] = [url or "-", reason, now]
            print(f"FAIL {code}: {reason}")
    if opt.get("dry-run"):
        return 0
    for f in (folder / ".part").glob("*"):
        f.unlink()
    if (folder / ".part").exists():
        (folder / ".part").rmdir()
    write_log(folder / LOG, log)
    print(f"ASSETS {got} new, {had} already there, {missing} not downloaded -> {folder}"
          + (f" (see {LOG}: {len(log)} lines)" if log else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
