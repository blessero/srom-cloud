// srom-przeglad-skladu: read-only inventory of a layout. arguments: [0] indd path, [1] anchors "a|b|c" or "", [2] pages "2,6" or ""
app.scriptPreferences.userInteractionLevel = UserInteractionLevels.NEVER_INTERACT;
var f = File(arguments[0]), anchors = arguments[1] ? arguments[1].split("|") : [], only = arguments[2] ? ("," + arguments[2] + ",") : "";
var doc = null, wasOpen = false;
for (var d = 0; d < app.documents.length; d++) { try { if (app.documents[d].fullName.fsName == f.fsName) { doc = app.documents[d]; wasOpen = true; } } catch (e) {} }
if (!doc) doc = app.open(f, false);
var out = [];
function g(fn) { try { return fn(); } catch (e) { return "?"; } }
function r(a) { var s = []; for (var i = 0; i < a.length; i++) s.push(Math.round(a[i])); return s.join(","); }
function pg(it) { try { return it.parentPage ? it.parentPage.name : "pasteboard"; } catch (e) { return "?"; } }
function want(p) { return !only || only.indexOf("," + p + ",") >= 0 || p == "pasteboard"; }
try {
  var ms = null; for (var s = 0; s < doc.stories.length; s++) { if (doc.stories[s].textContainers.length > 3) ms = doc.stories[s]; }
  out.push("DOC " + doc.name + " pages=" + doc.pages.length + (wasOpen ? " (was open" + (doc.modified ? ", UNSAVED CHANGES" : "") + ")" : ""));
  var gs = doc.allGraphics;
  for (var i = 0; i < gs.length; i++) { var gr = gs[i], fr = gr.parent, p = pg(fr); if (!want(p)) continue;
    out.push("IMG p." + p + " [" + r(fr.geometricBounds) + "] ppi=" + g(function () { return gr.effectivePpi.join("x"); }) + " " + g(function () { return gr.itemLink.name + (gr.itemLink.status == LinkStatus.NORMAL ? "" : " LINK:" + gr.itemLink.status); })); }
  var items = doc.allPageItems;
  for (var i = 0; i < items.length; i++) { var it = items[i]; if (it.constructor.name != "TextFrame") continue;
    if (g(function () { return it.parentStory.textContainers.length; }) > 3) continue;
    var p = pg(it); if (p == "?" || !want(p)) continue;
    var c = g(function () { return it.contents.replace(/\r/g, " ¶ "); }); if (!c) continue;
    out.push("TXT p." + p + " id=" + it.id + " [" + r(it.geometricBounds) + "] " + g(function () { return it.paragraphs[0].appliedParagraphStyle.name; }) + (it.overflows ? " OVERSET" : "") + " :: " + c.substring(0, 140)); }
  if (ms) {
    out.push("MAIN overset=" + ms.overflows);
    app.findGrepPreferences = NothingEnum.NOTHING; app.findGrepPreferences.findWhat = "\\{[A-E] [^}]+\\}";
    var t = ms.findGrep(), tl = []; for (var i = 0; i < t.length; i++) tl.push(t[i].contents + "@" + g(function () { return t[i].parentTextFrames[0].parentPage.name; }));
    out.push("TAGS " + t.length + ": " + tl.join(" "));
    app.findGrepPreferences = NothingEnum.NOTHING;
    for (var k = 0; k < anchors.length; k++) { app.findTextPreferences = NothingEnum.NOTHING; app.findTextPreferences.findWhat = anchors[k];
      var res = ms.findText(), pl = []; for (var i = 0; i < res.length; i++) pl.push(g(function () { return res[i].parentTextFrames[0].parentPage.name; }));
      out.push("ANCHOR '" + anchors[k] + "' -> " + (pl.length ? pl.join(",") : "not found")); }
    app.findTextPreferences = NothingEnum.NOTHING;
  }
} finally { if (!wasOpen) doc.close(SaveOptions.NO); app.scriptPreferences.userInteractionLevel = UserInteractionLevels.INTERACT_WITH_ALL; }
out.join("\n");
