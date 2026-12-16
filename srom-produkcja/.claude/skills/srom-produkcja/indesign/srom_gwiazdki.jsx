// srom_gwiazdki.jsx — seats the asterisk notes (Kanon § 7.1: title note, "– przyp. tłum.", "– przyp. red.").
// Each note becomes the opening paragraph(s) of the first numbered footnote of its marker's page (MB, 16.12.2026, as
// he did it by hand in vol. 18, 07_Sanocka Roma): under the footnote rule, above the numbered notes. The asterisks
// restart on every page; on the first page the title note takes the first one.
// - A page without a numbered footnote has nothing to carry the note: there it gets its own frame at the foot of the
//   text, with the same rule (label SROM_AST_FRAME:<place in the series>).
// - A note that would push its own marker to the next page: paragraph tracking -5/-10/+5/+10 on an untracked paragraph
//   just before the marker (Kanon § 3.6, as srom_final_pass.jsx). If that is not enough, what InDesign does with its
//   own footnotes: a marker in the last lines goes over to the next page with its note and the page stays a line or two
//   short (an empty wrap frame, label SROM_AST_GAP); otherwise the note is split, at least two lines on the marker's
//   page, the rest at the head of the notes of the next text page (it opens with an invisible U+200B). All reported;
//   a later run takes the gap out and joins the note again.
// Works on any SROM layout, for the first time (notes at the end of the text, as imported) and again after a reflow:
// run again, it re-seats them. The session runs it (scripts/gwiazdki.sh, which saves only on RESULT: OK); from the
// Scripts Panel it works on the open document, one undo step. Report: <document>_gwiazdki.txt.
//@target indesign

var AST_CHAR = "Gwiazdka", AST_PARA = "Przypis GWIAZDKOWY", ZW = "\u200B";
var out = [], HAND = 0;

function stars(n) { var s = "", i; for (i = 0; i < n; i++) { s += "*"; } return s; }
function lead(t) { var m = String(t).match(/^\*+/); return m ? m[0].length : 0; }
function cut(t) { return String(t).replace(/[\r\n]/g, " ").substr(0, 60); }

function pageOf(t) {
  try { var f = t.parentTextFrames; return (f && f.length && f[0].parentPage) ? f[0].parentPage : null; }
  catch (e) { return null; }
}
function off(pg) { return pg ? pg.documentOffset : -1; }
function nameOf(pg) { return pg ? pg.name : "overset"; }

function mainStory(doc) {
  var best = null, i;
  for (i = 0; i < doc.stories.length; i++) {
    if (best === null || doc.stories[i].footnotes.length > best.footnotes.length) { best = doc.stories[i]; }
  }
  return best;
}

// the footnotes in text order (story.footnotes is not always in it)
function notesInOrder(story) {
  var a = [], i, f = story.footnotes;
  for (i = 0; i < f.length; i++) { a.push(f[i]); }
  a.sort(function (x, y) { return x.storyOffset.index - y.storyOffset.index; });
  return a;
}
function refPage(story, fn) { return pageOf(story.characters[fn.storyOffset.index]); }

function markersOf(story) {
  var cs = story.parent.characterStyles.itemByName(AST_CHAR), r, a = [], i;
  if (!cs.isValid) { return a; }
  app.findTextPreferences = NothingEnum.NOTHING;
  app.findTextPreferences.appliedCharacterStyle = cs;
  r = story.findText();
  app.findTextPreferences = NothingEnum.NOTHING;
  for (i = 0; i < r.length; i++) {
    if (r[i].parent.constructor.name !== "Footnote" && lead(r[i].contents)) { a.push(r[i]); }
  }
  a.sort(function (x, y) { return x.index - y.index; });
  return a;
}

