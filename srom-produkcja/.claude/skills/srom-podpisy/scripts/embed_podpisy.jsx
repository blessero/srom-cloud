// srom-podpisy: build caption / translation text boxes on a pasteboard layer. Run by embed_podpisy.py; arguments[0] = spec JSON path.
var f = File(arguments[0]); f.encoding = "UTF-8"; f.open("r"); var S = eval("(" + f.read() + ")"); f.close();
var log = [];
var W = 88, GAP = 6, MARGIN = 5, TOP = 20;
app.scriptPreferences.userInteractionLevel = UserInteractionLevels.NEVER_INTERACT;

var target = File(S.indd), doc = null, wasOpen = false;
for (var i = 0; i < app.documents.length; i++) {
  if (app.documents[i].fullName && app.documents[i].fullName.fsName == target.fsName) { doc = app.documents[i]; wasOpen = true; }
}
if (wasOpen && doc.modified) throw new Error("ABORT: " + doc.name + " is open with unsaved changes; save or close it first");
if (!doc) doc = app.open(target, false);

try {
  var lay; try { lay = doc.layers.itemByName(S.layer); lay.name; lay.remove(); } catch (e) {}
  lay = doc.layers.add({ name: S.layer });
  var ps = doc.paragraphStyles.itemByName(S.pstyle);
  var kur = doc.characterStyles.itemByName("Kursywa"), bold = doc.characterStyles.itemByName("Pogrubienie");
  var black = doc.swatches.itemByName("Black");
  var cursor = {};
  for (var n = 0; n < S.frames.length; n++) {
    var fr = S.frames[n];
    var pg = doc.pages.itemByName(String(fr.page));
    if (!pg.isValid) { log.push("SKIP Il." + fr.il + ": no page " + fr.page); continue; }
    // does an image whose link starts with one of the codes sit on another page?
    for (var c = 0; c < fr.codes.length; c++) {
      var gs = doc.allGraphics;
      for (var g = 0; g < gs.length; g++) {
        var nm = ""; try { nm = gs[g].itemLink.name.toLowerCase(); } catch (e) {}
        if (nm.indexOf(fr.codes[c].toLowerCase()) == 0) {
          var gp = null; try { gp = gs[g].parent.parentPage; } catch (e) {}
          if (gp && !(parseInt(gp.name) >= fr.span[0] && parseInt(gp.name) <= fr.span[1]) && gp.name != String(fr.page)) log.push("WARN Il." + fr.il + ": podpisy.md says p." + fr.page + ", image " + fr.codes[c] + " sits on p." + gp.name + " (use --page " + fr.il + "=" + gp.name + ")");
        }
      }
    }
    var sp = pg.parent, left = (pg.side == PageSideOptions.LEFT_HAND);
    var key = sp.index + (left ? "L" : "R");
    var x1 = left ? (sp.pages[0].bounds[1] - MARGIN - W) : (sp.pages[sp.pages.length - 1].bounds[3] + MARGIN);
    if (cursor[key] === undefined) cursor[key] = TOP;
    var tf = sp.textFrames.add(lay, { geometricBounds: [cursor[key], x1, cursor[key] + 10, x1 + W] });
    tf.textFramePreferences.insetSpacing = [2, 2, 2, 2];
    tf.strokeColor = black; tf.strokeWeight = 0.25;
    tf.textFramePreferences.autoSizingReferencePoint = AutoSizingReferenceEnum.TOP_LEFT_POINT;
    tf.textFramePreferences.autoSizingType = AutoSizingTypeEnum.HEIGHT_ONLY;
    tf.contents = fr.text;
    var st = tf.parentStory;
    st.texts[0].appliedParagraphStyle = ps;
    for (var p = 0; p < fr.left.length; p++) {
      var para = st.paragraphs[p];
      if (fr.left[p]) para.justification = Justification.LEFT_ALIGN;
      if (p < fr.left.length - 1) para.spaceAfter = 3;
    }
    for (var r = 0; r < fr.ranges.length; r++) {
      var rg = st.characters.itemByRange(fr.ranges[r][0], fr.ranges[r][1] - 1);
      rg.appliedCharacterStyle = (fr.ranges[r][2] == "b") ? bold : kur;
    }
    for (var h = 0; h < fr.links.length; h++) {
      var url = fr.links[h][2], dest = doc.hyperlinkURLDestinations.itemByName(url);
      if (!dest.isValid) dest = doc.hyperlinkURLDestinations.add(url, { name: url, hidden: false });
      var src = doc.hyperlinkTextSources.add(st.characters.itemByRange(fr.links[h][0], fr.links[h][1] - 1));
      doc.hyperlinks.add(src, dest, { visible: false });
    }
    var gb = tf.geometricBounds;
    cursor[key] = gb[2] + GAP;
    log.push("Il." + fr.il + " " + fr.kind + " -> p." + fr.page + (left ? " left" : " right") + " pasteboard, " + Math.round(gb[2] - gb[0]) + " mm" + (tf.overflows ? " OVERSET" : ""));
  }
  if (S.save) doc.save();
} finally {
  if (!wasOpen) doc.close(SaveOptions.NO);
  app.scriptPreferences.userInteractionLevel = UserInteractionLevels.INTERACT_WITH_ALL;
}
log.join("\n");
