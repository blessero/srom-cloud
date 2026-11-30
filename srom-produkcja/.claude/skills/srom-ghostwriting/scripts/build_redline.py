# -*- coding: utf-8 -*-
"""Build a Word file with tracked changes (orig -> new) and comments from a redakcja spec.

usage: python3 build_redline.py <spec.py> <out.docx> [--author "Redakcja SROM"] [--date 2026-11-30T15:38:00Z] [--title "..."]
       python3 build_redline.py <spec.py> --texts <dir>   # writes orig.txt / new.txt (plain) for the self-check
       python3 build_redline.py <spec.py> --stats         # share of the author's words kept; comment count and length
Spec format and the round targets: ../SKILL.md (srom-ghostwriting).
"""
import sys, re, difflib, zipfile, importlib.util, argparse, os
from xml.sax.saxutils import escape

ap = argparse.ArgumentParser()
ap.add_argument("spec"); ap.add_argument("out", nargs="?")
ap.add_argument("--author", default="Redakcja SROM"); ap.add_argument("--initials", default="SROM")
ap.add_argument("--date", default="2026-11-30T15:38:00Z"); ap.add_argument("--texts")
ap.add_argument("--title"); ap.add_argument("--stats", action="store_true")
a = ap.parse_args()
spec_mod = importlib.util.spec_from_file_location("spec", a.spec)
S = importlib.util.module_from_spec(spec_mod); spec_mod.loader.exec_module(S)
AUTH, DATE = escape(a.author, {'"': "&quot;"}), a.date

# ---------------------------------------------------------------- parsing
TOK = re.compile(r"\s+|\w+|[^\w\s]", re.U)

def parse(s):
    """-> list of items: ('t', text, italic) | ('fn', fnid) | ('cs', cid) | ('ce', cid)"""
    out, i, ital, buf = [], 0, False, ""
    def flush():
        nonlocal buf
        if buf: out.append(("t", buf, ital)); buf = ""
    while i < len(s):
        c = s[i]
        if c == "⟦":
            flush(); j = s.index("⟧", i); body = s[i+1:j]
            custom = body.startswith("*:")
            out.append(("fn", new_fn(body[2:] if custom else body, custom))); i = j + 1; continue
        if c == "⟪":
            flush(); j = s.index("⟫", i); tag = s[i+1:j]
            out.append(("ce", int(tag[2:])) if tag.startswith("/") else ("cs", int(tag[1:]))); i = j + 1; continue
        if c == "*":
            flush(); ital = not ital; i += 1; continue
        buf += c; i += 1
    flush(); return out

FOOTNOTES = []  # (id, text, custom)
def new_fn(text, custom):
    fid = len(FOOTNOTES) + 1; FOOTNOTES.append((fid, text, custom)); return fid

def tokens(items):
    """content tokens [(text, italic)] and markers {pos: [item,...]}"""
    toks, marks = [], {}
    for it in items:
        if it[0] == "t":
            for m in TOK.findall(it[1]): toks.append((m, it[2]))
        else:
            marks.setdefault(len(toks), []).append(it)
    return toks, marks

def plain(s):
    if s is None: return None
    return "".join(it[1] for it in parse_plain(s) if it[0] == "t")

def parse_plain(s):
    # parse without registering footnotes (for text export)
    s = re.sub(r"⟦.*?⟧", "", s); s = re.sub(r"⟪/?c\d+⟫", "", s)
    return [("t", s.replace("*", ""), False)]

# ---------------------------------------------------------------- xml helpers
RID = [100]
def rid():
    RID[0] += 1; return RID[0]

def rpr(ital, extra="", old=None):
    inner = (extra or "") + ("<w:i/><w:iCs/>" if ital else "")
    if old is not None:
        oin = "<w:i/><w:iCs/>" if old else ""
        inner += f'<w:rPrChange w:id="{rid()}" w:author="{AUTH}" w:date="{DATE}"><w:rPr>{oin}</w:rPr></w:rPrChange>'
    return f"<w:rPr>{inner}</w:rPr>" if inner else ""

def t_run(text, ital, deleted=False, old=None):
    tag = "w:delText" if deleted else "w:t"
    return f'<w:r>{rpr(ital, old=old)}<{tag} xml:space="preserve">{escape(text)}</{tag}></w:r>'

