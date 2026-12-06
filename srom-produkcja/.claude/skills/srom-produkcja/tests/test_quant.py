"""srom-quant generate_crossref_xml.py (30.09.2026): references from volumes/<vol>/citations/<article_id>.json become
<citation_list> after <doi_data> (Kanon § 13.1); each institution of an affiliation is its own <institution>, with a
ROR ID from volumes/ror.tsv. Offline; the output was validated against the Crossref 5.4.0 XSD when this was built."""
import csv, json, os, re, shutil, subprocess, sys, tempfile
from lxml import etree
os.environ["SROM_CROSSMARK_POLICY_DOI"] = ""     # the fixtures run with Crossmark off unless a test turns it on (CMENV)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEN = os.path.join(os.path.dirname(ROOT), "srom-quant", "scripts", "generate_crossref_xml.py")
res = []
def t(name, ok, detail=""):
    ok = bool(ok); res.append(ok); print(("PASS " if ok else "FAIL ") + name + ("" if ok else "\n   " + str(detail)[:1500]))

d = tempfile.mkdtemp()
vol = os.path.join(d, "volumes", "19"); os.makedirs(os.path.join(vol, "citations"))
cols = ["article_id", "doi_suffix", "doi", "landing_url", "pdf_url", "volume", "year", "pub_date_online", "title_pl",
        "authors_struct", "abstract_pl", "abstract_en", "pages_from", "pages_to", "language", "license_url", "pub_date_print"]
rows = [dict(zip(cols, ["SROM-19-2026-001", "ab3k9x2q", "10.12345/ab3k9x2q", "https://x.pl/a/", "https://x.pl/a.pdf", "19", "2026",
                        "2026-12-15", "Tytuł", "Anna|Nowak|Wydział Historii, Gonzaga University; Instytut X / Muzeum Y|", "abs", "abs",
                        "1", "20", "pl", "https://creativecommons.org/licenses/by/4.0/", "2026-06-30"])),
        dict(zip(cols, ["SROM-19-2026-002", "cd4m8n1p", "10.12345/cd4m8n1p", "https://x.pl/b/", "https://x.pl/b.pdf", "19", "2026",
                        "2026-12-15", "Drugi", "Jan|Lis||", "", "", "21", "30", "pl", "", ""]))]
cp = os.path.join(vol, "srom_master_v3.csv")
with open(cp, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
json.dump([{"key": "a", "doi": "10.1017/x.1", "text": "Kowalski, Jan. Tytuł & podtytuł, Kraków 2001."},
           {"key": None, "doi": "", "text": "Archiwum Narodowe w Krakowie, sygn. 1."}],
          open(os.path.join(vol, "citations", "SROM-19-2026-001.json"), "w", encoding="utf-8"), ensure_ascii=False)
open(os.path.join(d, "volumes", "ror.tsv"), "w", encoding="utf-8").write(
    "institution\tror\tror_name\tsource\nWydział Historii, Gonzaga University\thttps://ror.org/03ze70h02\tGonzaga University\ttest\n")
out = os.path.join(d, "dep.xml")
r = subprocess.run([sys.executable, GEN, cp, out], capture_output=True, text=True)
t("generator runs; the article without a references file is named", r.returncode == 0 and "SROM-19-2026-002" in r.stdout, r.stdout + r.stderr)
X = etree.parse(out) if os.path.exists(out) else None
ns = {"c": "http://www.crossref.org/schema/5.4.0"}
arts = X.findall(".//c:journal_article", ns) if X is not None else []
cl = arts[0].find("c:citation_list", ns) if arts else None
t("<citation_list> after <doi_data>, one <citation> per entry, DOI where known, text escaped",
  cl is not None and arts[0].index(cl) == arts[0].index(arts[0].find("c:doi_data", ns)) + 1
  and len(cl) == 2 and cl[0].findtext("c:doi", namespaces=ns) == "10.1017/x.1"
  and cl[0].findtext("c:unstructured_citation", namespaces=ns) == "Kowalski, Jan. Tytuł & podtytuł, Kraków 2001."
  and cl[1].find("c:doi", ns) is None and arts[1].find("c:citation_list", ns) is None, etree.tostring(arts[0]) if arts else "")
inst = arts[0].findall(".//c:institution", ns) if arts else []
t("three institutions from 'A; B / C'; ROR ID only for the one in ror.tsv",
  [i.findtext("c:institution_name", namespaces=ns) for i in inst] == ["Wydział Historii, Gonzaga University", "Instytut X", "Muzeum Y"]
  and inst[0].findtext("c:institution_id", namespaces=ns) == "https://ror.org/03ze70h02" and inst[1].find("c:institution_id", ns) is None,
  [etree.tostring(i) for i in inst])

pd = lambda a: [x.get("media_type") for x in a.findall("c:publication_date", ns)]
t("print date (C15): row with pub_date_print gets print + online publication_date, row without only online",
  arts and pd(arts[0]) == ["print", "online"] and pd(arts[1]) == ["online"]
  and arts[0].findtext("c:publication_date/c:year", namespaces=ns) == "2026", [pd(a) for a in arts])

# Crossmark (MB 28.11.2026): off by default (no <crossmark>, the licence program bare, as deposited so far); with the policy
# DOI set, <crossmark> after <pages> holds the policy, the site as domain, not exclusive, and the licence program inside
# <custom_metadata> (5.4.0 allows crossmark OR the bare programs). Validated against the 5.4.0 XSD in this session.
AI = "{http://www.crossref.org/AccessIndicators.xsd}program"
t("crossmark off (default): no <crossmark>, licence program directly in the article",
  arts and arts[0].find("c:crossmark", ns) is None and arts[0].find(AI) is not None, etree.tostring(arts[0])[:400] if arts else "")
CMENV = dict(os.environ, SROM_CROSSMARK_POLICY_DOI="10.12345/crossmark-policy")
outcm = os.path.join(d, "dep_cm.xml")
r = subprocess.run([sys.executable, GEN, cp, outcm], capture_output=True, text=True, env=CMENV)
acm = etree.parse(outcm).findall(".//c:journal_article", ns) if r.returncode == 0 else []
cmk = [a.find("c:crossmark", ns) for a in acm]
kids = lambda a: [etree.QName(x).localname for x in a]
t("crossmark on: every article has it after <pages>, before <doi_data>; policy, domain, exclusive false",
  len(acm) == 2 and all(c is not None for c in cmk)
  and all(kids(a).index("crossmark") == kids(a).index("pages") + 1 and kids(a).index("doi_data") > kids(a).index("crossmark") for a in acm)
  and all(c.findtext("c:crossmark_policy", namespaces=ns) == "10.12345/crossmark-policy"
          and c.findtext(".//c:domain", namespaces=ns) == "studiaromologica.pl"
          and c.findtext("c:crossmark_domain_exclusive", namespaces=ns) == "false" for c in cmk), r.stdout + r.stderr)
t("crossmark on: the licence program moves inside <custom_metadata>; none bare; an article without a licence has no custom_metadata",
  acm and acm[0].find(AI) is None and cmk[0].find("c:custom_metadata/" + AI.replace("{", "{", 1), ns) is not None
  and cmk[0].find("c:custom_metadata", ns).find(AI).findtext("{http://www.crossref.org/AccessIndicators.xsd}license_ref") == rows[0]["license_url"]
  and cmk[1].find("c:custom_metadata", ns) is None, etree.tostring(acm[0])[:900] if acm else "")
outv = os.path.join(d, "dep_cm18.xml")
r = subprocess.run([sys.executable, GEN, cp, outv], capture_output=True, text=True, env=dict(CMENV, SROM_CROSSMARK_EXCLUDE="19"))
t("crossmark per volume (MB 28.11.2026): an excluded volume gets none, even with the policy DOI set",
  r.returncode == 0 and "<crossmark>" not in open(outv, encoding="utf-8").read(), r.stdout + r.stderr)
envd = {k: v for k, v in os.environ.items() if not k.startswith("SROM_CROSSMARK")}
dflt = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import generate_crossref_xml as g; "
                       "print(g.CROSSMARK_POLICY_DOI, [bool(g.crossmark_for({'volume': v})) for v in ('16', '17', '18', '19', '20')])",
                       os.path.dirname(GEN)], capture_output=True, text=True, env=envd)
t("crossmark defaults (MB 28.11.2026): on, policy 10.68100/crossmark-policy; vols 17–18 out, 16 and 19–20 in",
  dflt.stdout.strip() == "10.68100/crossmark-policy [True, False, False, True, True]", dflt.stdout + dflt.stderr)
pol = os.path.join(d, "policy.xml")
r = subprocess.run([sys.executable, GEN, "--policy", pol], capture_output=True, text=True, env=CMENV)
P = etree.parse(pol) if r.returncode == 0 else None
ds = P.find(".//c:dataset", ns) if P is not None else None
t("--policy: one <database> 'Studia Romologica Crossmark Policy Statement', a dataset of type crossmark_policy with the DOI and page",
  ds is not None and ds.get("dataset_type") == "crossmark_policy"
  and P.findtext(".//c:database_metadata/c:titles/c:title", namespaces=ns) == "Studia Romologica Crossmark Policy Statement"
  and ds.findtext("c:doi_data/c:doi", namespaces=ns) == "10.12345/crossmark-policy"
  and ds.findtext("c:doi_data/c:resource", namespaces=ns).startswith("https://studiaromologica.pl/"), r.stdout + r.stderr)