// runs of asterisk paragraphs: a note opens with "*"; a paragraph without one continues the note above it; one that
// opens with U+200B is the rest of a note split over two pages (cont)
function isCont(t) { return String(t).charAt(0) === ZW; }
function groupsOf(paras, host) {
  var g = [], i, c;
  for (i = 0; i < paras.length; i++) {
    if (paras[i].appliedParagraphStyle.name !== AST_PARA) { if (host) { break; } continue; }
    c = isCont(paras[i].contents);
    if (c || lead(paras[i].contents) || g.length === 0) { g.push({n: 1, cont: c}); } else { g[g.length - 1].n++; }
  }
  return g;
}
function count(a) { var n = 0, i; for (i = 0; i < a.length; i++) { n += a[i].n; } return n; }
function heads(a) { var n = 0, i; for (i = 0; i < a.length; i++) { if (!a[i].cont) { n++; } } return n; }

function frameNotes(doc, cont) {     // [{f: frame, slot: n}] in the order of the series
  var a = [], i, m, re = cont ? /^SROM_AST_FRAME:(\d+)c$/ : /^SROM_AST_FRAME:(\d+)$/;
  for (i = 0; i < doc.textFrames.length; i++) {
    m = String(doc.textFrames[i].label).match(re);
    if (m) { a.push({f: doc.textFrames[i], slot: parseInt(m[1], 10)}); }
  }
  a.sort(function (x, y) { return x.slot - y.slot; });
  return a;
}
// the frames of the main text per page, and the footnotes in text order: both stay the same during a run
var FRAMES = null, FNS = null;
function cacheOf(story) {
  var c = story.textContainers, i, pg;
  FRAMES = {}; FNS = notesInOrder(story);
  for (i = 0; i < c.length; i++) { pg = c[i].parentPage; if (pg) { if (!FRAMES[off(pg)]) { FRAMES[off(pg)] = []; } FRAMES[off(pg)].push(c[i]); } }
}
function hostOn(story, pg) {   // the first numbered footnote of a page (its U+0004 in the text counts them)
  var f = FRAMES[off(pg)] || [], i, n;
  for (i = 0; i < f.length; i++) {
    if (!f[i].characters.length || String(f[i].contents).indexOf("\u0004") < 0) { continue; }
    n = String(story.contents).substr(0, f[i].characters[0].index).split("\u0004").length - 1;
    return FNS[n];
  }
  return null;
}
function mainFrame(story, pg) {
  var f = FRAMES[off(pg)] || [], i;
  for (i = 0; i < f.length; i++) { if (f[i].characters.length) { return f[i]; } }
  return null;
}
function target(story, marks, title, j) {
  if (title && j === 0) { return pageOf(story.characters[0]); }
  return pageOf(marks[j - (title ? 1 : 0)]);
}

function splitSlots(doc) {     // which notes of the series are split (kept in the document's label)
  var s = String(doc.extractLabel("SROM_AST_SPLIT")), a = [], p, i;
  if (s === "") { return a; }
  p = s.split(","); for (i = 0; i < p.length; i++) { a.push(parseInt(p[i], 10)); }
  return a;
}