def ins(x): return f'<w:ins w:id="{rid()}" w:author="{AUTH}" w:date="{DATE}">{x}</w:ins>'
def dele(x): return f'<w:del w:id="{rid()}" w:author="{AUTH}" w:date="{DATE}">{x}</w:del>'

def fn_ref(fid):
    custom = FOOTNOTES[fid-1][2]
    if custom:
        return (f'<w:r><w:rPr><w:rStyle w:val="FootnoteReference"/></w:rPr>'
                f'<w:footnoteReference w:customMarkFollows="1" w:id="{fid}"/><w:t>*</w:t></w:r>')
    return f'<w:r><w:rPr><w:rStyle w:val="FootnoteReference"/></w:rPr><w:footnoteReference w:id="{fid}"/></w:r>'

def marker_xml(m):
    k = m[0]
    if k == "fn": return ins(fn_ref(m[1]))
    if k == "cs": return f'<w:commentRangeStart w:id="{m[1]}"/>'
    if k == "ce": return (f'<w:commentRangeEnd w:id="{m[1]}"/>'
                          f'<w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr><w:commentReference w:id="{m[1]}"/></w:r>')

def group_runs(seq, mode):
    """seq: [(text, ital, old_ital)] -> xml, grouping same formatting; mode: eq|ins|del"""
    out, cur, key = [], "", None
    def flush():
        if not cur: return
        ital, old = key
        if mode == "del": out.append(dele(t_run(cur, ital, deleted=True)))
        elif mode == "ins": out.append(ins(t_run(cur, ital)))
        else: out.append(t_run(cur, ital, old=(old if old != ital else None)))
    for text, ital, old in seq:
        k = (ital, old)
        if k != key: flush(); cur, key = "", k
        cur += text
    flush(); return "".join(out)

def wordish(t): return bool(re.match(r"\w", t))

def word_opcodes(o, n, i0=0, j0=0):
    sm = difflib.SequenceMatcher(None, [t for t, _ in o], [t for t, _ in n], autojunk=False)
    ops = [list(x) for x in sm.get_opcodes()]
    # dissolve short equal islands between changes (keeps the redline readable, like a human edit)
    changed = True
    while changed:
        changed = False
        for k in range(1, len(ops) - 1):
            tag, i1, i2, j1, j2 = ops[k]
            if tag == "equal" and ops[k-1][0] != "equal" and ops[k+1][0] != "equal":
                words = sum(1 for t, _ in o[i1:i2] if wordish(t))
                if words <= 3:
                    p, q = ops[k-1], ops[k+1]
                    ops[k-1:k+2] = [["replace", p[1], q[2], p[3], q[4]]]
                    changed = True; break
    return [[t, i1 + i0, i2 + i0, j1 + j0, j2 + j0] for t, i1, i2, j1, j2 in ops]

def sentences(toks):
    """token ranges of sentences: a sentence ends after . ? ! ; or : followed by whitespace"""
    out, a = [], 0
    for k, (t, _) in enumerate(toks):
        if t in ".?!;:" and (k + 1 == len(toks) or toks[k+1][0].isspace()):
            b = k + 2 if k + 1 < len(toks) else k + 1
            out.append((a, b)); a = b
    if a < len(toks): out.append((a, len(toks)))
    return out

def words_of(toks): return [t for t, _ in toks if wordish(t)]

def ratio(o, n, ra, rb):
    return difflib.SequenceMatcher(None, words_of(o[ra[0]:ra[1]]), words_of(n[rb[0]:rb[1]]), autojunk=False).ratio()