# --ror-php: the mu-plugin's institution → ROR map from ror.tsv (a copy of the real plugin; malformed IDs left out)
PLUG = os.path.join(os.path.dirname(ROOT), "srom-quant", "assets", "srom-scholarly.php")
pcopy = os.path.join(d, "plugin.php"); shutil.copy(PLUG, pcopy)
rt = os.path.join(d, "ror_php.tsv")
open(rt, "w", encoding="utf-8").write("institution\tror\tror_name\tsource\nUniwersytet Jagielloński\thttps://ror.org/03bqmcz70\tx\tt\n"
                                      "Instytut O'Hara\thttps://ror.org/01yc7t268\tx\tt\nMuzeum Y\t\t\tno match\nZły\thttps://ror.org/xyz\t\tt\n")
r = subprocess.run([sys.executable, GEN, "--ror-php", rt, pcopy], capture_output=True, text=True)
blk = re.search(r"ROR-MAP-BEGIN[^\n]*\n(.*?)[ \t]*// ROR-MAP-END", open(pcopy, encoding="utf-8").read(), re.S)
t("--ror-php: the map holds the institutions with a well-formed ROR ID, quotes escaped; nothing else in the plugin changes",
  r.returncode == 0 and blk and blk.group(1) == "    'Instytut O\\'Hara' => 'https://ror.org/01yc7t268',\n    'Uniwersytet Jagielloński' => 'https://ror.org/03bqmcz70',\n"
  and re.sub(r"ROR-MAP-BEGIN.*?ROR-MAP-END", "", open(pcopy, encoding="utf-8").read(), flags=re.S)
  == re.sub(r"ROR-MAP-BEGIN.*?ROR-MAP-END", "", open(PLUG, encoding="utf-8").read(), flags=re.S), r.stdout + r.stderr + (blk.group(1) if blk else ""))
if shutil.which("php"):
    lint = subprocess.run(["php", "-l", pcopy], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    t("--ror-php: the rewritten plugin passes php -l", "No syntax errors" in lint.stdout, lint.stdout + lint.stderr)

# wikidata_qs.py: QuickStatements for the journal item and for articles with a final DOI (offline)
WQ = os.path.join(os.path.dirname(GEN), "wikidata_qs.py")
j = subprocess.run([sys.executable, WQ, "journal"], capture_output=True, text=True).stdout
t("wikidata journal: scientific journal, ISSN, Polish, Romani studies",
  j.startswith("CREATE") and "LAST\tP31\tQ5633421" in j and 'LAST\tP236\t"1689-4758"' in j and "LAST\tP921\tQ2037434" in j, j)
rows[1]["doi"] = "10.XXXXX/cd4m8n1p"
with open(cp, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
r = subprocess.run([sys.executable, WQ, "articles", cp, "--journal", "Q1"], capture_output=True, text=True)
t("wikidata articles: only final DOIs (upper case), journal, pages, date, CC BY, authors in order; placeholder DOI skipped",
  r.stdout.count("CREATE") == 1 and 'LAST\tP356\t"10.12345/AB3K9X2Q"' in r.stdout and "LAST\tP1433\tQ1" in r.stdout
  and 'LAST\tP304\t"1-20"' in r.stdout and "P577\t+2026-12-15T00:00:00Z/11" in r.stdout and "P275\tQ20007257" in r.stdout
  and 'P2093\t"Anna Nowak"\tP1545\t"1"' in r.stdout and "SROM-19-2026-002: no final DOI" in r.stderr, r.stdout + r.stderr)

# pdf_metadata.py (02.10.2026): the master row → <id>_metadane.jsx; a placeholder DOI is never written
PM = os.path.join(os.path.dirname(ROOT), "srom-quant", "scripts", "pdf_metadata.py")
r = subprocess.run([sys.executable, PM, cp, "SROM-19-2026-001", "--out", d], capture_output=True, text=True)
jsx = open(os.path.join(d, "SROM-19-2026-001_metadane.jsx"), encoding="utf-8").read() if r.returncode == 0 else ""
t("pdf_metadata: title, author, licence, DOI, pages, PRISM namespace registered",
  all(x in jsx for x in ('"prism:doi", "10.12345/ab3k9x2q"', '"dc:identifier", "doi:10.12345/ab3k9x2q"', 'CC BY 4.0', '"prism:startingPage", "1"', 'registerNamespace')), r.stdout + r.stderr + jsx[:600])
rows[0]["doi"] = "10.XXXXX/todo"
with open(cp, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
r = subprocess.run([sys.executable, PM, cp, "SROM-19-2026-001", "--out", d], capture_output=True, text=True)
jsx = open(os.path.join(d, "SROM-19-2026-001_metadane.jsx"), encoding="utf-8").read()
t("pdf_metadata: a placeholder DOI is left out and named", "prism:doi" not in jsx and "DOI not written" in r.stdout, r.stdout + jsx[:400])
es = subprocess.run(["node", os.path.join(ROOT, "tests", "es3check.mjs"), os.path.join(d, "SROM-19-2026-001_metadane.jsx")], capture_output=True, text=True)
t("pdf_metadata: valid ES3", "JSX-DONE" in es.stdout and "FAIL" not in es.stdout, es.stdout)

# mint_suffixes.py (03.10.2026): placeholders -> opaque [a-z0-9]{8}, unique across volumes, doi + landing_url follow, frozen after
MS = os.path.join(os.path.dirname(GEN), "mint_suffixes.py")
mdir = tempfile.mkdtemp(); mcols = ["article_id", "doi_suffix", "doi", "landing_url", "title_pl"]
def mwrite(p, rs):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=mcols); w.writeheader(); w.writerows(rs)
def mrow(n, suf, pre="10.XXXXX", vol=19):
    return {"article_id": f"SROM-{vol}-2026-00{n}", "doi_suffix": suf, "doi": f"{pre}/{suf}",
            "landing_url": f"https://x.pl/articles/{pre}/{suf}/", "title_pl": f"Tytuł, \"{n}\"; z przecinkiem"}
mp = os.path.join(mdir, "volumes", "19", "srom_master_v3.csv")
mwrite(mp, [mrow(1, "todo0001"), mrow(2, "todo0002"), mrow(3, "ab3k9x2q")])
mwrite(os.path.join(mdir, "volumes", "18", "srom_master_v3.csv"), [mrow(1, "zz9y8x7w", "10.12345", 18)])
before = open(mp, "rb").read()
r = subprocess.run([sys.executable, MS, mp, "--prefix", "10.12345", "--dry-run"], capture_output=True, text=True)
t("mint_suffixes --dry-run: reports, writes nothing", r.returncode == 0 and open(mp, "rb").read() == before and "dry run" in r.stdout, r.stdout + r.stderr)
r = subprocess.run([sys.executable, MS, mp, "--prefix", "10.12345"], capture_output=True, text=True)
raw = open(mp, "rb").read(); got = list(csv.DictReader(open(mp, encoding="utf-8-sig", newline="")))
sf = [g["doi_suffix"] for g in got]
t("mint_suffixes: 2 minted, the final suffix kept, all 8 chars [a-z0-9] and unique",
  r.returncode == 0 and "2 suffix(es) minted" in r.stdout and sf[2] == "ab3k9x2q" and len(set(sf)) == 3
  and all(re.fullmatch(r"[a-z0-9]{8}", s) and not s.startswith("todo") for s in sf), r.stdout + r.stderr + str(sf))
t("mint_suffixes: doi = prefix/suffix and landing_url follows, for the kept row too; other cells untouched",
  all(g["doi"] == "10.12345/" + g["doi_suffix"] and g["landing_url"] == f"https://x.pl/articles/10.12345/{g['doi_suffix']}/" for g in got)
  and got[0]["title_pl"] == 'Tytuł, "1"; z przecinkiem', got)
t("mint_suffixes: BOM and CRLF kept", raw.startswith(b"\xef\xbb\xbf") and raw.count(b"\r\n") == raw.count(b"\n") == 4, raw[:80])
r = subprocess.run([sys.executable, MS, mp, "--prefix", "10.12345"], capture_output=True, text=True)
t("mint_suffixes: second run changes nothing (suffixes freeze)", r.returncode == 0 and "0 suffix(es) minted, 0 row(s) changed" in r.stdout and open(mp, "rb").read() == raw, r.stdout + r.stderr)
r = subprocess.run([sys.executable, MS, mp, "--prefix", "10.99999"], capture_output=True, text=True)
t("mint_suffixes: a different real prefix aborts, file unchanged", r.returncode != 0 and "already has prefix 10.12345" in r.stderr and open(mp, "rb").read() == raw, r.stdout + r.stderr)
r = subprocess.run([sys.executable, MS, mp, "--prefix", "10.XXXXX"], capture_output=True, text=True)
t("mint_suffixes: placeholder prefix aborts", r.returncode != 0 and "not of the form" in r.stderr, r.stdout + r.stderr)
import importlib.util
spec = importlib.util.spec_from_file_location("mint_suffixes", MS); ms = importlib.util.module_from_spec(spec); spec.loader.exec_module(ms)
seq = iter("aaaaaaaa" + "todo1234" + "bbbbbbbb")
ms.secrets.choice = lambda alpha: next(seq)
t("mint_suffixes: the alphabet has no look-alikes 0 o 1 l i (K11 (a)); minted suffixes avoid them",
  set(ms.ALPHABET) == set("abcdefghjkmnpqrstuvwxyz23456789") and not any(c in "0o1li" for s in sf[:2] for c in s), ms.ALPHABET + str(sf))
t("mint_suffixes.mint: skips a taken suffix and a todo-looking one", ms.mint({"aaaaaaaa"}) == "bbbbbbbb", "")
mp2 = os.path.join(mdir, "volumes", "20", "srom_master_v3.csv")
mwrite(mp2, [mrow(1, "todo0001", vol=20)])
seq = iter("zz9y8x7w" + "cccccccc")          # first draw collides with volume 18's suffix
ms.run(mp2, "10.12345")
t("mint_suffixes: another volume's suffix is never reused",
  [g["doi_suffix"] for g in csv.DictReader(open(mp2, encoding="utf-8-sig", newline=""))] == ["cccccccc"], "")

# validate_master.py (C7, 08.10.2026): translators_struct on an ADAPTACJA row (adapted and translated) is not warned about
VM = os.path.join(os.path.dirname(GEN), "validate_master.py")
vdir = tempfile.mkdtemp()
def vwarn(is_tr):
    p = os.path.join(vdir, f"m_{is_tr or 'none'}.csv")
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["article_id", "is_translation", "translators_struct"])
        w.writeheader(); w.writerow({"article_id": "SROM-18-2025-003", "is_translation": is_tr, "translators_struct": "Michał|Bartosz||"})
    return subprocess.run([sys.executable, VM, p], capture_output=True, text=True).stdout
t("validate_master: translators_struct on an ADAPTACJA row → no 'not TAK' warning; on a plain row → warning",
  "is_translation is not TAK" not in vwarn("ADAPTACJA") and "is_translation is not TAK" in vwarn(""), vwarn("ADAPTACJA"))

# validate_master.py (21.10.2026): the PDF name carries the journal title in full, and pdf_url ends with it
def vpdf(fn, url):
    p = os.path.join(vdir, "m_pdf.csv")
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["article_id", "volume", "year", "pdf_file", "pdf_url"])
        w.writeheader(); w.writerow({"article_id": "SROM-18-2025-001", "volume": "18", "year": "2025", "pdf_file": fn, "pdf_url": url})
    return subprocess.run([sys.executable, VM, p], capture_output=True, text=True).stdout