// where everything is now: one line per note; returns the number of problems
function check(doc, story, title) {
  var fns = notesInOrder(story), marks = markersOf(story), list = [], i, j, g, p, q, per = {}, bad = 0, want, pg, why, fr = (cacheOf(story), frameNotes(doc, false)), conts = frameNotes(doc, true).length, sp = splitSlots(doc);
  for (i = 0; i < fns.length; i++) {
    p = 0; g = groupsOf(fns[i].paragraphs, fns[i]);
    pg = g.length ? refPage(story, fns[i]) : null;
    for (j = 0; j < g.length; j++) {
      q = fns[i].paragraphs[p];
      if (g[j].cont) { out.push("   p. " + nameOf(pageOf(q.characters[0])) + "     in footnote " + (i + 1) + "  (the rest of a note split over two pages)  " + cut(q.contents)); conts++; p += g[j].n; continue; }
      list.push({pg: pageOf(q.characters[0]), k: lead(q.contents), t: cut(q.contents), where: "in footnote " + (i + 1)});
      p += g[j].n;
    }
    if (g.length && i > 0) {
      if (off(refPage(story, fns[i - 1])) === off(pg)) { bad++; out.push("!! p. " + nameOf(pg) + ": footnote " + (i + 1) + " carries an asterisk note but is not the first of its page"); }
      else if (off(pageOf(fns[i - 1].characters[-1])) === off(pg)) { out.push("   p. " + nameOf(pg) + ": the end of footnote " + i + " (from the page before) stands above the asterisk note"); }
    }
  }
  for (i = 0; i < fr.length; i++) {
    pg = fr[i].f.parentPage;
    list.splice(Math.min(fr[i].slot, list.length), 0, {pg: pg, k: lead(fr[i].f.contents), t: cut(fr[i].f.contents), where: "in its own frame (no numbered footnote on the page)"});
    if (fr[i].f.overflows) { bad++; out.push("!! p. " + nameOf(pg) + ": the asterisk note's frame is too small"); }
    if (hostOn(story, pg)) { bad++; out.push("!! p. " + nameOf(pg) + ": a separate frame, but the page has a numbered footnote"); }
  }
  if (list.length !== marks.length + (title ? 1 : 0)) { bad++; out.push("!! notes in place " + list.length + ", markers " + marks.length + (title ? " + title" : "")); return bad; }
  fr = frameNotes(doc, false).concat(frameNotes(doc, true));
  for (i = 0; i < fr.length; i++) {
    why = covered(fr[i].f);
    if (why) { HAND++; out.push(">> BY HAND p. " + nameOf(fr[i].f.parentPage) + ": no room, an image or caption covers about " + Math.ceil(why / 3.8) + " line(s) of the asterisk note; shorten the note, or move or crop the image: " + cut(fr[i].f.contents)); }
  }
  if (conts !== sp.length) { bad++; out.push("!! split notes " + sp.length + ", their second parts " + conts); }
  for (i = 0; i < list.length; i++) {
    want = target(story, marks, title, i);
    per[off(list[i].pg)] = (per[off(list[i].pg)] || 0) + 1;
    why = "";
    if (off(want) !== off(list[i].pg)) { why = " NOTE ON P. " + nameOf(list[i].pg); }
    else if (list[i].k !== per[off(list[i].pg)]) { why = " WRONG NUMBER OF ASTERISKS"; }
    else if (!(title && i === 0) && lead(marks[i - (title ? 1 : 0)].contents) !== list[i].k) { why = " MARKER DIFFERS"; }
    if (why) { bad++; }
    out.push((why ? "!! " : "   ") + "p. " + nameOf(want) + "  " + stars(list[i].k) + "  " + list[i].where + why + "  " + list[i].t);
  }
  if (story.overflows) { bad++; out.push("!! OVERSET: the text no longer fits the frames"); }
  return bad;
}

// the note in its own frame at the foot of the text, with a rule like the footnotes' (document's Footnote Options)
function ownFrame(doc, story, pg, src, label) {
  var mf = mainFrame(story, pg), gb = mf.geometricBounds, fo = doc.footnoteOptions, f, ls, h, bottom, p, last, i;
  last = story.characters[-1];
  bottom = gb[2];
  if (off(pageOf(last)) !== off(pg)) { bottom = Math.min(gb[2], mf.lines[-1].baseline + 1.3); }
  f = pg.textFrames.add(mf.itemLayer, undefined, undefined, {geometricBounds: [gb[0], gb[1], gb[2], gb[3]], label: "SROM_AST_FRAME:" + label});
  f.textFramePreferences.autoSizingType = AutoSizingTypeEnum.OFF;
  f.textFramePreferences.ignoreWrap = true;
  f.textFramePreferences.insetSpacing = 0;
  f.textWrapPreferences.textWrapMode = TextWrapModes.NONE;
  src.duplicate(LocationOptions.AT_BEGINNING, f.parentStory);
  while (f.parentStory.characters.length > 1 && f.parentStory.characters[-1].contents === "\r") { f.parentStory.characters[-1].remove(); }
  f.parentStory.recompose();
  ls = f.parentStory.lines;
  h = ls[-1].baseline + 1.3 - f.geometricBounds[0];
  f.geometricBounds = [bottom - h, gb[1], bottom, gb[3]];
  p = f.parentStory.paragraphs[0];
  p.ruleAbove = true; p.ruleAboveLineWeight = fo.ruleLineWeight; p.ruleAboveWidth = RuleWidth.COLUMN_WIDTH;
  p.ruleAboveLeftIndent = 0; p.ruleAboveRightIndent = (gb[3] - gb[1]) - fo.ruleWidth;
  p.ruleAboveOffset = ls[0].ascent + 0.9;
  f.textWrapPreferences.textWrapMode = TextWrapModes.JUMP_OBJECT_TEXT_WRAP;
  f.textWrapPreferences.textWrapOffset = [4, 0, 0, 0];
  for (i = 0; i < 5; i++) {        // the text moved: body lines below the frame → the frame goes down under them
    story.recompose(); ls = mf.lines;
    if (!mf.characters.length || ls[-1].baseline < f.geometricBounds[2]) { break; }
    bottom = ls[-1].baseline + 1.3; f.geometricBounds = [bottom - h, gb[1], bottom, gb[3]];
  }
  return f;
}

