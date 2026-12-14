// srom-przeglad-skladu: prepended to every hands-on step by indd_run.sh. arguments: [0] indd (the _CODE copy), [1] spec JSON or ""
app.scriptPreferences.userInteractionLevel = UserInteractionLevels.NEVER_INTERACT;
var P = arguments[0];
if (!/_CODE\.indd$/.test(P)) throw new Error("ABORT: hands-on steps run only on a <name>_CODE.indd copy, not on " + P);
var doc = null; for (var d = 0; d < app.documents.length; d++) { try { if (app.documents[d].fullName.fsName == File(P).fsName) doc = app.documents[d]; } catch (e) {} }
if (!doc) doc = app.open(File(P), true);
var S = {}; if (arguments[1]) { var sf = File(arguments[1]); sf.encoding = "UTF-8"; sf.open("r"); S = eval("(" + sf.read() + ")"); sf.close(); }
var log = []; var kur = doc.characterStyles.itemByName("Kursywa"), none = doc.characterStyles.itemByName("[None]");
function r(a) { var s = []; for (var i = 0; i < a.length; i++) s.push(Math.round(a[i] * 10) / 10); return s.join(","); }
// replace a frame's whole story; ital = [[start, end), ...] in the new text; check the result: a duplicated frame once kept a stray tail
function fillText(tf, text, ital) {
  tf.contents = text; var st = tf.parentStory; st.texts[0].appliedCharacterStyle = none;
  for (var k = 0; k < ital.length; k++) st.characters.itemByRange(ital[k][0], ital[k][1] - 1).appliedCharacterStyle = kur;
  if (st.contents != text) log.push("WARN frame " + tf.id + ": story differs from the text set (" + st.contents.length + " vs " + text.length + " chars)");
}