def align_block(o, n, A, B):
    """monotone pairing of rewritten sentences (DP on similarity); paired -> word diff or swap, rest -> del/ins"""
    R = [[ratio(o, n, a, b) for b in B] for a in A]
    m, k = len(A), len(B)
    D = [[0.0] * (k + 1) for _ in range(m + 1)]
    for x in range(m - 1, -1, -1):
        for y in range(k - 1, -1, -1):
            best = max(D[x+1][y], D[x][y+1])
            if R[x][y] >= 0.4: best = max(best, R[x][y] + D[x+1][y+1])
            D[x][y] = best
    ops, x, y = [], 0, 0
    def dl(a): ops.append(["delete", a[0], a[1], (B[y][0] if y < k else (B[-1][1] if B else 0)),
                                     (B[y][0] if y < k else (B[-1][1] if B else 0))])
    while x < m or y < k:
        if x < m and y < k and R[x][y] >= 0.4 and abs(D[x][y] - (R[x][y] + D[x+1][y+1])) < 1e-9:
            a, b = A[x], B[y]
            if R[x][y] >= 0.6: ops += word_opcodes(o[a[0]:a[1]], n[b[0]:b[1]], a[0], b[0])
            else: ops.append(["replace", a[0], a[1], b[0], b[1]])
            x += 1; y += 1
        elif x < m and (y == k or abs(D[x][y] - D[x+1][y]) < 1e-9):
            j = B[y][0] if y < k else (B[-1][1] if B else 0)
            ops.append(["delete", A[x][0], A[x][1], j, j]); x += 1
        else:
            i = A[x][0] if x < m else (A[-1][1] if A else 0)
            ops.append(["insert", i, i, B[y][0], B[y][1]]); y += 1
    return ops

def opcodes(o, n):
    so, sn = sentences(o), sentences(n)
    key = lambda toks, r: " ".join(words_of(toks[r[0]:r[1]]))
    sm = difflib.SequenceMatcher(None, [key(o, r) for r in so], [key(n, r) for r in sn], autojunk=False)
    ops = []
    for tag, a1, a2, b1, b2 in sm.get_opcodes():
        i1 = so[a1][0] if a1 < len(so) else len(o); i2 = so[a2-1][1] if a2 > a1 else i1
        j1 = sn[b1][0] if b1 < len(sn) else len(n); j2 = sn[b2-1][1] if b2 > b1 else j1
        if tag == "equal":
            ops += word_opcodes(o[i1:i2], n[j1:j2], i1, j1)   # same words; may differ in format/punctuation
        elif tag == "replace":
            ops += align_block(o, n, so[a1:a2], sn[b1:b2])
        else:
            ops.append([tag, i1, i2, j1, j2])
    return ops

def para_runs(orig, new):
    """runs xml for one paragraph's content"""
    oi = parse(orig) if orig is not None else []
    ni = parse(new) if new is not None else []
    o, _ = tokens(oi); n, marks = tokens(ni)
    ent = []  # ('r', mode, text, ital, old) | ('m', marker)
    def emit_marks(j):
        for m in marks.get(j, []): ent.append(("m", m))
    if new is None:
        ent += [("r", "del", t, it, it) for t, it in o]
    elif orig is None:
        for j, (t, it) in enumerate(n):
            emit_marks(j); ent.append(("r", "ins", t, it, it))
        emit_marks(len(n))
    else:
        for tag, i1, i2, j1, j2 in opcodes(o, n):
            if tag in ("delete", "replace"):
                ent += [("r", "del", t, it, it) for t, it in o[i1:i2]]
            if tag == "equal":
                for d, j in enumerate(range(j1, j2)):
                    emit_marks(j); ent.append(("r", "eq", n[j][0], n[j][1], o[i1+d][1]))
            if tag in ("insert", "replace"):
                for j in range(j1, j2):
                    emit_marks(j); ent.append(("r", "ins", n[j][0], n[j][1], n[j][1]))
        emit_marks(len(n))
    xml, k = [], 0
    while k < len(ent):
        e = ent[k]
        if e[0] == "m": xml.append(marker_xml(e[1])); k += 1; continue
        mode = e[1]; seq = []
        while k < len(ent) and ent[k][0] == "r" and ent[k][1] == mode:
            seq.append(ent[k][2:]); k += 1
        xml.append(group_runs(seq, mode))
    return "".join(xml)

STYLE = {"title": "Title", "subtitle": "Subtitle", "label": "Heading1", "h1": "Heading1", "h2": "Heading2",
         "h3": "Heading3", "p": "BodyText", "li": "ListDash", "caption": "Caption", "source": "TableSource",
         "bib": "Bibliography"}