// by how many mm an image or a caption of the spread reaches into an asterisk note's own frame (0 = free)
function covered(f) {
  var b = f.geometricBounds, it = f.parentPage.parent.pageItems, i, g, d = 0;
  for (i = 0; i < it.length; i++) {
    if (it[i].id === f.id || String(it[i].label).indexOf("SROM_AST") === 0) { continue; }
    g = it[i].geometricBounds;
    if (g[0] <= b[0] && g[2] >= b[2]) { continue; }                  // the text frame itself, a full-page background
    if (g[1] < b[3] - 0.5 && g[3] > b[1] + 0.5 && g[0] < b[2] && g[2] > b[0] + 0.5) { d = Math.max(d, g[2] - b[0]); }
  }
  return d;
}

// returns 1 (title note) / 0, or -1 with the reason in the report and nothing changed, or -2 changed but not finished
function seat(doc, story) {
  var ps = story.paragraphs, flow = groupsOf(ps, null), fns = notesInOrder(story), marks = markersOf(story);
  cacheOf(story);
  var fr = frameNotes(doc, false), frc = frameNotes(doc, true), sp = splitSlots(doc);
  var inFn = [], seated = 0, total, title, i, j, g, r, hp, hold, groups, at, a, b, seq = [], conts = [], done = [], rest, split = [];
  for (i = 0; i < fns.length; i++) {
    g = groupsOf(fns[i].paragraphs, fns[i]);
    if (g.length) { inFn.push({fn: fns[i], n: count(g), g: g}); seated += heads(g); }
  }
  total = seated + fr.length + flow.length;
  if (total === 0) { return marks.length ? (out.push("!! " + marks.length + " marker(s) in the text, no asterisk notes. NOTHING CHANGED."), -1) : -3; }
  title = total === marks.length + 1;
  if (!title && total !== marks.length) { out.push("!! asterisk notes " + total + ", markers in the text " + marks.length + " (expected as many notes, or one more with a title note). NOTHING CHANGED."); return -1; }
  if (flow.length && (seated + fr.length) && !(title && seated === 1 && !fr.length && inFn[0].fn.id === fns[0].id)) {
    out.push("!! some notes are in footnotes, some still at the end of the text: their order is not certain. NOTHING CHANGED."); return -1;
  }
  for (i = 0; i < marks.length; i++) { if (!pageOf(marks[i])) { out.push("!! marker " + (i + 1) + " is in overset text. NOTHING CHANGED."); return -1; } }

  // 1. all notes to a holding frame on the pasteboard, in the order of the series, split ones joined
  for (i = 0; i < inFn.length; i++) {
    at = 0;
    for (j = 0; j < inFn[i].g.length; j++) {
      r = inFn[i].fn.paragraphs.itemByRange(at, at + inFn[i].g[j].n - 1); at += inFn[i].g[j].n;
      if (inFn[i].g[j].cont) { conts.push(r); } else { seq.push([r]); }
    }
  }
  for (i = 0; i < fr.length; i++) { seq.splice(Math.min(fr[i].slot, seq.length), 0, [fr[i].f.parentStory.paragraphs.itemByRange(0, -1)]); }
  if (conts.length + frc.length !== sp.length || (sp.length && sp[sp.length - 1] >= seq.length)) { out.push("!! split notes " + sp.length + ", their second parts " + (conts.length + frc.length) + ". NOTHING CHANGED."); return -1; }
  for (i = 0; i < sp.length; i++) {
    r = null;
    for (j = 0; j < frc.length; j++) { if (frc[j].slot === sp[i]) { r = frc[j].f.parentStory.paragraphs.itemByRange(0, -1); } }
    if (!r) { r = conts.shift(); }
    seq[sp[i]].push(r);
  }
  hold = doc.pages[0].textFrames.add({geometricBounds: [0, -60, 30, -20], label: "SROM_AST_HOLD"});
  hold.textWrapPreferences.textWrapMode = TextWrapModes.NONE;
  function park(range) {
    range.duplicate(LocationOptions.AT_END, hold.parentStory);
    if (hold.parentStory.characters[-1].contents !== "\r") { hold.parentStory.insertionPoints[-1].contents = "\r"; }
  }
  for (i = 0; i < seq.length; i++) { for (j = 0; j < seq[i].length; j++) { park(seq[i][j]); } }
  for (i = 0; i < ps.length; i++) { if (ps[i].appliedParagraphStyle.name === AST_PARA) { park(ps[i]); } }
  joinAll(hold.parentStory);
  hp = hold.parentStory.paragraphs; groups = [];
  for (i = 0; i < hp.length; i++) {
    if (String(hp[i].contents).replace(/\r/g, "") === "") { continue; }
    if (hp[i].ruleAbove) { hp[i].ruleAbove = false; }
    if (lead(hp[i].contents) > 1) { hp[i].characters.itemByRange(1, lead(hp[i].contents) - 1).remove(); }
    if (lead(hp[i].contents) || groups.length === 0) { groups.push([i, i]); } else { groups[groups.length - 1][1] = i; }
  }
  if (groups.length !== total) { hold.remove(); out.push("!! holding frame: " + groups.length + " notes, expected " + total + ". NOTHING CHANGED."); return -1; }

  // 2. out of the footnotes, the frames and the text
  for (i = 0; i < inFn.length; i++) { inFn[i].fn.characters.itemByRange(0, inFn[i].fn.paragraphs[inFn[i].n - 1].characters[-1].index).remove(); }
  for (i = fr.length - 1; i >= 0; i--) { fr[i].f.remove(); }
  for (i = frc.length - 1; i >= 0; i--) { frc[i].f.remove(); }
  doc.insertLabel("SROM_AST_SPLIT", "");
  for (i = doc.textFrames.length - 1; i >= 0; i--) { if (doc.textFrames[i].label === "SROM_AST_GAP") { doc.textFrames[i].remove(); } }
  ps = story.paragraphs;
  for (i = ps.length - 1; i >= 0; i--) {
    if (ps[i].appliedParagraphStyle.name !== AST_PARA) { continue; }
    a = ps[i].characters[0].index; b = ps[i].characters[-1].index;
    if (b === story.characters.length - 1 && a > 0) { a--; if (story.characters[b].contents === "\r") { b--; } }   // the last paragraph goes with the return before it
    story.characters.itemByRange(a, b).remove();
  }
  for (i = 0; i < marks.length; i++) { if (lead(marks[i].contents) > 1) { marks[i].contents = "*"; } }

  // 3. one by one, in text order: each goes in after the earlier ones have moved the text
  marks = markersOf(story);
  function pageNow(n) { return target(story, marks, title, n); }
  function place(range, pg, k, label) {     // into the page's first footnote, after the asterisk notes already there, or a frame
    var h = hostOn(story, pg), pos, before, len, f, gg;
    if (!h) {
      f = ownFrame(doc, story, pg, range, label);
      if (k > 1) { f.parentStory.characters[0].contents = stars(k); }
      story.recompose();
      return {ok: function () { return !hostOn(story, pg); }, undo: function () { f.remove(); story.recompose(); }};
    }
    gg = groupsOf(h.paragraphs, h); pos = gg.length ? h.paragraphs[count(gg) - 1].characters[-1].index + 1 : 0;
    before = h.characters.length;
    range.duplicate(LocationOptions.BEFORE, h.insertionPoints[pos]);
    if (k > 1) { h.characters[pos].contents = stars(k); }
    len = h.characters.length - before;
    story.recompose();
    return {ok: function () { return off(refPage(story, h)) === off(pg) && off(pageOf(h.characters[pos])) === off(pg); },
            undo: function () { h.characters.itemByRange(pos, pos + len - 1).remove(); story.recompose(); }};
  }
  function holds(n, pg) {      // marker n on pg, the earlier ones where they were
    var q;
    if (off(pageNow(n)) !== off(pg)) { return false; }
    for (q = Math.max(0, done.length - 5); q < done.length; q++) { if (off(pageNow(q)) !== off(done[q].pg)) { return false; } }
    return true;
  }
  function series(pg) { var k = 1, q; for (q = 0; q < done.length; q++) { if (off(done[q].pg) === off(pg)) { k++; } } return k; }
  function finish(n, pg, k) { if (k > 1) { marks[n - (title ? 1 : 0)].contents = stars(k); marks = markersOf(story); } return {pg: pg}; }
  function put(n) {            // the whole note; null = it does not stay on its marker's page, taken out again
    var pg, p, k;
    pg = pageNow(n); if (!pg) { return null; }
    k = series(pg);
    p = place(hp.itemByRange(groups[n][0], groups[n][1]), pg, k, String(n));
    if (p.ok() && holds(n, pg)) { return finish(n, pg, k); }
    over = overshoot(n, pg); p.undo(); return null;
  }
  // by how many lines the note pushes its marker over the page end (99 = further than the next text page)
  var over = 0;
  function overshoot(n, pg) {
    var q = pageNow(n), f, i2, x, m = (title && n === 0) ? story.characters[0] : marks[n - (title ? 1 : 0)];
    if (!q || off(q) <= off(pg)) { return 1; }
    for (i2 = off(pg) + 1; i2 < off(q); i2++) { if (mainFrame(story, doc.pages[i2])) { return 99; } }
    f = mainFrame(story, q); x = m.index;
    for (i2 = 0; i2 < f.lines.length && i2 < 40; i2++) { if (f.lines[i2].characters[-1].index >= x) { return i2 + 1; } }
    return 99;
  }
  function putSplit(n) {       // as much of the note as the page takes, the rest on the next text page
    var pg, pg2 = null, k, m, mf, ms, gb, ls, i2, c, cuts = [], p1, p2, np, res = null;
    pg = pageNow(n); if (!pg) { return null; }
    for (i2 = off(pg) + 1; i2 < doc.pages.length && !pg2; i2++) { if (mainFrame(story, doc.pages[i2])) { pg2 = doc.pages[i2]; } }
    if (!pg2) { return null; }
    k = series(pg); gb = mainFrame(story, pg).geometricBounds;
    mf = doc.pages[0].textFrames.add({geometricBounds: [0, -10 - (gb[3] - gb[1]), 200, -10], label: "SROM_AST_HOLD"});
    mf.textWrapPreferences.textWrapMode = TextWrapModes.NONE; ms = mf.parentStory;
    hp.itemByRange(groups[n][0], groups[n][1]).duplicate(LocationOptions.AT_BEGINNING, ms);
    while (ms.paragraphs.length > 1 && ms.paragraphs[-1].contents === "") { ms.characters[-1].remove(); }
    ms.recompose(); ls = ms.lines;
    // cut after line i2 (two lines at least on each side), from about what fits: a body line takes 1.23 note lines
    for (i2 = Math.min(ls.length - 2, ls.length - Math.floor((over - 1) * 1.23)); i2 >= 2; i2--) {
      c = ls[i2 - 1].characters[-1];
      if (c.contents === " " || c.contents === "\r") { cuts.push(c.index); }
    }
    for (i2 = 0; i2 < cuts.length && !res; i2++) {
      np = cutAt(ms, cuts[i2]);
      p1 = place(ms.paragraphs.itemByRange(0, np - 1), pg, k, String(n));
      if (p1.ok() && holds(n, pg)) {
        p2 = place(ms.paragraphs.itemByRange(np, -1), pg2, 1, n + "c");
        if (p2.ok() && p1.ok() && holds(n, pg)) { res = finish(n, pg, k); split.push(n); out.push("   p. " + nameOf(pg) + "–" + nameOf(pg2) + ": the note is split over two pages (like a long footnote): " + cut(hp[groups[n][0]].contents)); }
        else { p2.undo(); }
      }
      if (!res) { p1.undo(); joinAll(ms); }
    }
    mf.remove();
    return res;
  }
  function putShort(n, max) {  // the marker is in the last lines (max): it goes over, the page stays short
    var pg, mf, ls, bl, i2, top = null, g2, res, bot;
    if (title && n === 0) { return null; }
    pg = pageNow(n); if (!pg) { return null; }
    mf = mainFrame(story, pg); ls = mf.lines; bl = marks[n - (title ? 1 : 0)].lines[0].baseline;
    for (i2 = ls.length - 1; i2 >= 0 && i2 >= ls.length - max; i2--) {
      if (Math.abs(ls[i2].baseline - bl) < 0.2) { top = ls[i2].baseline - ls[i2].ascent + 0.2; bot = ls[-1].baseline; }
    }
    if (top === null) { return null; }
    g2 = pg.textFrames.add(mf.itemLayer, undefined, undefined, {geometricBounds: [top, mf.geometricBounds[1], bot, mf.geometricBounds[3]], label: "SROM_AST_GAP"});
    g2.textWrapPreferences.textWrapMode = TextWrapModes.JUMP_OBJECT_TEXT_WRAP;
    story.recompose();
    if (off(pageNow(n)) !== off(pg)) { res = put(n); }
    if (res) { out.push("   p. " + nameOf(pg) + ": the page stays short, the marker goes over to p. " + nameOf(res.pg) + " with its note (as InDesign does with its own footnotes): " + cut(hp[groups[n][0]].contents)); return res; }
    g2.remove(); story.recompose();
    return null;
  }
  function candidates(n) {     // untracked body paragraphs: the marker's and up to 5 before it, on its page or the one before
    var m = (title && n === 0) ? story.characters[0] : marks[n - (title ? 1 : 0)], pg0 = off(pageOf(m)), p = m.paragraphs[0], c = [], z, x, t;
    for (z = 0; z < 6; z++) {
      if (!pageOf(p.characters[-1]) || off(pageOf(p.characters[-1])) < pg0 - 1) { break; }
      t = null; try { t = p.tracking; } catch (e) {}
      if (t === 0 && p.lines.length > 2 && /^(Tekst|Cytat)/.test(p.appliedParagraphStyle.name)) { c.push(p); }
      x = p.characters[0].index - 1; if (x < 0) { break; }
      p = story.characters[x].paragraphs[0];
    }
    return c;
  }
  var TR = [-5, -10, 5, 10], cs, c, t, res;
  for (j = 0; j < groups.length; j++) {
    res = put(j);
    cs = [];
    if (!res && over <= 3) {
      cs = candidates(j);
      for (t = 0; t < TR.length && !res && over <= 1; t++) {
        for (c = 0; c < cs.length && !res; c++) {
          cs[c].tracking = TR[t]; res = put(j);
          if (res) { out.push("   p. " + nameOf(res.pg) + ": tracking " + TR[t] + " on „" + cut(cs[c].contents) + "…” keeps the marker and its note on one page"); }
          else { cs[c].tracking = 0; }
        }
      }
    }
    if (!res && cs.length > 1) {                       // together: all of them, tighter only
      for (t = 0; t < 2 && !res; t++) {
        for (c = 0; c < cs.length; c++) { cs[c].tracking = TR[t]; }
        res = put(j);
        if (res) { out.push("   p. " + nameOf(res.pg) + ": tracking " + TR[t] + " on " + cs.length + " paragraphs up to „" + cut(cs[0].contents) + "…” keeps the marker and its note on one page"); }
        else { for (c = 0; c < cs.length; c++) { cs[c].tracking = 0; } }
      }
    }
    if (!res) { res = putShort(j, 2); }
    if (!res) { res = putSplit(j); }
    if (!res) { res = putShort(j, 4); }
    if (!res) { out.push("!! p. " + nameOf(pageNow(j)) + ": the note pushes its own marker off the page; neither tracking, a short page nor a split helps: „" + cut(hp[groups[j][0]].contents) + "”"); hold.remove(); return -2; }
    done.push(res);
  }
  doc.insertLabel("SROM_AST_SPLIT", split.join(","));
  hold.remove();
  story.recompose();
  return title ? 1 : 0;
}