U = "https://studiaromologica.pl/wp-content/uploads/archive/18-2025/"
t("validate_master: SROM_ PDF name and a pdf_url that does not end with pdf_file are errors; the full title passes",
  "not Studia_Romologica_18_2025_" in vpdf("SROM_18_2025_A_B.pdf", U + "SROM_18_2025_A_B.pdf")
  and "pdf_url does not end" in vpdf("Studia_Romologica_18_2025_A_B.pdf", U + "SROM_18_2025_A_B.pdf")
  and "pdf_file" not in vpdf("Studia_Romologica_18_2025_A_B.pdf", U + "Studia_Romologica_18_2025_A_B.pdf"),
  vpdf("Studia_Romologica_18_2025_A_B.pdf", U + "SROM_18_2025_A_B.pdf"))

# validate_master.py (review 21.10.2026): landing_url is the deposited <resource>, so exactly /articles/{doi}/ on the site
def vland(url):
    p = os.path.join(vdir, "m_land.csv")
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["article_id", "doi", "landing_url"])
        w.writeheader(); w.writerow({"article_id": "SROM-18-2025-001", "doi": "10.68100/n61tj1yi", "landing_url": url})
    return subprocess.run([sys.executable, VM, p], capture_output=True, text=True).stdout
L = "https://studiaromologica.pl/"
t("validate_master: landing_url other than https://studiaromologica.pl/articles/{doi}/ is an error (old base, no slash, www); exact form passes",
  all("landing_url" in vland(u) for u in (L + "artykul/n61tj1yi/", L + "articles/10.68100/n61tj1yi",
                                         "https://www.studiaromologica.pl/articles/10.68100/n61tj1yi/"))
  and "landing_url" not in vland(L + "articles/10.68100/n61tj1yi/"), vland(L + "artykul/n61tj1yi/"))

# cover_page.py (03.10.2026): the online metadata page from the master row, prepended to the article's PDF
import pymupdf
CV = os.path.join(os.path.dirname(GEN), "cover_page.py")
spec = importlib.util.spec_from_file_location("cover_page", CV); cv = importlib.util.module_from_spec(spec); spec.loader.exec_module(cv)
cdir = tempfile.mkdtemp()
ccols = ["article_id", "doi", "landing_url", "journal_title", "issn", "volume", "year", "publisher", "pub_date_online", "title_pl", "title_en",
         "authors_display", "authors_struct", "abstract_pl", "abstract_en", "keywords_pl", "keywords_en", "pages", "pages_from",
         "pages_to", "pdf_file", "language", "license", "license_url", "is_translation", "original_title", "original_source",
         "original_doi", "translators_struct", "pub_date_print", "editorial_period", "reviewed_work"]
def crow(n, **kw):
    r = dict(article_id=f"SROM-19-2026-00{n}", doi=f"10.12345/ab3k9x2{n}", landing_url=f"https://x.pl/articles/10.12345/ab3k9x2{n}/", journal_title="Studia Romologica", issn="1689-4758",
             volume="19", year="2026", publisher="Komitet Opieki nad Zabytkami Kultury Żydowskiej w Tarnowie",
             pub_date_online="2026-07-02", title_pl="Romowie w Polsce i w Europie", title_en="Roma in Poland and in Europe",
             authors_display="Anna Nowak, Jan Lis", authors_struct="Anna|Nowak|Uniwersytet Jagielloński|https://orcid.org/0000-0002-1825-0097 ;; Jan|Lis||",
             abstract_pl="Krótki abstrakt o Romach w Polsce.", abstract_en="A short abstract.", keywords_pl="Romowie, Polska",
             keywords_en="Roma, Poland", pages="11–14", pages_from="11", pages_to="14", pdf_file=f"Studia_Romologica_19_2026_Nowak_{n}.pdf",
             language="pl", license="CC-BY", license_url="https://creativecommons.org/licenses/by/4.0/", is_translation="",
             original_title="", original_source="", original_doi="", translators_struct="",
             pub_date_print="2026-06-30", editorial_period="marzec 2026 – czerwiec 2026")
    r.update(kw); return r
long_pl, long_en = "Długie zdanie abstraktu o Romach w Polsce. " * 80, "A long sentence of the abstract about Roma. " * 80
crs = [crow(1), crow(2, abstract_pl=long_pl, abstract_en=long_en), crow(3, abstract_pl="", abstract_en="", keywords_pl="", keywords_en="", editorial_period=""),
       crow(4, doi="10.XXXXX/todo0004", pub_date_online="2026-12-TODO", editorial_period=""), crow(5, is_translation="TAK"),
       crow(6, is_translation="TAK", translators_struct="Michał|Bartosz||", original_title="Roma", original_source="„Romani Studies”, 2024",
            original_doi="10.3828/rs.2024.3", license_url="https://creativecommons.org/licenses/by-nc-nd/4.0/")]
ccp = os.path.join(cdir, "m.csv")
with open(ccp, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=ccols); w.writeheader(); w.writerows(crs)
with open(os.path.join(os.path.dirname(cdir), "autorzy.tsv"), "w", encoding="utf-8") as f:   # ../autorzy.tsv, as volumes/
    f.write("sortuj\tosoba\torcid\tafiliacja\tnota\tkontakt\nNowak\tDr Anna Nowak\thttps://orcid.org/0000-0002-1825-0097\t\t\ta.nowak@uj.edu.pl\n"
            "Lis\tJan Lis\t\t\t\tjan.lis@x.pl\n")
with open(os.path.join(os.path.dirname(cdir), "ror.tsv"), "w", encoding="utf-8") as f:      # ../ror.tsv, as volumes/
    f.write("institution\tror\tror_name\tsource\nUniwersytet Jagielloński\thttps://ror.org/03bqmcz70\tJagiellonian University\ttest\n")
art = pymupdf.open()
for i in range(4):
    pg = art.new_page(width=cv.W, height=cv.H); pg.insert_text((72, 72), f"strona {11 + i}")
art.set_toc([[1, "Wstęp", 2]]); art.save(os.path.join(cdir, "art.pdf"))
def cvrun(*args):
    return subprocess.run([sys.executable, CV, ccp, *args, "--out", cdir], capture_output=True, text=True)
r = cvrun("SROM-19-2026-001", os.path.join(cdir, "art.pdf"))
fp = os.path.join(cdir, "Studia_Romologica_19_2026_Nowak_1.pdf")
doc = pymupdf.open(fp) if os.path.exists(fp) else None
flat = lambda pg: " ".join(pg.get_text().replace("\u00a0", " ").split())
txt = flat(doc[0]) if doc else ""
ttf = [x for x in range(1, doc.xref_length()) if doc.xref_get_key(x, "Length1")[0] != "null"] if doc else []
t("cover_page: file size — each face embedded once (not once per text block), as a subset",
  doc and 1 <= len(ttf) <= len(cv.FONTS) and all(len(doc.xref_stream_raw(x)) < 60000 for x in ttf), [(x, len(doc.xref_stream_raw(x))) for x in ttf])
t("cover_page: cover + article, page labels i, 11…14, bookmark still on the article's page",
  doc and len(doc) == 5 and [doc[i].get_label() for i in range(5)] == ["i", "11", "12", "13", "14"]
  and doc.get_toc() == [[1, "Wstęp", 3]] and "RESULT: OK" in r.stdout, r.stdout + r.stderr)