def para(style, orig, new, extra_ppr=""):
    st = STYLE.get(style, style)
    mark = ""
    if new is None: mark = f'<w:rPr><w:del w:id="{rid()}" w:author="{AUTH}" w:date="{DATE}"/></w:rPr>'
    elif orig is None: mark = f'<w:rPr><w:ins w:id="{rid()}" w:author="{AUTH}" w:date="{DATE}"/></w:rPr>'
    num = '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>' if st == "ListDash" else ""
    return f'<w:p><w:pPr><w:pStyle w:val="{st}"/>{num}{extra_ppr}{mark}</w:pPr>{para_runs(orig, new)}</w:p>'

def table(rows):
    ncol = len(rows[0]); W = 9000; cw = W // ncol
    grid = "".join(f'<w:gridCol w:w="{cw}"/>' for _ in range(ncol))
    out = [f'<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:w="{W}" w:type="dxa"/>'
           '<w:tblBorders><w:top w:val="single" w:sz="4" w:color="000000"/><w:left w:val="single" w:sz="4" w:color="000000"/>'
           '<w:bottom w:val="single" w:sz="4" w:color="000000"/><w:right w:val="single" w:sz="4" w:color="000000"/>'
           '<w:insideH w:val="single" w:sz="4" w:color="000000"/><w:insideV w:val="single" w:sz="4" w:color="000000"/></w:tblBorders>'
           f'</w:tblPr><w:tblGrid>{grid}</w:tblGrid>']
    for r, row in enumerate(rows):
        out.append("<w:tr>")
        for o, n in row:
            n = o if n is None else n
            st = "TableHead" if r == 0 else "TableCell"
            out.append(f'<w:tc><w:tcPr><w:tcW w:w="{cw}" w:type="dxa"/></w:tcPr>{para(st, o, n)}</w:tc>')
        out.append("</w:tr>")
    out.append("</w:tbl>")
    return "".join(out)

# ---------------------------------------------------------------- plain-text export (self-check)
def plain_text(s):
    if s is None: return None
    s = re.sub(r"⟦.*?⟧", "", s); s = re.sub(r"⟪/?c\d+⟫", "", s); return s.replace("*", "")

def side_lines(side):
    lines = []
    for b in S.BLOCKS:
        if b[0] == "table":
            for row in b[1]:
                for o, n in row:
                    v = o if side == 0 else (o if n is None else n)
                    lines.append(plain_text(v))
        else:
            v = b[1] if side == 0 else b[2]
            if v is not None: lines.append(plain_text(v))
    return lines

if a.stats:
    o = " ".join(side_lines(0)).split(); n = " ".join(side_lines(1)).split()
    kept = sum(m.size for m in difflib.SequenceMatcher(None, o, n, autojunk=False).get_matching_blocks())
    cw = [len(re.sub(r"\s+", " ", t).split()) for t in S.COMMENTS.values()]
    fn = sum(len(re.findall(r"⟦", b[2] or "")) for b in S.BLOCKS if b[0] != "table")
    print(f"kept {100*kept/len(o):.0f}% of the author's words ({kept}/{len(o)}); new text {len(n)} words")
    print(f"comments {len(cw)}, avg {sum(cw)/max(len(cw),1):.0f} words, max {max(cw or [0])}; editor's footnotes {fn}")
    sys.exit(0)

if a.texts:
    os.makedirs(a.texts, exist_ok=True)
    for side in (0, 1):
        lines = side_lines(side)
        open(os.path.join(a.texts, ("orig" if side == 0 else "new") + ".txt"), "w").write("\n".join(lines) + "\n")
    sys.exit(0)

# ---------------------------------------------------------------- document
body = []
for b in S.BLOCKS:
    if b[0] == "table": body.append(table(b[1]))
    else: body.append(para(b[0], b[1], b[2]))
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')
sect = ('<w:sectPr><w:footnotePr><w:numFmt w:val="decimal"/></w:footnotePr><w:pgSz w:w="11906" w:h="16838"/>'
        '<w:pgMar w:top="1418" w:right="1418" w:bottom="1418" w:left="1418" w:header="709" w:footer="709" w:gutter="0"/></w:sectPr>')
document = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {NS}><w:body>{"".join(body)}{sect}</w:body></w:document>'

