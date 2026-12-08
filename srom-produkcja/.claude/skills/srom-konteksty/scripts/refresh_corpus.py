#!/usr/bin/env python3
"""Build (and optionally refresh) the Konteksty corpus of srom-konteksty.

Sources
  konteksty.pl/numery/<id>      Polish table of contents of every issue: block headings, authors, titles, pages,
                                and (2015-2024) the Polish abstract of each item
  konteksty.pl/summaries/<id>   the same issue in English: EN block headings, EN titles, EN summaries
  czasopisma.ispan.pl (OJS) OAI-PMH, set k: PL + EN title, abstract, keywords of the online issues (2023-)
  konteksty.pl /o-nas, /dla-autorow (with the calls for papers), OJS /wytyczne: house copy

Usage
  python3 -I refresh_corpus.py --cache DIR            rebuild corpus/ from HTML/XML already in DIR
  python3 -I refresh_corpus.py --cache DIR --fetch    first download what is missing in DIR (plus the issue list,
                                                      the two newest issues, the OAI feed and the house pages, which
                                                      change), then rebuild
The cache is untrusted web data: keep it outside the skill (for example in the session scratchpad).
Fetching is polite: one request at a time, 2 s apart, plain http for konteksty.pl (its https does not answer).
"""
import argparse, html, json, os, re, sys, time, urllib.request, xml.etree.ElementTree as ET

KT = "http://www.konteksty.pl"
OJS = "https://czasopisma.ispan.pl/index.php/k"
UA = {"User-Agent": "Mozilla/5.0 (srom-konteksty corpus builder)"}
DELAY = 2.0
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "corpus"))