t("cover_page: page shows DOI URL, authors | ORCID | e-mail, dates and editorial period, © + licence, citation with t. 19",
  all(x in txt for x in ("https://doi.org/10.12345/ab3k9x21", "Anna Nowak | https://orcid.org/0000-0002-1825-0097 | a.nowak@uj.edu.pl",
                          "Jan Lis | jan.lis@x.pl", "Data publikacji: 30.06.2026 | Data publikacji online: 02.07.2026 | "
                          "Okres redakcji: marzec 2026 – czerwiec 2026", "© 2026 Anna Nowak, Jan Lis. Artykuł w otwartym dostępie "
                          "na licencji Creative Commons Uznanie autorstwa 4.0 (CC BY 4.0)", "„Studia Romologica”, 2026, t. 19, s. 11–14.",
                          "Romowie; Polska")), txt[:1500])
links = {l.get("uri") for l in doc[0].get_links()} if doc else set()
t("cover_page: DOI line links to the landing page; ORCID, e-mail, licence deed, site; no publisher line",
  {"https://x.pl/articles/10.12345/ab3k9x21/", "https://orcid.org/0000-0002-1825-0097", "mailto:a.nowak@uj.edu.pl",
   "https://creativecommons.org/licenses/by/4.0/deed.pl", "https://studiaromologica.pl"} <= links and "Wydawca" not in txt, links)
# identifier marks (MB 28.11.2026): ORCID iD icon before the iD, ROR icon after an institution in ror.tsv, both linked;
# Crossmark off unless CROSSMARK_POLICY_DOI is set (or --proof)
lk = [(l["uri"], l["from"]) for l in doc[0].get_links()] if doc else []
url_r = doc[0].search_for("https://orcid.org/0000-0002-1825-0097")[0] if doc else None
icon_o = [rr for u, rr in lk if u == "https://orcid.org/0000-0002-1825-0097" and abs(rr.width - 6.5) < .1]
t("cover_page: ORCID iD icon (6.5 pt, linked) just before the iD on its line",
  len(icon_o) == 1 and 0 < url_r.x0 - icon_o[0].x1 < 3 and icon_o[0].y0 < url_r.y1 and icon_o[0].y1 > url_r.y0, (icon_o, url_r))
inst_r = doc[0].search_for("Jagielloński")[0] if doc else None
icon_r = [rr for u, rr in lk if u == "https://ror.org/03bqmcz70"]
t("cover_page: ROR icon linked to ror.org right after the institution that has one; none for the author without one",
  len(icon_r) == 1 and 0 < icon_r[0].x0 - inst_r.x1 < 3 and icon_r[0].y0 < inst_r.y1 and icon_r[0].y1 > inst_r.y0
  and sum(1 for u, _ in lk if "ror.org" in u) == 1, (icon_r, inst_r))
t("cover_page: the marks leave the text layer clean (no-break spaces only)", "Uniwersytet Jagielloński" in txt and "\ufffd" not in txt, txt[:500])
t("cover_page: Crossmark off by default — no button, no dialog link, self-check says off",
  not any("crossmark" in u for u, _ in lk) and "Crossmark off" in r.stdout and "crossmark:DOI" not in doc.get_xml_metadata(), r.stdout)
cmdir = os.path.join(cdir, "cm"); os.makedirs(cmdir, exist_ok=True)
rcm = subprocess.run([sys.executable, CV, ccp, "SROM-19-2026-001", os.path.join(cdir, "art.pdf"), "--out", cmdir], capture_output=True, text=True,
                     env=dict(os.environ, SROM_CROSSMARK_POLICY_DOI="10.12345/crossmark-policy"))
dcm = pymupdf.open(os.path.join(cmdir, "Studia_Romologica_19_2026_Nowak_1.pdf")) if rcm.returncode == 0 else None
CMU = "https://crossmark.crossref.org/dialog?doi=10.12345/ab3k9x21&domain=pdf&date_stamp=2026-07-02"
cmr = [l["from"] for l in dcm[0].get_links() if l["uri"] == CMU] if dcm else []
doi_r = dcm[0].search_for("https://doi.org/10.12345/ab3k9x21")[0] if dcm else None
xm = dcm.get_xml_metadata() if dcm else ""
t("cover_page: Crossmark on — button under the DOI line, above the title, at the text column, linked to the dialog (domain=pdf, online date)",
  len(cmr) == 1 and abs(cmr[0].x0 - cv.TX) < .5 and cmr[0].y0 > doi_r.y1 and cmr[0].y1 < cv.TITLE_Y and abs(cmr[0].width - cv.CROSSMARK_W) < .5
  and "Crossmark link" in rcm.stdout and "RESULT: OK" in rcm.stdout, rcm.stdout + rcm.stderr + str(cmr))
t("cover_page: Crossmark on — XMP carries crossmark:DOI, MajorVersionDate and the pdfx pair; the XMP still parses",
  all(x in xm for x in ("<crossmark:DOI>10.12345/ab3k9x21</crossmark:DOI>", "<crossmark:MajorVersionDate>2026-07-02</crossmark:MajorVersionDate>",
                        "<pdfx:doi>10.12345/ab3k9x21</pdfx:doi>", "<pdfx:CrossmarkMajorVersionDate>2026-07-02</pdfx:CrossmarkMajorVersionDate>"))
  and etree.fromstring(xm.split("?>", 1)[1].rsplit("<?xpacket", 1)[0].encode()) is not None, xm[-700:])
t("cover_page: Crossmark leaves the header where it was (title, citation, abstracts at the same places)",
  dcm and [round(w[1], 1) for w in dcm[0].get_text("words") if w[1] > cv.TITLE_Y - 3]
  == [round(w[1], 1) for w in doc[0].get_text("words") if w[1] > cv.TITLE_Y - 3], "")
cm18 = os.path.join(cdir, "cm18"); os.makedirs(cm18, exist_ok=True)
r18 = subprocess.run([sys.executable, CV, ccp, "SROM-19-2026-001", os.path.join(cdir, "art.pdf"), "--out", cm18], capture_output=True, text=True,
                     env=dict(os.environ, SROM_CROSSMARK_POLICY_DOI="10.12345/crossmark-policy", SROM_CROSSMARK_EXCLUDE="19"))
d18 = pymupdf.open(os.path.join(cm18, "Studia_Romologica_19_2026_Nowak_1.pdf")) if r18.returncode == 0 else None
t("cover_page: no button on an article whose volume's deposit has no Crossmark (switch set, volume not listed)",
  d18 and not any("crossmark" in (l.get("uri") or "") for l in d18[0].get_links()) and "Crossmark off" in r18.stdout
  and "crossmark:DOI" not in d18.get_xml_metadata(), r18.stdout + r18.stderr)
blank = pymupdf.open().new_page()
try:
    cv.draw_marks(blank, [("orcid", "https://orcid.org/x")]); mism = False
except SystemExit as e:
    mism = "1 identifier icon(s) wanted, 0 slot(s)" in str(e)
t("cover_page: an icon without its slot stops the run (never an icon beside the wrong name)", mism)
cv.crossref.ROR["Uniwersytet Jagielloński"] = "https://ror.org/03bqmcz70"
t("cover_page: affiliation — slot after each institution with a ROR ID, separators kept; a bracketed note gets none",
  cv.affiliation("Uniwersytet Jagielloński / Muzeum Y; Uniwersytet Jagielloński").count("\u00a0</span>") == 2
  and " / Muzeum Y; " in cv.affiliation("Uniwersytet Jagielloński / Muzeum Y; Uniwersytet Jagielloński")
  and "span" not in cv.affiliation("[bez afiliacji akademickiej]"), cv.affiliation("Uniwersytet Jagielloński / Muzeum Y"))
x = doc.get_xml_metadata() if doc else ""
t("cover_page: Info + XMP metadata (title, PRISM DOI, licence)",
  doc and doc.metadata["title"] == "Romowie w Polsce i w Europie" and "<prism:doi>10.12345/ab3k9x21</prism:doi>" in x
  and "<xmpRights:WebStatement>https://creativecommons.org/licenses/by/4.0/</xmpRights:WebStatement>" in x
  and etree.fromstring(x.split("?>", 1)[1].rsplit("<?xpacket", 1)[0].encode()) is not None, x[:600])
t("cover_page: Kanon § 3.3 hard spaces (one-letter words, t., initials)",
  cv.nbsp("Romowie w Polsce i w Europie, t. 5, J. Ficowski, 5 %") == "Romowie w\u00a0Polsce i\u00a0w\u00a0Europie, t.\u00a05, J.\u00a0Ficowski, 5\u00a0%"
  and cv.nbsp("Tow. Wszechnicy") == "Tow. Wszechnicy", cv.nbsp("Romowie w Polsce i w Europie, t. 5, J. Ficowski, 5 %"))
r = cvrun("SROM-19-2026-002")
t("cover_page: one page strictly — abstracts too long → ABORT, nothing written", r.returncode != 0 and "does not fit on one page" in r.stderr
  and not os.path.exists(os.path.join(cdir, "SROM-19-2026-002_okladka.pdf")), r.stdout + r.stderr)
t("cover_page: design B — 88 % black ink, the website's red #DF261E on the edge bars, justified abstracts",
  cv.INK == "#424241" and "#df261e" in cv.CSS and "text-align:justify" in cv.p(7.5, 11.52, "x", extra="; text-align:justify")
  and doc is not None and len([d for d in doc[0].get_drawings() if d.get("fill") and abs(d["fill"][0] - 223 / 255) < .01
                               and abs(d["fill"][1] - 38 / 255) < .01 and d["rect"].height > 600]) == 2, "")