def fn_xml(fid, text, custom):
    items = parse(text)  # no nested footnotes expected
    runs = "".join(t_run(it[1], it[2]) for it in items if it[0] == "t")
    mark = ('<w:r><w:rPr><w:rStyle w:val="FootnoteReference"/></w:rPr><w:t>*</w:t></w:r>' if custom
            else '<w:r><w:rPr><w:rStyle w:val="FootnoteReference"/></w:rPr><w:footnoteRef/></w:r>')
    pm = f'<w:rPr><w:ins w:id="{rid()}" w:author="{AUTH}" w:date="{DATE}"/></w:rPr>'
    return (f'<w:footnote w:id="{fid}"><w:p><w:pPr><w:pStyle w:val="FootnoteText"/>{pm}</w:pPr>'
            f'{ins(mark + t_run(" ", False) + runs)}</w:p></w:footnote>')

nfn_before = len(FOOTNOTES)
fns = "".join(fn_xml(*f) for f in list(FOOTNOTES))
footnotes = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:footnotes {NS}>'
             '<w:footnote w:type="separator" w:id="-1"><w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:separator/></w:r></w:p></w:footnote>'
             '<w:footnote w:type="continuationSeparator" w:id="0"><w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:continuationSeparator/></w:r></w:p></w:footnote>'
             f'{fns}</w:footnotes>')

def com_xml(cid, text):
    paras = []
    for k, line in enumerate(text.split("\n")):
        ref = '<w:r><w:rPr><w:rStyle w:val="CommentReference"/></w:rPr><w:annotationRef/></w:r>' if k == 0 else ""
        paras.append(f'<w:p><w:pPr><w:pStyle w:val="CommentText"/></w:pPr>{ref}<w:r><w:t xml:space="preserve">{escape(line)}</w:t></w:r></w:p>')
    return f'<w:comment w:id="{cid}" w:author="{AUTH}" w:date="{DATE}" w:initials="{escape(a.initials)}">{"".join(paras)}</w:comment>'

used = sorted({int(x) for x in re.findall(r'w:commentReference w:id="(\d+)"', document)})
missing = sorted(set(S.COMMENTS) - set(used)); unknown = sorted(set(used) - set(S.COMMENTS))
if missing or unknown: sys.exit(f"comment anchors: missing {missing}, unknown {unknown}")
comments = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:comments {NS}>'
            + "".join(com_xml(c, S.COMMENTS[c]) for c in used) + "</w:comments>")

TITLE = a.title or getattr(S, "TITLE", None) or (plain_text(S.BLOCKS[0][2] or S.BLOCKS[0][1]) + " – redakcja")
FONT = "Times New Roman"
def sty(sid, name, ppr="", rpr_="", based="Normal", typ="paragraph"):
    b = f'<w:basedOn w:val="{based}"/>' if based else ""
    return (f'<w:style w:type="{typ}" w:styleId="{sid}"><w:name w:val="{name}"/>{b}<w:qFormat/>'
            f'<w:pPr>{ppr}</w:pPr><w:rPr>{rpr_}</w:rPr></w:style>')