// cuts a note after character c (a space or a return) and marks the rest; returns the number of paragraphs before the cut
function cutAt(st, c) {
  var ch = st.characters[c], n;
  if (ch.contents === "\r") { st.insertionPoints[c + 1].contents = ZW + ZW; return st.characters[c].paragraphs[0].isValid ? paraNo(st, c) + 1 : 1; }
  ch.contents = "\r" + ZW;
  n = paraNo(st, c);
  st.paragraphs[n].justification = Justification.FULLY_JUSTIFIED;
  return n + 1;
}
function paraNo(st, c) { var i; for (i = 0; i < st.paragraphs.length; i++) { if (st.paragraphs[i].characters[-1].index >= c) { return i; } } return 0; }
// joins split notes again: "\r" + one U+200B was a space inside a paragraph, two stood between paragraphs
function joinAll(st) {
  var i, t, a;
  for (i = st.paragraphs.length - 1; i > 0; i--) {
    t = String(st.paragraphs[i].contents);
    if (t.charAt(0) !== ZW) { continue; }
    a = st.paragraphs[i].characters[0].index;
    if (t.charAt(1) === ZW) { st.characters.itemByRange(a, a + 1).remove(); continue; }
    st.paragraphs[i - 1].clearOverrides(OverrideType.PARAGRAPH_ONLY);
    st.characters[a].remove();
    st.characters[a - 1].contents = " ";
  }
}