# MB's template 1.2 (04.10.2026): abstract blocks flex between the citation and 218 mm; 6.8 pt, then 6.6 pt, then stop
RNG = (250, 284)                                 # design B: 6.8 pt up to ~264 words each, 6.6 pt to ~272 (template 2: 262 / 274)
def cover_size(n):
    ws = ["Romowie", "w", "Polsce"]; ew = ["Roma", "in", "Poland"]
    row = crow(1, abstract_pl=" ".join((ws * n)[:n]), abstract_en=" ".join((ew * n)[:n]))
    try:
        d, size = cv.cover(row)
    except SystemExit:
        return None, None
    return d, size
seq = [cover_size(n)[1] for n in range(*RNG)]
t("cover_page: abstracts 6.8 pt while they fit, then 6.6 pt, then stop — never anything else",
  seq[0] == 6.8 and seq[-1] is None and set(seq) == {6.8, 6.6, None}
  and seq == sorted(seq, key=lambda v: (v is None, -(v or 0))), seq)
last = max(n for n in range(*RNG) if cover_size(n)[1] == 6.6)
dl, szl = cover_size(last)
words = dl[0].get_text("words")
kw_bottom = max(w[3] for w in words if w[4] == "KEYWORDS")
lab = {w[4]: w[0] for w in words if w[4] in ("ABSTRAKT", "ABSTRACT")}
t("cover_page: the longest abstracts that fit end above 218 mm; labels Abstrakt / Abstract share one left edge",
  szl == 6.6 and 0 < kw_bottom <= cv.ABSTRACT_BOTTOM and len(lab) == 2 and abs(lab["ABSTRAKT"] - lab["ABSTRACT"]) < .5,
  (szl, kw_bottom, cv.ABSTRACT_BOTTOM, lab))
sp = cover_size(1)[0][0]
at = lambda s: sp.search_for(s)[0]
cite_y = lambda pg: max(w[3] for w in pg.get_text("words") if w[4] == "Romologica”,")
t("cover_page: template 2 — info block left (journal · ISSN · Strony · DOI), logo right, citation within the block",
  abs(at("Studia Romologica 19/2026").x0 - cv.TX) < 2 and at("Studia Romologica 19/2026").y0 < at("ISSN 1689-4758").y0
  < at("Strony 11–14").y0 < at("https://doi.org/10.12345/ab3k9x21").y0 < cv.TITLE_Y and at("Romowie w").y0 >= cv.TITLE_Y - 1
  and cite_y(sp) <= cv.CITE_BOTTOM + 1 and abs(at("ABSTRAKT").y0 - cv.ABSTRACT_TOP) < 3, (cite_y(sp), at("ABSTRAKT")))
r = cvrun("SROM-19-2026-003"); d3 = pymupdf.open(os.path.join(cdir, "SROM-19-2026-003_okladka.pdf")) if r.returncode == 0 else None
t("cover_page: no abstracts (review) → header alone, one page", d3 and len(d3) == 1 and "ABSTRAKT" not in d3[0].get_text(), r.stdout + r.stderr)
t("cover_page: empty editorial_period → built, 'Okres redakcji' left out, dates kept", d3 and "Okres redakcji" not in d3[0].get_text()
  and "Data publikacji:" in d3[0].get_text() and "Data publikacji online:" in d3[0].get_text(), d3 and d3[0].get_text()[-300:])
r = cvrun("SROM-19-2026-004")
t("cover_page: placeholder DOI / date → ABORT, nothing written", r.returncode != 0 and "doi is a placeholder" in r.stderr
  and "pub_date_online" in r.stderr and "editorial_period" not in r.stderr and not os.path.exists(os.path.join(cdir, "SROM-19-2026-004_okladka.pdf")), r.stdout + r.stderr)
# design B (MB 21.10.2026): website typography, short title words, ranges and the original's source kept whole
t("cover_page: design B — fonts from assets/cover/fonts only (Epilogue, Fraunces, Plex Mono, label mono), text layer clean",
  doc and {re.sub(r"^[A-Z]{6}\+", "", f[3]).split()[0] for f in doc[0].get_fonts()} <= {"Epilogue", "Fraunces", "IBM", "SROM"}
  and "Roma in Poland and in Europe" in txt and "JAK CYTOWAĆ" in txt and "SŁOWA KLUCZOWE" in txt and "\ufffd" not in txt,
  (sorted({f[3] for f in doc[0].get_fonts()}) if doc else None, txt[:400]))
t("cover_page: title rule — a word of 4 letters or fewer is tied to the next; the last word stays free; dashes are not words",
  cv.title_words("Romowie w splecionej matrycy urasowienia. Jak w Brazylii oskarżono Ciganos")
  == "Romowie w\u00a0splecionej matrycy urasowienia. Jak\u00a0w\u00a0Brazylii oskarżono Ciganos"
  and cv.title_words("Porque gitano soy – romskie historie z Ameryki") == "Porque gitano soy\u00a0– romskie historie z\u00a0Ameryki"
  and cv.title_words("Roma in Europe and") == "Roma\u00a0in\u00a0Europe and"
  and cv.title_words(cv.nbsp("Romowie w Polsce")) == "Romowie w\u00a0Polsce",
  cv.title_words("Porque gitano soy – romskie historie z Ameryki"))
def page_lines(row):
    d, _ = cv.cover(row)
    return [" ".join(l.replace("\u00a0", " ").split()) for l in d[0].get_text().splitlines()]
tl = page_lines(crow(1, title_pl="Długi tytuł o Romach " * 6 + "w Polsce i na świecie oraz o tym, co z tego wynika dla nas",
                     title_en="A long title about the Roma " * 5 + "in Poland and in the World and what it all means for us"))
short_end = [l for l in tl[4:12] if l and len(re.sub(r"\W", "", l.split()[-1])) <= cv.SHORT and l.split()[-1] not in ("nas", "us")]
t("cover_page: title rule on the page — no title line ends on a short word", tl and not short_end, short_end or tl[4:12])
cl = page_lines(crow(1, title_pl="Romowie " * 9 + "x", pages="1011–1014"))
cite = " ".join(cl[[i for i, l in enumerate(cl) if l.startswith("JAK CYTOWAĆ")][0]:][:4])
t("cover_page: the page range of the citation never splits at its dash", "s. 1011–1014." in cite
  and not any(l.endswith("1011–") for l in cl), cl)
lig = page_lines(crow(1, abstract_en="Different official offices fly fluffy flags.", title_en="Different official offices"))
t("cover_page: no ligature glyphs in the text layer (ff, fi, fl read as letters)",
  "Different official offices fly fluffy flags." in " ".join(lig) and not any(c in "".join(lig) for c in "\ufb00\ufb01\ufb02\u0239"),
  [l for l in lig if "ffer" in l or "ly" in l])
# cover_idml.py (21.10.2026): the same page as an InDesign template, frames where cover_page.py puts each block
CI = os.path.join(os.path.dirname(GEN), "cover_idml.py")
tpl = os.path.normpath(os.path.join(os.path.dirname(GEN), *[".."] * 4, "SROM_okladka_szablon_MB2.idml"))
if os.path.exists(tpl):
    ip = os.path.join(cdir, "c6.idml")
    r = subprocess.run([sys.executable, CI, ccp, "SROM-19-2026-006", ip], capture_output=True, text=True)
    import zipfile
    z = zipfile.ZipFile(ip) if os.path.exists(ip) else None
    okxml = z and all(etree.fromstring(z.read(n)) is not None for n in z.namelist() if n.endswith(".xml"))
    stories = "".join(z.read(n).decode() for n in z.namelist() if n.startswith("Stories/")) if z else ""
    styles = z.read("Resources/Styles.xml").decode() if z else ""
    t("cover_idml: well-formed IDML, design B styles, website red swatch, one frame per author, title rule in the story",
      okxml and z.namelist()[0] == "mimetype" and 'Name="Okladka web:Tytul EN"' in styles and 'Ligatures="false"' in styles
      and 'ColorValue="223 38 30"' in z.read("Resources/Graphic.xml").decode() and "Jan Lis" in stories and "Anna Nowak" in stories
      and "Roma\u00a0in\u00a0Poland and\u00a0in\u00a0Europe" in stories
      and len([n for n in z.namelist() if n.startswith("Stories/")]) == 13, r.stdout + r.stderr)
t("cover_page: the original's source gets Kanon § 3.3 hard spaces (t. 34)",
  "t.\u00a034" in cv.pl("„Romani Studies”, 2024, t. 34, nr 1"), cv.pl("„Romani Studies”, 2024, t. 34, nr 1"))
r = cvrun("SROM-19-2026-004", "--proof"); pf = os.path.join(cdir, "SROM-19-2026-004_okladka_proof.pdf")
rp = cvrun("SROM-19-2026-001", "--proof"); pf1 = os.path.join(cdir, "SROM-19-2026-001_okladka_proof.pdf")
t("cover_page --proof: the Crossmark button is shown (the page as it will be once Crossmark is on); not with a placeholder DOI",
  os.path.exists(pf1) and any("crossmark.crossref.org/dialog" in (l.get("uri") or "") for l in pymupdf.open(pf1)[0].get_links())
  and not any("crossmark" in (l.get("uri") or "") for l in pymupdf.open(pf)[0].get_links()), rp.stdout + rp.stderr)
t("cover_page --proof: written as *_proof, marked PODGLĄD", os.path.exists(pf) and "PODGLĄD" in pymupdf.open(pf)[0].get_text()
  and "PROOF" in r.stdout, r.stdout + r.stderr)