styles = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles {NS}>'
          f'<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:cs="{FONT}" w:eastAsia="{FONT}"/>'
          '<w:sz w:val="24"/><w:szCs w:val="24"/><w:lang w:val="pl-PL"/></w:rPr></w:rPrDefault>'
          '<w:pPrDefault><w:pPr><w:spacing w:after="0" w:line="360" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
          '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
          + sty("Title", "Title", '<w:keepNext/><w:spacing w:after="120"/><w:jc w:val="center"/>', '<w:b/><w:sz w:val="32"/><w:szCs w:val="32"/>')
          + sty("Subtitle", "Subtitle", '<w:spacing w:after="240"/><w:jc w:val="center"/>', "")
          + sty("Heading1", "heading 1", '<w:keepNext/><w:spacing w:before="360" w:after="120"/><w:outlineLvl w:val="0"/>', '<w:b/><w:sz w:val="26"/><w:szCs w:val="26"/>')
          + sty("Heading2", "heading 2", '<w:keepNext/><w:spacing w:before="240" w:after="60"/><w:outlineLvl w:val="1"/>', '<w:b/>')
          + sty("Heading3", "heading 3", '<w:keepNext/><w:spacing w:before="200" w:after="60"/><w:outlineLvl w:val="2"/>', '<w:b/><w:i/>')
          + sty("BodyText", "Body Text", '<w:ind w:firstLine="425"/><w:jc w:val="both"/>', "")
          + sty("ListDash", "List Dash", '<w:ind w:left="709" w:hanging="284"/><w:jc w:val="both"/>', "")
          + sty("Caption", "caption", '<w:keepNext/><w:spacing w:before="240" w:after="60"/>', '<w:b/><w:sz w:val="22"/>')
          + sty("TableSource", "Table Source", '<w:spacing w:before="60" w:after="240"/>', '<w:sz w:val="20"/>')
          + sty("TableHead", "Table Head", '<w:spacing w:line="240" w:lineRule="auto"/>', '<w:b/><w:sz w:val="20"/>')
          + sty("TableCell", "Table Cell", '<w:spacing w:line="240" w:lineRule="auto"/>', '<w:sz w:val="20"/>')
          + sty("Bibliography", "Bibliography", '<w:spacing w:after="60"/><w:ind w:left="425" w:hanging="425"/>', "")
          + sty("FootnoteText", "footnote text", '<w:spacing w:line="240" w:lineRule="auto"/><w:jc w:val="both"/>', '<w:sz w:val="20"/><w:szCs w:val="20"/>')
          + sty("CommentText", "annotation text", '<w:spacing w:line="240" w:lineRule="auto"/>', '<w:sz w:val="20"/>')
          + '<w:style w:type="character" w:styleId="FootnoteReference"><w:name w:val="footnote reference"/><w:rPr><w:vertAlign w:val="superscript"/></w:rPr></w:style>'
          + '<w:style w:type="character" w:styleId="CommentReference"><w:name w:val="annotation reference"/><w:rPr><w:sz w:val="16"/></w:rPr></w:style>'
          + '<w:style w:type="table" w:styleId="TableGrid"><w:name w:val="Table Grid"/><w:tblPr><w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>'
          + '</w:styles>')
numbering = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:numbering {NS}>'
             '<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="singleLevel"/><w:lvl w:ilvl="0"><w:start w:val="1"/>'
             '<w:numFmt w:val="bullet"/><w:lvlText w:val="–"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="709" w:hanging="284"/></w:pPr></w:lvl></w:abstractNum>'
             '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>')
settings = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:settings {NS}><w:trackRevisions/>'
            '<w:defaultTabStop w:val="709"/><w:footnotePr><w:footnote w:id="-1"/><w:footnote w:id="0"/></w:footnotePr>'
            '<w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>')
ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
      '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
      '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
      '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
      '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
      '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
      '<Override PartName="/word/footnotes.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml"/>'
      '<Override PartName="/word/comments.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml"/>'
      '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>')
rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>')
drels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
         '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
         '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>'
         '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>'
         '<Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes" Target="footnotes.xml"/>'
         '<Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments" Target="comments.xml"/></Relationships>')
core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        f'<dc:title>{escape(TITLE)}</dc:title>'
        f'<dc:creator>{AUTH}</dc:creator><cp:lastModifiedBy>{AUTH}</cp:lastModifiedBy>'
        f'<dcterms:created xsi:type="dcterms:W3CDTF">{DATE}</dcterms:created><dcterms:modified xsi:type="dcterms:W3CDTF">{DATE}</dcterms:modified></cp:coreProperties>')

with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
    for name, data in [("[Content_Types].xml", ct), ("_rels/.rels", rels), ("word/_rels/document.xml.rels", drels),
                       ("word/document.xml", document), ("word/styles.xml", styles), ("word/settings.xml", settings),
                       ("word/numbering.xml", numbering), ("word/footnotes.xml", footnotes), ("word/comments.xml", comments),
                       ("docProps/core.xml", core)]:
        z.writestr(name, data)
print(f"wrote {a.out}: {len(S.BLOCKS)} blocks, {len(FOOTNOTES)} footnotes, {len(used)} comments, "
      f"{document.count('<w:ins ')} insertions, {document.count('<w:del ')} deletions, {document.count('<w:rPrChange')} format changes")