def get(url, path, force=False):
    if os.path.exists(path) and os.path.getsize(path) > 0 and not force:
        return
    req = urllib.request.Request(url.replace(" ", "%20"), headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
        print("got", url, file=sys.stderr)
    except Exception as e:  # keep going; a missing page is reported, not fatal
        print("FAILED", url, e, file=sys.stderr)
    time.sleep(DELAY)


def safe(p):
    return re.sub(r"[ /]", "_", p)


def fetch(cache):
    get(KT + "/numery", f"{cache}/numery.html", force=True)
    paths = sorted(set(re.findall(r'/numery/[0-9]+,[^"]*', open(f"{cache}/numery.html", encoding="utf-8", errors="replace").read())),
                   key=lambda p: int(p.split("/")[2].split(",")[0]))
    newest = set(paths[-2:])
    for p in paths:
        i = safe(p.split("/numery/")[1])
        get(KT + p, f"{cache}/issues/{i}.html", force=p in newest)
        get(KT + p.replace("/numery/", "/summaries/"), f"{cache}/summaries/{i}.html", force=p in newest)
    for p in ["o-nas", "dla-autorow"]:
        get(f"{KT}/{p}", f"{cache}/pages/{p}.html", force=True)
    for p in ["wytyczne"]:  # OJS /CFP repeats the CFPs of konteksty.pl/dla-autorow
        get(f"{OJS}/{p}", f"{cache}/pages/ojs_{p}.html", force=True)
    # OAI-PMH, all pages
    for f in os.listdir(f"{cache}/oai") if os.path.isdir(f"{cache}/oai") else []:
        os.remove(f"{cache}/oai/{f}")
    url, n = f"{OJS}/oai?verb=ListRecords&metadataPrefix=oai_dc&set=k", 0
    while url:
        n += 1
        get(url, f"{cache}/oai/p{n}.xml", force=True)
        s = open(f"{cache}/oai/p{n}.xml", encoding="utf-8", errors="replace").read().replace("\n", " ")
        m = re.search(r"<resumptionToken[^>]*>([^<]+)</resumptionToken>", s)
        url = f"{OJS}/oai?verb=ListRecords&resumptionToken={m.group(1)}" if m else None


def clean(x):
    x = re.sub(r"<img[^>]*>", "", x)
    x = re.sub(r"<br\s*/?>", " ", x)
    x = html.unescape(re.sub(r"<[^>]+>", "", x))
    return re.sub(r"\s+", " ", x.replace("\xa0", " ")).strip()


def parse_issue(path):
    s = open(path, encoding="utf-8", errors="replace").read()
    h2 = re.search(r"<h2>(.*?)</h2>", s, re.S)
    head = clean(h2.group(1)) if h2 else ""
    m = re.search(r'<table[^>]*class="numery_spis"[^>]*>(.*?)</table>', s, re.S)
    rows = []
    if m:
        for attrs, body in re.findall(r"<tr([^>]*)>(.*?)</tr>", m.group(1), re.S):
            if "numery_naglowek" in body:
                rows.append({"k": "block", "t": clean(body)})
            elif "spis_tresci_tresc" in attrs:
                if rows and rows[-1]["k"] == "item":
                    rows[-1]["abs"] = clean(body)
            else:
                tds = [clean(t) for t in re.findall(r"<td[^>]*>(.*?)(?=<td|$)", body, re.S)]
                if len(tds) >= 2:
                    rows.append({"k": "item", "a": tds[0], "t": tds[1], "p": tds[2] if len(tds) > 2 else ""})
    return head, rows


def year(h):
    m = re.search(r"(\d{4})", h)
    return int(m.group(1)) if m else 0


def page_text(path):
    s = open(path, encoding="utf-8", errors="replace").read()
    m = (re.search(r'id="submain-left"(.*?)<div id="submain-right', s, re.S)
         or re.search(r'class="pkp_structure_main"(.*?)class="pkp_structure_sidebar', s, re.S))
    t = m.group(1) if m else s
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    t = re.sub(r"</(p|li|h\d|div|tr)>|<br\s*/?>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    t = re.sub(r"[ \t\xa0]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n\n", t).strip()


def is_polish(x):
    """konteksty.pl's Polish pages carry some English summaries (2008-2013) and site notices; keep Polish prose only."""
    if x.startswith("Przeczytaj"):
        return False
    en = len(re.findall(r"\b(the|of|and|is|in|to)\b", x))
    pl = len(re.findall(r"[ąćęłńóśźż]", x.lower())) + len(re.findall(r"\b(się|jest|nie|oraz|w|z|na)\b", x))
    return pl > en


def tsv(x):
    return (x or "").replace("\t", " ").replace("\n", " ").strip()


def build(cache):
    os.makedirs(OUT, exist_ok=True)
    issues = []
    for f in os.listdir(f"{cache}/issues"):
        if not re.match(r"\d+,", f):
            continue
        h, r = parse_issue(f"{cache}/issues/{f}")
        sf = f"{cache}/summaries/{f}"
        he, re_ = parse_issue(sf) if os.path.exists(sf) else ("", [])
        issues.append({"id": f[:-5], "head": h, "rows": r, "head_en": he, "rows_en": re_})
    issues.sort(key=lambda o: (year(o["head"]), o["head"]))

    # 1. every table of contents, blocks as headings
    with open(f"{OUT}/spisy-tresci.md", "w") as w:
        w.write("# Konteksty: spisy treści wszystkich numerów z konteksty.pl\n\n"
                "Zbudowane przez scripts/refresh_corpus.py. `###` = nagłówek bloku tematycznego (w druku kapitaliki).\n"
                "`*` w miejscu autora = materiał bez podpisu. Numery sprzed 2002 r. prawie nie mają bloków.\n")
        for o in issues:
            w.write(f"\n## {o['head']}\n")
            if o["head_en"] and o["head_en"] != o["head"]:
                w.write(f"EN: {o['head_en']}\n")
            for r in o["rows"]:
                w.write(f"\n### {r['t']}\n" if r["k"] == "block" else f"- {r['a']} — {r['t']}\n")

    # 2. block headings, PL with Konteksty's own EN where the two lists align
    with open(f"{OUT}/bloki.tsv", "w") as w:
        w.write("rok\tnumer\tblok_pl\tblok_en\n")
        for o in issues:
            pl = [r["t"] for r in o["rows"] if r["k"] == "block" and not re.fullmatch(r"\*+", r["t"])]
            en = [r["t"] for r in o["rows_en"] if r["k"] == "block" and not re.fullmatch(r"\*+", r["t"])]
            for i, b in enumerate(pl):
                e = en[i] if len(en) == len(pl) else ""
                w.write(f"{year(o['head'])}\t{tsv(o['head'])}\t{tsv(b)}\t{tsv(e)}\n")

    # 3. titles with authors, block and EN title where aligned
    with open(f"{OUT}/tytuly.tsv", "w") as w:
        w.write("rok\tnumer\tblok\tautor\ttytul_pl\ttytul_en\n")
        for o in issues:
            en_items = [r for r in o["rows_en"] if r["k"] == "item"]
            pl_items = [r for r in o["rows"] if r["k"] == "item"]
            aligned = len(en_items) == len(pl_items)
            blk, k = "", 0
            for r in o["rows"]:
                if r["k"] == "block":
                    blk = r["t"]
                    continue
                e = en_items[k]["t"] if aligned else ""
                k += 1
                w.write(f"{year(o['head'])}\t{tsv(o['head'])}\t{tsv(blk)}\t{tsv(r['a'])}\t{tsv(r['t'])}\t{tsv(e)}\n")

    # 4. abstracts: PL from konteksty.pl + OJS (deduplicated on title), EN summaries separately
    rows, seen = [], set()
    for o in issues:
        blk = ""
        for r in o["rows"]:
            if r["k"] == "block":
                blk = r["t"]
            elif r.get("abs") and len(r["abs"]) > 60 and is_polish(r["abs"]):
                rows.append([year(o["head"]), o["head"], blk, r["a"], r["t"], r["abs"], "", "konteksty.pl"])
                seen.add(r["t"][:40].lower())
    ns = {"o": "http://www.openarchives.org/OAI/2.0/", "dc": "http://purl.org/dc/elements/1.1/",
          "oai_dc": "http://www.openarchives.org/OAI/2.0/oai_dc/"}
    L = "{http://www.w3.org/XML/1998/namespace}lang"
    oai = []
    if os.path.isdir(f"{cache}/oai"):
        for f in sorted(os.listdir(f"{cache}/oai")):
            root = ET.parse(f"{cache}/oai/{f}").getroot()
            for rec in root.iter("{http://www.openarchives.org/OAI/2.0/}record"):
                md = rec.find(".//oai_dc:dc", ns)
                if md is None:
                    continue
                g = lambda t, lang=None: [(e.text or "").strip() for e in md.findall("dc:" + t, ns) if lang is None or e.get(L) == lang]
                src = [s for s in g("source") if s.startswith("Konteksty. Polska")]
                m = re.search(r"Tom (\d+) Nr ([\d-]+) \((\d{4})\): (.*?)(?:; [\d\-–]+)?$", src[0]) if src else None
                issue = f"{m.group(3)}/{m.group(2)} ({m.group(1)}) {m.group(4).strip()}" if m else (src[0] if src else "")
                t_pl, t_en = g("title", "pl-PL"), g("title", "en-US")
                d_pl, d_en = g("description", "pl-PL"), g("description", "en-US")
                rec_ = {"rok": int(m.group(3)) if m else 0, "numer": issue, "autor": "; ".join(g("creator")),
                        "tytul_pl": t_pl[0] if t_pl else "", "tytul_en": t_en[0] if t_en else "",
                        "abstrakt_pl": d_pl[0] if d_pl else "", "abstrakt_en": d_en[0] if d_en else "",
                        "slowa_pl": ", ".join(g("subject", "pl-PL")), "keywords_en": ", ".join(g("subject", "en-US"))}
                oai.append(rec_)
                if rec_["tytul_pl"] and rec_["abstrakt_pl"] and rec_["tytul_pl"][:40].lower() not in seen:
                    rows.append([rec_["rok"], issue, "", rec_["autor"], rec_["tytul_pl"], rec_["abstrakt_pl"], rec_["slowa_pl"], "OJS"])
                    seen.add(rec_["tytul_pl"][:40].lower())
    rows.sort(key=lambda r: (r[0], r[1]))
    with open(f"{OUT}/abstrakty-pl.tsv", "w") as w:
        w.write("rok\tnumer\tblok\tautor\ttytul\tabstrakt\tslowa_kluczowe\tzrodlo\n")
        for r in rows:
            w.write("\t".join(tsv(str(x)) for x in r) + "\n")
    with open(f"{OUT}/ojs-pl-en.tsv", "w") as w:
        cols = ["rok", "numer", "autor", "tytul_pl", "tytul_en", "abstrakt_pl", "abstrakt_en", "slowa_pl", "keywords_en"]
        w.write("\t".join(cols) + "\n")
        for r in sorted(oai, key=lambda r: (r["rok"], r["numer"])):
            w.write("\t".join(tsv(str(r[c])) for c in cols) + "\n")
    # the EN summaries of konteksty.pl (about 2,000, 1999-2024) are counted, not stored: ojs-pl-en.tsv gives PL/EN pairs
    en = sum(1 for o in issues for r in o["rows_en"] if r.get("abs") and len(r["abs"]) > 60)

    # 5. house copy and CFPs
    with open(f"{OUT}/strony.md", "w") as w:
        w.write("# Konteksty: teksty własne pisma (o nas, dla autorów, CFP, wytyczne)\n")
        for name, f in [("O nas (konteksty.pl)", "o-nas.html"), ("Dla autorek i autorów (konteksty.pl)", "dla-autorow.html"),
                        ("Wytyczne dla autorek i autorów (OJS)", "ojs_wytyczne.html")]:
            p = f"{cache}/pages/{f}"
            if os.path.exists(p):
                w.write(f"\n## {name}\n\n{page_text(p)}\n")

    n_blocks = sum(1 for o in issues for r in o["rows"] if r["k"] == "block")
    n_items = sum(1 for o in issues for r in o["rows"] if r["k"] == "item")
    print(json.dumps({"issues": len(issues), "blocks": n_blocks, "items": n_items, "abstracts_pl": len(rows),
                      "ojs_records": len(oai), "summaries_en": en,
                      "years": [year(issues[0]["head"]), year(issues[-1]["head"])] if issues else []}))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    ap.add_argument("--fetch", action="store_true")
    a = ap.parse_args()
    if a.fetch:
        fetch(a.cache)
    build(a.cache)