r = cvrun("SROM-19-2026-005"); d5 = pymupdf.open(os.path.join(cdir, "SROM-19-2026-005_okladka.pdf")) if r.returncode == 0 else None
t("cover_page: translation without translators_struct (editorial, unsigned: Kanon § 12.2.3) → built, no translator line",
  d5 is not None and "TŁUMACZENIE" not in flat(d5[0]), r.stdout + r.stderr)
r = cvrun("SROM-19-2026-006"); d6 = pymupdf.open(os.path.join(cdir, "SROM-19-2026-006_okladka.pdf")) if r.returncode == 0 else None
t6 = flat(d6[0]) if d6 else ""
t("cover_page: translation → translator, Pierwodruk linked to the original's DOI; CC BY-NC-ND named in Polish",
  all(x in t6 for x in ("TŁUMACZENIE Michał Bartosz", "PIERWODRUK Roma, „Romani Studies”, 2024, https://doi.org/10.3828/rs.2024.3",
                        "Użycie niekomercyjne – Bez utworów zależnych 4.0 (CC BY-NC-ND 4.0)"))
  and {"https://doi.org/10.3828/rs.2024.3", "https://creativecommons.org/licenses/by-nc-nd/4.0/deed.pl"} <= {l.get("uri") for l in d6[0].get_links()}
  and cite_y(d6[0]) <= cv.CITE_BOTTOM + 1, r.stdout + r.stderr + t6[:800])
# Kanon § 12.2.9 (06.12.2026): an original sent to us in another language, first published in our translation:
# is_translation=TAK, original_title in its language, original_source/original_doi empty, English title ours.
# No „Pierwodruk” on the cover (PDF or IDML), no isTranslationOf; language="en" on the original title only for an English one.
o9 = crow(7, is_translation="TAK", original_title="Los gitanos de Andalucía", title_en="The Gitanos of Andalusia")
o9en = crow(8, is_translation="TAK", original_title="Roma in Poland", title_en="Roma in Poland and in Europe")
o9dir = tempfile.mkdtemp(dir=os.path.dirname(cdir)); o9p = os.path.join(o9dir, "m.csv")
with open(o9p, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=ccols); w.writeheader(); w.writerows([o9, o9en])
r = subprocess.run([sys.executable, CV, o9p, "SROM-19-2026-007", "--out", o9dir], capture_output=True, text=True)
p9 = os.path.join(o9dir, "SROM-19-2026-007_okladka.pdf")
t9 = flat(pymupdf.open(p9)[0]) if r.returncode == 0 and os.path.exists(p9) else ""
_ci = importlib.util.spec_from_file_location("cover_idml", os.path.join(os.path.dirname(GEN), "cover_idml.py"))
ci = importlib.util.module_from_spec(_ci); _ci.loader.exec_module(ci)
st9 = ci.content(o9)
t("Kanon § 12.2.9: original sent to us (title, no source, no DOI) → cover built, no PIERWODRUK, no translator; IDML no Pierwodruk frame",
  t9 and "PIERWODRUK" not in t9 and "TŁUMACZENIE" not in t9 and "tlumaczenie" not in st9, r.stdout + r.stderr + t9[:400])
out9, o9x = os.path.join(o9dir, "dep9.xml"), os.path.join(o9dir, "x.csv")
o9base = dict(zip(cols, ["", "", "", "https://x.pl/a/", "https://x.pl/a.pdf", "19", "2026", "2026-12-15", "Tytuł", "Jan|Lis||",
                         "abs", "abs", "1", "20", "pl", "https://creativecommons.org/licenses/by/4.0/", "2026-06-30"]))
with open(o9x, "w", encoding="utf-8", newline="") as f:      # the deposit's own columns (cols above) + the translation ones
    xc = cols + ["title_en", "is_translation", "original_title", "original_source", "original_doi"]
    w = csv.DictWriter(f, fieldnames=xc); w.writeheader()
    for n, o in ((7, o9), (8, o9en)):
        w.writerow(dict(o9base, article_id=f"SROM-19-2026-00{n}", doi_suffix=f"ab3k9x2{n}", doi=f"10.12345/ab3k9x2{n}",
                        **{k: o[k] for k in ("title_en", "is_translation", "original_title", "original_source", "original_doi")}))
r = subprocess.run([sys.executable, GEN, o9x, out9], capture_output=True, text=True)
x9 = open(out9, encoding="utf-8").read() if os.path.exists(out9) else ""
t("Kanon § 12.2.9: deposit → no isTranslationOf; original title kept, language='en' only for the English original",
  r.returncode == 0 and "isTranslationOf" not in x9 and "<original_language_title>Los gitanos de Andalucía</original_language_title>" in x9
  and '<original_language_title language="en">Roma in Poland</original_language_title>' in x9, r.stdout + r.stderr + x9[:600])
rwk = "Jan Kowalski, *Romowie w Polsce. Studium przypadku*, t. 1–3, red. A. Nowak, Warszawa: Wydawnictwo Naukowe, 2025, s. 412. " * 2
crs += [crow(10, reviewed_work="Jan Kowalski, *Romowie*, Kraków 2025, s. 200."), crow(11, reviewed_work=rwk)]
with open(ccp, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=ccols); w.writeheader(); w.writerows(crs)
cvrun("SROM-19-2026-0010"); cvrun("SROM-19-2026-0011")
d10, d11 = (pymupdf.open(os.path.join(cdir, f"SROM-19-2026-00{n}_okladka.pdf")) for n in (10, 11))
t10 = flat(d10[0])
t("cover_page: reviewed_work → „RECENZJA” + the entry, title in italics; no line when empty (C36)",
  "RECENZJA Jan Kowalski, Romowie, Kraków 2025, s. 200." in t10 and "RECENZJA" not in flat(pymupdf.open(os.path.join(cdir, "SROM-19-2026-005_okladka.pdf"))[0])
  and any("Italic" in sp["font"] or "Ital" in sp["font"] for b in d10[0].get_text("dict")["blocks"] for l in b.get("lines", []) for sp in l["spans"] if sp["text"].strip() == "Romowie"),
  t10[:600])
t("cover_page: a long reviewed_work keeps the citation above CITE_BOTTOM (C36)", "RECENZJA" in flat(d11[0]) and cite_y(d11[0]) <= cv.CITE_BOTTOM + 1, cite_y(d11[0]))
r = cvrun("SROM-19-2026-001", os.path.join(cdir, "art.pdf"))
t("cover_page: article PDF page count = CSV range → no warning", "article PDF has" not in r.stdout
  and "RESULT: OK" in r.stdout, r.stdout)
crs[1].update(pages_to="20", abstract_pl="Krótki.", abstract_en="Short.")
with open(ccp, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=ccols); w.writeheader(); w.writerows(crs)
r = cvrun("SROM-19-2026-002", os.path.join(cdir, "art.pdf"))
t("cover_page: article PDF page count ≠ CSV range → warning, RESULT: CHECK", "article PDF has 4 pages, the CSV says 11–20 (10)" in r.stdout
  and "RESULT: CHECK" in r.stdout, r.stdout)

# text-layer repair (Cowork C6, 06.10.2026): fix_actualtext.py runs on the article before the cover goes in. Fixture: three
# pages of the vol. 18 PDF (Ostendorf, InDesign export of 13.05.2026); the cut lost the structure tree, so the tests add one.
import pikepdf
FX = os.path.join(ROOT, "tests", "fixtures", "pdf", "vol18_actualtext_3pp.pdf")
CLEAN = pymupdf.TEXT_PRESERVE_WHITESPACE | pymupdf.TEXT_MEDIABOX_CLIP          # as pdftotext: no CIDs for unknown Unicode
fffd = lambda d, pages, fl=CLEAN: sum(d[i].get_text(flags=fl).count("�") for i in pages)
mcids = lambda d, pages: sum(d[i].read_contents().count(b"/MCID") for i in pages)
def variant(name, lang=None, vp=None, break_spans=False):
    p = pikepdf.open(FX)
    p.Root.MarkInfo = pikepdf.Dictionary(Marked=True)
    st = p.make_indirect(pikepdf.Dictionary(Type=pikepdf.Name.StructTreeRoot, ParentTree=pikepdf.Dictionary(Nums=[])))
    st.K = p.make_indirect(pikepdf.Dictionary(Type=pikepdf.Name.StructElem, S=pikepdf.Name.Document, P=st))
    p.Root.StructTreeRoot = st
    if lang:
        p.Root.Lang = pikepdf.String(lang)
    if vp is not None:
        p.Root.ViewerPreferences = vp
    if break_spans:      # an operator between EMC and the accent glyph: the leftover case the repair does not touch
        for pg in p.pages:
            out = []
            for ins in pikepdf.parse_content_stream(pg):
                out.append(ins)
                if ins.operator == pikepdf.Operator("EMC"):
                    out += [pikepdf.ContentStreamInstruction([], pikepdf.Operator(o)) for o in ("BX", "EX")]
            pg.obj.Contents = p.make_stream(pikepdf.unparse_content_stream(out))
    path = os.path.join(cdir, name + ".pdf"); p.save(path); return path
fx = pymupdf.open(FX)
fxt = "".join(fx[i].get_text(flags=CLEAN) for i in range(3))
t("text layer: the fixture shows the defect (152 U+FFFD, 151 right after the accented letter its span gives: „Romó�”)",
  fffd(fx, range(3)) == 152 and len(re.findall("[óśżńćźáéí]�", fxt)) == 151 and "Romó�" in fxt, fffd(fx, range(3)))