function report(doc) {
  var f;
  try { f = new File(doc.filePath + "/" + doc.name.replace(/\.indd$/i, "") + "_gwiazdki.txt"); }
  catch (e) { f = new File(Folder.desktop + "/srom_gwiazdki.txt"); }
  f.encoding = "UTF-8"; f.lineFeed = "Unix";
  if (f.open("w")) { f.write(out.join("\n") + "\n"); f.close(); }
}

// returns true when every note is in place
function run(doc) {
  var story = mainStory(doc), t = -1, bad = 1, ok, last, mu = app.scriptPreferences.measurementUnit;
  app.scriptPreferences.measurementUnit = MeasurementUnits.MILLIMETERS;
  out.push("SROM asterisk notes (Kanon § 7.1) — " + doc.name);
  try {
    app.doScript(function () { try { t = seat(doc, story); } catch (e1) { t = -2; out.push("!! " + e1 + " (line " + e1.line + ")"); } }, ScriptLanguage.JAVASCRIPT, undefined, UndoModes.ENTIRE_SCRIPT, "SROM asterisk notes");
    if (t >= 0) { bad = check(doc, story, t === 1); }
  } catch (e) { out.push("!! " + e + " (line " + e.line + ")"); t = -2; }
  app.scriptPreferences.measurementUnit = mu;
  if (t === -3) { out.push("RESULT: OK — no asterisk notes in this document, nothing to do"); return true; }
  ok = bad === 0;
  if (t >= 0) {
    last = story.textContainers[story.textContainers.length - 1];
    if (last.characters.length === 0) { out.push("   the last text page is empty now (p. " + nameOf(last.parentPage) + ")"); }
  }
  out.push(!ok ? "RESULT: NOT DONE — see the lines marked !!" : "RESULT: OK — every asterisk note on its marker's page, above the numbered notes" + (HAND ? "; " + HAND + " place(s) to settle by hand (>>)" : ""));
  return ok;
}

if (typeof SROM_GWIAZDKI_LIB === "undefined") {
  if (app.documents.length === 0) { alert("SROM asterisk notes: no document open."); }
  else {
    var D0 = app.activeDocument, OK0 = run(D0);
    if (!OK0) { out.push("Edit > Undo takes back what the script changed."); }
    report(D0); alert(out.join("\r").substr(0, 1800));
  }
}
