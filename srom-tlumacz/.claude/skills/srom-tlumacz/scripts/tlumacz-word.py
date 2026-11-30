#!/usr/bin/env python3
"""tlumacz-word.py — Word-copy helpers for MB's editing rounds (Ndiaye ¶ 24–49, 30.11.2026; outputs.md § Back, step 6).

  tlumacz-word.py replies <unpacked dir> <replies.json> [--author NAME]   threaded replies to existing comments
  tlumacz-word.py accept  <unpacked dir> --author NAME [--since ISO]      accept that author's tracked changes

replies.json: {"<comment id>": "<reply text>", …}; each reply is a new comment (author "Claude" unless --author, date
now, UTC) linked to its parent in commentsExtended/commentsIds/commentsExtensible, with its own range markers next to
the parent's, as Word writes them. accept: every w:ins of that author (from --since, if given) is unwrapped and every
w:del removed, in document.xml and footnotes.xml; other authors' changes stay. Both edit the folder in place: work on
an unpacked copy, never on MB's master; then pack, run the docx skill's validator and re-import (outputs.md § Back).
"""
import sys,json,random,copy,datetime,argparse
from lxml import etree
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'; W14='http://schemas.microsoft.com/office/word/2010/wordml'
W15='http://schemas.microsoft.com/office/word/2012/wordml'; CID='http://schemas.microsoft.com/office/word/2016/wordml/cid'; CEX='http://schemas.microsoft.com/office/word/2018/wordml/cex'
q=lambda ns,t:'{%s}%s'%(ns,t)

def accept(d, author, since=None):
    n=0
    for part in ('document.xml','footnotes.xml'):
        f=f'{d}/word/{part}'
        try: t=etree.parse(f)
        except OSError: continue
        for e in list(t.iter(q(W,'ins'),q(W,'del'))):
            if e.get(q(W,'author'))!=author or (since and (e.get(q(W,'date')) or '')<since): continue
            par=e.getparent()
            if etree.QName(e).localname=='ins':
                i=par.index(e)
                for ch in list(e): par.insert(i,ch); i+=1
            par.remove(e); n+=1
        t.write(f,xml_declaration=True,encoding='UTF-8',standalone=True)
    return n

def replies(d, rf, author='Claude'):
    P=lambda f:f'{d}/word/{f}'
    doc=etree.parse(P('document.xml')); com=etree.parse(P('comments.xml')); ext=etree.parse(P('commentsExtended.xml'))
    ids=etree.parse(P('commentsIds.xml')); exb=etree.parse(P('commentsExtensible.xml'))
    replies=json.load(open(rf,encoding='utf-8'))
    now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:00Z')
    used=set()
    for t in (com,ext,ids,exb):
        for e in t.iter():
            for k,v in e.attrib.items():
                if k.endswith('}paraId') or k.endswith('}durableId'): used.add(v.upper())
    def hexid():
        while True:
            h='%08X'%random.randint(0x10000000,0x7FFFFFFE)
            if h not in used: used.add(h); return h
    croot=com.getroot()
    nextid=max(int(c.get(q(W,'id'))) for c in croot)+1
    # a model for a comment paragraph
    for pid,text in replies.items():
        parent=croot.find(f"{{{W}}}comment[@{{{W}}}id='{pid}']")
        assert parent is not None,pid
        ppara=parent.findall(q(W,'p'))[-1].get(q(W14,'paraId'))
        nid=str(nextid); nextid+=1; para=hexid(); dur=hexid()
        c=etree.SubElement(croot,q(W,'comment')); c.set(q(W,'id'),nid); c.set(q(W,'author'),author); c.set(q(W,'date'),now); c.set(q(W,'initials'),'C')
        p=etree.SubElement(c,q(W,'p')); p.set(q(W14,'paraId'),para); p.set(q(W14,'textId'),'77777777')
        ppr=etree.SubElement(p,q(W,'pPr')); etree.SubElement(ppr,q(W,'pStyle')).set(q(W,'val'),'CommentText')
        r=etree.SubElement(p,q(W,'r')); rpr=etree.SubElement(r,q(W,'rPr')); etree.SubElement(rpr,q(W,'rStyle')).set(q(W,'val'),'CommentReference'); etree.SubElement(r,q(W,'annotationRef'))
        r=etree.SubElement(p,q(W,'r')); t=etree.SubElement(r,q(W,'t')); t.text=text; t.set('{http://www.w3.org/XML/1998/namespace}space','preserve')
        ce=etree.SubElement(ext.getroot(),q(W15,'commentEx')); ce.set(q(W15,'paraId'),para); ce.set(q(W15,'paraIdParent'),ppara); ce.set(q(W15,'done'),'0')
        ci=etree.SubElement(ids.getroot(),q(CID,'commentId')); ci.set(q(CID,'paraId'),para); ci.set(q(CID,'durableId'),dur)
        cx=etree.SubElement(exb.getroot(),q(CEX,'commentExtensible')); cx.set(q(CEX,'durableId'),dur); cx.set(q(CEX,'dateUtc'),now)
        # document markers
        rs=doc.find(f".//{{{W}}}commentRangeStart[@{{{W}}}id='{pid}']"); re_=doc.find(f".//{{{W}}}commentRangeEnd[@{{{W}}}id='{pid}']")
        ref=doc.find(f".//{{{W}}}commentReference[@{{{W}}}id='{pid}']")
        assert rs is not None and re_ is not None and ref is not None, pid
        n=etree.Element(q(W,'commentRangeStart')); n.set(q(W,'id'),nid); rs.addnext(n)
        refrun=ref.getparent()
        n=etree.Element(q(W,'commentRangeEnd')); n.set(q(W,'id'),nid); refrun.addnext(n)
        rr=copy.deepcopy(refrun); rr.find(q(W,'commentReference')).set(q(W,'id'),nid); n.addnext(rr)
    for t,f in ((doc,'document.xml'),(com,'comments.xml'),(ext,'commentsExtended.xml'),(ids,'commentsIds.xml'),(exb,'commentsExtensible.xml')):
        t.write(P(f),xml_declaration=True,encoding='UTF-8',standalone=True)
    return len(replies)

if __name__=='__main__':
    a=argparse.ArgumentParser(); s=a.add_subparsers(dest='cmd',required=True)
    r=s.add_parser('replies'); r.add_argument('dir'); r.add_argument('json'); r.add_argument('--author',default='Claude')
    c=s.add_parser('accept'); c.add_argument('dir'); c.add_argument('--author',required=True); c.add_argument('--since')
    o=a.parse_args()
    if o.cmd=='replies': print('replies', replies(o.dir,o.json,o.author))
    else: print('accepted', accept(o.dir,o.author,o.since))
