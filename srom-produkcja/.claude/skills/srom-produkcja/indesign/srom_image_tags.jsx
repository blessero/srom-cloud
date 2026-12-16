// srom_image_tags.jsx — lay out one article from the clean template and tag where its images go (no images placed).
// Driven by scripts/image_tags.py (references/image-tagging.md). args: config.jsx, out.indd, report.txt, mode
// ("import" = stop before the tags, for the post-import check; "full"), out.idml, check.pdf
// Opens the template hidden (never saved over) and touches no other open document.
#target indesign
var A = arguments, LOG = [], doc = null, SQ = "■";
function log(s) { LOG.push(s); }
function readCfg(p) { var f = new File(p); f.encoding = "UTF-8"; f.open("r"); var s = f.read(); f.close(); return eval("(" + s + ")"); }
function named(a, name, what) { var i; for (i = 0; i < a.length; i++) { if (a[i].name === name) { return a[i]; } } throw new Error(what + " " + name); }
function cstyle(name) { return named(doc.allCharacterStyles, name, "character style"); }
function pstyle(name) { return named(doc.allParagraphStyles, name, "paragraph style"); }
function mainStory() { var b = null, i, s; for (i = 0; i < doc.stories.length; i++) { s = doc.stories[i]; if (!b || s.footnotes.length > b.footnotes.length || (s.footnotes.length === b.footnotes.length && s.textContainers.length > b.textContainers.length)) { b = s; } } return b; }
function colBounds(pg) {   // [top, left, bottom, right] of the text area of a page, mm
  var b = pg.bounds, m = pg.marginPreferences, l, r;
  l = pg.side === PageSideOptions.LEFT_HAND ? m.right : m.left; r = pg.side === PageSideOptions.LEFT_HAND ? m.left : m.right;
  return [b[0] + m.top, b[1] + l, b[2] - m.bottom, b[3] - r];
}
function autoflow(story) {
  var fr = story.textContainers[story.textContainers.length - 1], n = 0, pg, nf, i, last, p;
  story.recompose();
  while (story.overflows && n < 150) {
    pg = doc.pages.add(LocationOptions.AT_END);
    nf = pg.textFrames.add({geometricBounds: colBounds(pg)});
    fr.nextTextFrame = nf; fr = nf; n++; story.recompose();
  }
  for (i = 0; i < 60; i++) {   // drop empty pages at the end
    last = story.textContainers[story.textContainers.length - 1];
    if (story.textContainers.length < 2 || last.characters.length > 0) { break; }
    p = last.parentPage; last.remove(); if (p && p.pageItems.length === 0) { p.remove(); }
    story.recompose();
  }
}
function rgb(name, hex) {
  var c = doc.colors.itemByName(name);
  if (!c.isValid) { c = doc.colors.add({name: name, model: ColorModel.PROCESS, space: ColorSpace.RGB, colorValue: [parseInt(hex.substr(1, 2), 16), parseInt(hex.substr(3, 2), 16), parseInt(hex.substr(5, 2), 16)]}); }
  return c;
}
function anchorParagraph(story, anchor) {
  app.findTextPreferences = NothingEnum.NOTHING;
  app.findChangeTextOptions.caseSensitive = true; app.findChangeTextOptions.includeFootnotes = false;
  app.findTextPreferences.findWhat = anchor;
  var r = story.findText(); app.findTextPreferences = NothingEnum.NOTHING;
  if (r.length !== 1) { throw new Error("anchor found " + r.length + "x: " + anchor); }
  return {at: r[0].insertionPoints[0].index, p: r[0].paragraphs[0]};
}
// {S1-a} ■ A  — bold, the square (Zapf Dingbats) in the colour of the pick, then the tier letter in the tier's colour;
// all tags of one anchor in ONE line (a space between, no empty lines, 09.12.2026), in one paragraph style (find and delete in one go)
function placeTags(story, C) {
  var base = pstyle("Tekst BEZ WCIĘCIA"), ps = doc.paragraphStyles.add({name: "ZNACZNIK ilustracji"});
  ps.basedOn = base; ps.justification = Justification.LEFT_ALIGN; ps.hyphenation = false; ps.nextStyle = ps;
  var bold = doc.characterStyles.add({name: "Znacznik", appliedFont: base.appliedFont, fontStyle: "Bold"}), cls = {}, sq = {}, k;
  for (k in C.colors) { cls[k] = doc.characterStyles.add({name: "Znacznik " + k, basedOn: bold, fillColor: rgb("Znacznik " + k, C.colors[k])}); }
  var names = {"1": "główne", "2": "dodatkowe"};
  for (k in names) { sq[k] = doc.characterStyles.add({name: "Kwadrat " + names[k], appliedFont: "Zapf Dingbats", fontStyle: "Regular", fillColor: rgb("Kwadrat " + names[k], C.squares[k])}); }
  var i, j, n, m, a, list = [];
  for (i = 0; i < C.markers.length; i++) { m = C.markers[i]; a = anchorParagraph(story, m.after); list.push({m: m, at: a.at, p: a.p}); }
  list.sort(function (x, y) { return y.at - x.at; });   // from the end, so earlier positions stay put
  for (i = 0; i < list.length; i++) {
    m = list[i].m;
    var flat = [], parts = [];   // the spec's line groups no longer matter: every tag of the marker goes into one line
    for (j = 0; j < m.lines.length; j++) {
      for (n = 0; n < m.lines[j].length; n++) { parts.push("{" + m.lines[j][n][1] + "} " + SQ + " " + m.lines[j][n][0]); flat.push(m.lines[j][n]); }
    }
    var tagline = parts.join(" ");
    var p = list[i].p, last = p.characters[-1], end = last.index + (last.contents === "\r" ? 1 : 0);
    var text = tagline + "\r", start = end;
    if (last.contents !== "\r") { text = "\r" + tagline; start = end + 1; }
    story.insertionPoints[end].contents = text;
    var r = story.characters.itemByRange(start, start + tagline.length);
    r.appliedParagraphStyle = ps; r.clearOverrides(OverrideType.ALL); r.appliedCharacterStyle = doc.characterStyles[0];
    var re = /\{([^}]+)\} ■ ([A-F])/g, h, c = 0;
    while ((h = re.exec(tagline)) !== null) {
      var i0 = start + h.index, i1 = i0 + h[0].length - 1;   // i1 = the tier letter, i1 - 2 = the square
      story.characters.itemByRange(i0, i1 - 2).appliedCharacterStyle = bold;
      story.characters[i1 - 2].appliedCharacterStyle = sq[flat[c][2]];
      story.characters[i1].appliedCharacterStyle = cls[h[2]];
      c++;
    }
    log("after „" + m.after + "…”: " + tagline);
  }
  story.recompose();
}
var PREF = {};
function savePrefs() {
  var p = app.wordRTFImportPreferences, k, keys = ["importFootnotes", "importEndnotes", "importTOC", "importIndex", "useTypographersQuotes", "preserveGraphics", "importUnusedStyles", "preserveTrackChanges", "removeFormatting", "convertPageBreaks", "resolveParagraphStyleClash", "resolveCharacterStyleClash"];
  PREF.rtf = {}; for (k = 0; k < keys.length; k++) { PREF.rtf[keys[k]] = p[keys[k]]; }
  PREF.fn = app.findChangeTextOptions.includeFootnotes; PREF.cs = app.findChangeTextOptions.caseSensitive;
  PREF.mu = app.scriptPreferences.measurementUnit; PREF.ui = app.scriptPreferences.userInteractionLevel;
}
function restorePrefs() {
  var k; try { for (k in PREF.rtf) { app.wordRTFImportPreferences[k] = PREF.rtf[k]; } } catch (e) {}
  try { app.findChangeTextOptions.includeFootnotes = PREF.fn; app.findChangeTextOptions.caseSensitive = PREF.cs; app.scriptPreferences.measurementUnit = PREF.mu; app.scriptPreferences.userInteractionLevel = PREF.ui; } catch (e2) {}
  app.findTextPreferences = NothingEnum.NOTHING;
}
function build(C) {
  doc = app.open(new File(C.template), false);
  app.scriptPreferences.measurementUnit = MeasurementUnits.MILLIMETERS;
  doc.viewPreferences.horizontalMeasurementUnits = MeasurementUnits.MILLIMETERS;
  doc.viewPreferences.verticalMeasurementUnits = MeasurementUnits.MILLIMETERS;
  var story = mainStory(), ps = story.paragraphs, i, tIdx = -1;
  var want = {"Autor": C.author, "Afiliacja": C.affiliation, "Tytuł": C.title};
  for (i = 0; i < ps.length; i++) {
    var sn = ps[i].appliedParagraphStyle.name;
    if (want[sn] !== undefined) { ps[i].characters.itemByRange(0, ps[i].characters.length - 2).contents = want[sn]; if (sn === "Tytuł") { tIdx = i; break; } }
  }
  if (tIdx < 0) { throw new Error("no Tytuł paragraph in the template"); }
  story.characters.itemByRange(story.paragraphs[tIdx + 1].index, story.characters.length - 1).remove();
  var tp = story.paragraphs[tIdx];   // title-note asterisk (Indeks górny: Gwiazdka is for the text markers)
  tp.insertionPoints[tp.characters.length - 1].contents = "*"; tp.characters[tp.characters.length - 2].appliedCharacterStyle = cstyle("Indeks górny");
  var p = app.wordRTFImportPreferences;
  p.importFootnotes = true; p.importEndnotes = false; p.importTOC = false; p.importIndex = false; p.useTypographersQuotes = false;
  p.preserveGraphics = false; p.importUnusedStyles = false; p.preserveTrackChanges = false; p.removeFormatting = false;
  p.convertPageBreaks = ConvertPageBreaks.NONE;
  p.resolveParagraphStyleClash = ResolveStyleClash.RESOLVE_CLASH_USE_EXISTING; p.resolveCharacterStyleClash = ResolveStyleClash.RESOLVE_CLASH_USE_EXISTING;
  story.insertionPoints[-1].place(new File(C.docx), false);
  var j, ms = doc.masterSpreads[0], tf;
  for (j = 0; j < ms.textFrames.length; j++) { tf = ms.textFrames[j]; if (String(tf.parentStory.contents).indexOf("Tytuł skrócony") >= 0) { tf.parentStory.contents = C.running_head; } }
  doc.sections[0].continueNumbering = false; doc.sections[0].pageNumberStart = C.page_start;
  autoflow(story);
  return story;
}
// asterisk notes into the first footnote of their page (srom_gwiazdki.jsx), before MB places any image; a spare page
// takes what they push on (autoflow drops it if it stays empty)
function seatNotes(story) {
  var pg = doc.pages.add(LocationOptions.AT_END), nf = pg.textFrames.add({geometricBounds: colBounds(pg)});
  story.textContainers[story.textContainers.length - 1].nextTextFrame = nf;
  $.global.SROM_GWIAZDKI_LIB = true;
  $.evalFile(new File(new File($.fileName).parent + "/srom_gwiazdki.jsx"));
  var ok = run(doc), i;
  for (i = 0; i < out.length; i++) { log((ok ? "" : "ERROR ") + out[i]); }
}
function main() {
  var story = build(readCfg(A[0]));
  if (A[3] === "full") { placeTags(story, readCfg(A[0])); autoflow(story); seatNotes(story); autoflow(story); }
  var i, over = 0;
  for (i = 0; i < doc.stories.length; i++) { if (doc.stories[i].overflows) { over++; } }
  for (i = 0; i < doc.fonts.length; i++) { if (doc.fonts[i].status !== FontStatus.INSTALLED) { log("FONT " + doc.fonts[i].name); } }
  doc.save(new File(A[1]));
  if (A[3] === "full") {
    doc.exportFile(ExportFormat.INDESIGN_MARKUP, new File(A[4]), false);
    app.pdfExportPreferences.pageRange = PageRange.ALL_PAGES;
    doc.exportFile(ExportFormat.PDF_TYPE, new File(A[5]), false);
  }
  log("RESULT: pages " + doc.pages.length + ", overset " + over + ", footnotes " + story.footnotes.length + ", images " + doc.allGraphics.length);
}
savePrefs();
app.scriptPreferences.userInteractionLevel = UserInteractionLevels.NEVER_INTERACT;
try { main(); } catch (e) { log("ERROR " + e + " line " + e.line); }
try { if (doc) { doc.close(SaveOptions.NO); } } catch (e2) { log("CLOSE ERROR " + e2); }
restorePrefs();
var rf = new File(A[2]); rf.encoding = "UTF-8"; rf.lineFeed = "Unix"; rf.open("w"); rf.write(LOG.join("\n")); rf.close();
LOG.join(" | ");