crs += [crow(7, pages="29–31", pages_from="29", pages_to="31", pdf_file="Studia_Romologica_19_2026_Fix_7.pdf"),
        crow(8, pages="29–31", pages_from="29", pages_to="31", pdf_file="Studia_Romologica_19_2026_Fix_8.pdf"),
        crow(9, pages="29–31", pages_from="29", pages_to="31", pdf_file="Studia_Romologica_19_2026_Fix_9.pdf", language="en")]
with open(ccp, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=ccols); w.writeheader(); w.writerows(crs)
r = cvrun("SROM-19-2026-007", variant("tagged"))
d7 = pymupdf.open(os.path.join(cdir, "Studia_Romologica_19_2026_Fix_7.pdf")) if r.returncode == 0 else None
t("text layer: U+FFFD 152 → 0, for readers with and without ActualText; „Romów” searchable",
  d7 and fffd(d7, range(1, 4)) == 0 and fffd(d7, range(1, 4), CLEAN | pymupdf.TEXT_IGNORE_ACTUALTEXT) == 0
  and d7[1].search_for("Romów") and "text layer: 149 accent glyph(s) moved" in r.stdout, r.stdout + r.stderr)
t("text layer: the article's pages render pixel-identical at 150 dpi",
  d7 and all(d7[i + 1].get_pixmap(dpi=150).samples == fx[i].get_pixmap(dpi=150).samples for i in range(3)), "")
t("text layer: MarkInfo, StructTreeRoot, all 150 MCIDs and the ActualText spans kept",
  d7 and mcids(d7, range(1, 4)) == mcids(fx, range(3)) == 150
  and sum(d7[i].read_contents().count(b"/ActualText") for i in range(1, 4)) == sum(fx[i].read_contents().count(b"/ActualText") for i in range(3)) + 3
  and d7.xref_get_key(d7.pdf_catalog(), "MarkInfo/Marked")[1] == "true" and d7.xref_get_key(d7.pdf_catalog(), "StructTreeRoot/K/S")[1] == "/Document", "")
# C15 (14.10.2026): a precomposed letter + a zero-width accent glyph in one TJ read „ć” + a second acute after repair 2
import unicodedata
def doubled(d, pages):
    tx = "".join(d[k].get_text(flags=CLEAN) for k in pages)
    return sum(1 for i, c in enumerate(tx) if i and unicodedata.combining(c) and c in unicodedata.normalize("NFD", tx[i - 1]))
sys.path.insert(0, os.path.dirname(GEN)); import fix_actualtext as fa
nowrap = pikepdf.open(FX); _w = fa.wrap_doubled; fa.wrap_doubled = lambda ins, fonts: (ins, 0)
try: fa.repair(nowrap)
finally: fa.wrap_doubled = _w
nwp = os.path.join(cdir, "nowrap.pdf"); nowrap.save(nwp)
t("text layer: without the third repair the fixture reads 3 doubled accents; with it 0 (MuPDF and pdftotext)",
  doubled(pymupdf.open(nwp), range(3)) == 3 and d7 and doubled(d7, range(1, 4)) == 0
  and "3 doubled accent(s) wrapped" in r.stdout, (doubled(pymupdf.open(nwp), range(3)), r.stdout))
pt = subprocess.run(["pdftotext", "-enc", "UTF-8", os.path.join(cdir, "Studia_Romologica_19_2026_Fix_7.pdf"), "-"], capture_output=True, text=True).stdout \
     if shutil.which("pdftotext") else None
t("text layer: pdftotext reads no doubled accent in the covered file (skipped without poppler)",
  pt is None or not any(unicodedata.combining(c) and c in unicodedata.normalize("NFD", pt[i - 1]) for i, c in enumerate(pt) if i), "")
t("text layer: repair is idempotent (second run: 0 spans, 0 wrapped)", (lambda q: (q.append(fa.repair(pikepdf.open(os.path.join(cdir, "Studia_Romologica_19_2026_Fix_7.pdf")))) or q[0][0] == 0 and q[0][2] == 0))([]), "")
t("text layer: repaired file gets its cover (labels i, 29–31, DOI); /Lang pl and DisplayDocTitle set; self-check line",
  d7 and len(d7) == 4 and [d7[i].get_label() for i in range(4)] == ["i", "29", "30", "31"]
  and "https://doi.org/10.12345/ab3k9x27" in d7[0].get_text()
  and "self-check: U+FFFD 0 · pages 4 · tagged yes · /Lang pl · DisplayDocTitle true · DOI in XMP yes" in r.stdout
  and "RESULT: OK" in r.stdout, r.stdout + r.stderr)
r = cvrun("SROM-19-2026-008", variant("tagged_lang", lang="pl-PL", vp=pikepdf.Dictionary(HideToolbar=False)))
p8 = pikepdf.open(os.path.join(cdir, "Studia_Romologica_19_2026_Fix_8.pdf")) if r.returncode == 0 else None
t("text layer: the export's own /Lang and ViewerPreferences kept, DisplayDocTitle added",
  p8 is not None and str(p8.Root.Lang) == "pl-PL" and p8.Root.ViewerPreferences.HideToolbar is False
  and p8.Root.ViewerPreferences.DisplayDocTitle is True and "RESULT: OK" in r.stdout, r.stdout + r.stderr)
r = cvrun("SROM-19-2026-009", os.path.join(cdir, "tagged_lang.pdf"))
t("text layer: /Lang of the PDF ≠ the CSV's language → warning, RESULT: CHECK",
  "the PDF's /Lang is pl-PL, the CSV's language is en" in r.stdout and "RESULT: CHECK" in r.stdout, r.stdout + r.stderr)
r = cvrun("SROM-19-2026-007", variant("leftover", break_spans=True))
t("text layer: the known leftovers (accent glyph not next after the span) are left as they are and counted, not hidden",
  "text layer: 0 accent glyph(s) moved" in r.stdout and "self-check: U+FFFD 152 ·" in r.stdout, r.stdout + r.stderr)

# check_deposit.py (C15 addendum, 14.10.2026): the deposit XML against the master CSV, contributor by contributor. Fixture: four
# articles through the real generator; 002 has an author without ORCID (not a fault, but named as such), 003 a reference with
# U+FFFD, 004 a page range edited in the CSV after the XML was made.
CD = os.path.join(os.path.dirname(GEN), "check_deposit.py")
cdd = tempfile.mkdtemp(); cvol = os.path.join(cdd, "volumes", "19"); os.makedirs(os.path.join(cvol, "citations"))
ccols = cols + ["pdf_file"]
def drow(n, authors, pf, pt):
    return dict(zip(ccols, [f"SROM-19-2026-00{n}", f"ef5g6h7{n}", f"10.12345/ef5g6h7{n}", f"https://x.pl/{n}/", f"https://x.pl/{n}.pdf", "19",
                            "2026", "2026-12-15", f"Tytuł {n}", authors, "", "", pf, pt, "pl", "https://creativecommons.org/licenses/by/4.0/",
                            "2026-06-30", f"Studia_Romologica_{n}.pdf"]))
drows = [drow(1, "Anna|Nowak|Gonzaga University|https://orcid.org/0000-0001-9421-9385", "1", "20"),
         drow(2, "Jan|Lis||", "21", "30"),
         drow(3, "Ewa|Kos|Muzeum Y|https://orcid.org/0000-0002-1825-0097", "31", "40"),
         drow(4, "Piotr|Wolny||", "41", "50")]
dcp = os.path.join(cvol, "srom_master_v3.csv")
def dwrite(rs):
    with open(dcp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ccols); w.writeheader(); w.writerows(rs)
dwrite(drows)
for n, txt in ((1, "Kowalski, Jan. Tytuł, Kraków 2001."), (3, "Zniszczony � przypis, Kraków 2002.")):
    json.dump([{"key": "a", "doi": "", "text": txt}], open(os.path.join(cvol, "citations", f"SROM-19-2026-00{n}.json"), "w", encoding="utf-8"),
              ensure_ascii=False)
open(os.path.join(cdd, "volumes", "ror.tsv"), "w", encoding="utf-8").write("institution\tror\tror_name\tsource\n")
dxml = os.path.join(cdd, "dep.xml")
subprocess.run([sys.executable, GEN, dcp, dxml], capture_output=True, text=True)
drows[3]["pages_to"] = "55"; dwrite(drows)
def cdrun(*a): return subprocess.run([sys.executable, CD, dcp, dxml, *a], capture_output=True, text=True)
r = cdrun()
t("check_deposit: damaged reference and wrong page are caught, exit 1, last line reports 2 of 4 failing",
  r.returncode == 1 and r.stdout.strip().splitlines()[-1] == "DEPOSIT CHECK FAILED 2/4"
  and "references with damaged text" in r.stdout and "U+FFFD" in r.stdout and "pages 41–50 vs CSV 41–55" in r.stdout, r.stdout + r.stderr)
t("check_deposit: every contributor named with the ORCID the XML carries; the one without says so",
  "Anna Nowak (0000-0001-9421-9385)" in r.stdout and "Jan Lis (no ORCID)" in r.stdout and "Ewa Kos (0000-0002-1825-0097)" in r.stdout, r.stdout)
t("check_deposit: the clean articles are marked OK, the faulty ones !!",
  re.search(r"^OK 001 ", r.stdout, re.M) and re.search(r"^OK 002 ", r.stdout, re.M)
  and re.search(r"^!! 003 ", r.stdout, re.M) and re.search(r"^!! 004 ", r.stdout, re.M), r.stdout)
dwrite(drows[:2]); x2 = os.path.join(cdd, "dep2.xml")
subprocess.run([sys.executable, GEN, dcp, x2], capture_output=True, text=True)
r = subprocess.run([sys.executable, CD, dcp, x2], capture_output=True, text=True)
t("check_deposit: a clean volume ends DEPOSIT CHECK OK 2/2, exit 0",
  r.returncode == 0 and r.stdout.strip().splitlines()[-1] == "DEPOSIT CHECK OK 2/2", r.stdout + r.stderr)

# check_deposit.py --site (review 21.10.2026): a deposited address that 301s is a fault and is not followed; a page that
# answers 200 itself with the right citation_doi passes. Local server, no network.
import http.server, threading
class Site(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path.startswith("/moved/"):
            self.send_response(301); self.send_header("Location", "/p/1/"); self.end_headers(); return
        body = b"%PDF-1.4 x" if self.path.endswith(".pdf") else b'<meta name="citation_doi" content="10.12345/ef5g6h71">'
        self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
srv = http.server.HTTPServer(("127.0.0.1", 0), Site); threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}"
def siterun(landing):
    row = dict(drows[0], landing_url=base + landing, pdf_url=base + "/1.pdf"); dwrite([row])
    x = os.path.join(cdd, "dep_site.xml"); subprocess.run([sys.executable, GEN, dcp, x], capture_output=True, text=True)
    return subprocess.run([sys.executable, CD, dcp, x, "--site"], capture_output=True, text=True, env=dict(os.environ, SROM_PACE="0"))
r1, r2 = siterun("/moved/1/"), siterun("/p/1/")
srv.shutdown()
t("check_deposit --site: a landing page that 301s fails (redirect named, not followed); one answering 200 itself passes",
  r1.returncode == 1 and f"landing page 301 → /p/1/" in r1.stdout and r2.returncode == 0
  and r2.stdout.strip().splitlines()[-1] == "DEPOSIT CHECK OK 1/1", r1.stdout + r2.stdout + r2.stderr)

# --site and the policy DOI (28.11.2026): with Crossmark in the XML, doi.org is asked once (never followed) that the policy DOI
# points at the policy page; a resolver that does not know it fails every Crossmark article
class Resolver(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path.endswith("10.12345/crossmark-policy"):
            self.send_response(302); self.send_header("Location", "https://studiaromologica.pl/polityka-aktualizacji/"); self.end_headers()
        elif self.path.startswith("/p/") or self.path.endswith(".pdf"):
            body = b"%PDF-1.4 x" if self.path.endswith(".pdf") else b'<meta name="citation_doi" content="10.12345/ef5g6h71">'
            self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
        else:
            self.send_response(404); self.end_headers()
rs = http.server.HTTPServer(("127.0.0.1", 0), Resolver); threading.Thread(target=rs.serve_forever, daemon=True).start()
rbase = f"http://127.0.0.1:{rs.server_port}"
dwrite([dict(drows[0], landing_url=rbase + "/p/1/", pdf_url=rbase + "/1.pdf")]); xs = os.path.join(cdd, "dep_pol.xml")
subprocess.run([sys.executable, GEN, dcp, xs], capture_output=True, text=True, env=CMENV)
def polrun(policy):
    return subprocess.run([sys.executable, CD, dcp, xs, "--site"], capture_output=True, text=True,
                          env=dict(os.environ, SROM_PACE="0", SROM_DOI_RESOLVER=rbase + "/", SROM_CROSSMARK_POLICY_DOI=policy))
pg, pb = polrun("10.12345/crossmark-policy"), None
dwrite([dict(drows[0], landing_url=rbase + "/p/1/", pdf_url=rbase + "/1.pdf")])
subprocess.run([sys.executable, GEN, dcp, xs], capture_output=True, text=True, env=dict(CMENV, SROM_CROSSMARK_POLICY_DOI="10.12345/unknown"))
pb = polrun("10.12345/unknown")
rs.shutdown()
t("check_deposit --site: the policy DOI pointing at the policy page passes; an unregistered one fails the Crossmark articles",
  pg.returncode == 0 and pg.stdout.strip().endswith("DEPOSIT CHECK OK 1/1") and pb.returncode == 1
  and "not registered or not pointing at" in pb.stdout and "Crossmark policy DOI not live" in pb.stdout, pg.stdout + pb.stdout + pb.stderr)

dwrite(drows[:2])
r = subprocess.run([sys.executable, CD, dcp, x2, "--only", "2"], capture_output=True, text=True)
t("check_deposit --only 2: checks just the second article, ends DEPOSIT CHECK OK 1/1",
  r.returncode == 0 and " 002 " in r.stdout and " 001 " not in r.stdout and r.stdout.strip().splitlines()[-1] == "DEPOSIT CHECK OK 1/1", r.stdout + r.stderr)

# check_deposit.py and Crossmark (MB 28.11.2026): the XML must match generate_crossref_xml.py's CROSSMARK_POLICY_DOI (all
# articles with <crossmark> and that policy, or none); --ready: each covered PDF links the Crossmark dialog for its DOI and date.
CMENV = dict(os.environ, SROM_CROSSMARK_POLICY_DOI="10.12345/crossmark-policy")
dwrite(drows[:2]); x3 = os.path.join(cdd, "dep_cm.xml")
subprocess.run([sys.executable, GEN, dcp, x3], capture_output=True, text=True, env=CMENV)
r_on = subprocess.run([sys.executable, CD, dcp, x3], capture_output=True, text=True, env=CMENV)
r_stale = subprocess.run([sys.executable, CD, dcp, x2], capture_output=True, text=True, env=CMENV)
r_off = subprocess.run([sys.executable, CD, dcp, x3], capture_output=True, text=True)
t("check_deposit: Crossmark on — an XML with it passes (lines say Crossmark); one made before the switch fails; with it off, a Crossmark XML fails",
  r_on.returncode == 0 and r_on.stdout.count(" · Crossmark · ") == 2 and r_on.stdout.strip().endswith("DEPOSIT CHECK OK 2/2")
  and r_stale.returncode == 1 and "no <crossmark>" in r_stale.stdout
  and r_off.returncode == 1 and "has no Crossmark in generate_crossref_xml.py" in r_off.stdout, r_on.stdout + r_stale.stdout + r_off.stdout)
rdy = os.path.join(cdd, "ready"); os.makedirs(rdy, exist_ok=True)
for row, link in ((drows[0], True), (drows[1], False)):
    pdoc = pymupdf.open(); pg = pdoc.new_page()
    if link:
        pg.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(10, 10, 60, 20),
                        "uri": f"https://crossmark.crossref.org/dialog?doi={row['doi']}&domain=pdf&date_stamp={row['pub_date_online']}"})
    pdoc.save(os.path.join(rdy, row["pdf_file"]), use_objstms=1)
r = subprocess.run([sys.executable, CD, dcp, x3, "--ready", rdy], capture_output=True, text=True, env=CMENV)
r18 = subprocess.run([sys.executable, CD, dcp, x2, "--ready", rdy], capture_output=True, text=True, env=dict(CMENV, SROM_CROSSMARK_EXCLUDE="19"))
t("check_deposit --ready: a volume without Crossmark — an XML without it passes, but a PDF carrying the button fails",
  r18.returncode == 1 and "covered PDF has a Crossmark button, but its deposit has no Crossmark" in r18.stdout
  and re.search(r"^OK 002 ", r18.stdout, re.M), r18.stdout + r18.stderr)
t("check_deposit --ready: a covered PDF without the Crossmark link fails, the one with it passes (no site request)",
  r.returncode == 1 and re.search(r"^OK 001 ", r.stdout, re.M) and re.search(r"^!! 002 ", r.stdout, re.M)
  and "no Crossmark link" in r.stdout and r.stdout.strip().endswith("DEPOSIT CHECK FAILED 1/2"), r.stdout + r.stderr)

# validate_master.py (MB 10.11.2026): a translation's original_title/original_source must match the original's Crossref
# record (pages, volume, issue, year, title). Offline: check_original() is fed the Pahulich record as Crossref gave it.
sys.path.insert(0, os.path.dirname(VM)); import validate_master as _vm
_meta = {"page": "40-61", "volume": "8", "issue": "1", "issued": {"date-parts": [[2025, 12, 11]]},
         "title": ["Racialization of Roma, European Modernity, and the Entanglement of Empires"]}
_good = {"original_title": "Racialization of Roma, European Modernity, and the Entanglement of Empires",
         "original_source": "„Critical Romani Studies”, 2025, t. 8, nr 1, s. 40–61. Tekst opublikowany na licencji CC BY-NC 4.0"}
_bad = dict(_good, original_source=_good["original_source"].replace("40–61", "40–60").replace("nr 1", "nr 2"),
            original_title="Racialisation of Roma")
_bm = _vm.check_original(_bad, _meta)
t("validate_master: original matching its Crossref record → no mismatch; wrong pages, issue and title → three",
  _vm.check_original(_good, _meta) == [] and len(_bm) == 3
  and {m.split(":")[0] for m in _bm} == {"pages", "issue", "title"}, _bm)

n, ok = len(res), sum(res)
print(f"QUANT ALL PASS {n}/{n}" if ok == n else f"QUANT FAILED {n - ok}/{n}")
sys.exit(0 if ok == n else 1)
