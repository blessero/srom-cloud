// srom_run_on.jsx — run one report script (e.g. _postimport.jsx) on a document opened hidden. args: indd, script
// The script finds the document in SROM_RUNDOC, so nothing the editor has open is read or changed. Nothing is saved.
#target indesign
var A = arguments, res = "", ui = app.scriptPreferences.userInteractionLevel;
app.scriptPreferences.userInteractionLevel = UserInteractionLevels.NEVER_INTERACT;
var SROM_RUNDOC = app.open(new File(A[0]), false);
try { res = String($.evalFile(new File(A[1]))); } catch (e) { res = "SCRIPT ERROR " + e + " line " + e.line; }
SROM_RUNDOC.close(SaveOptions.NO);
app.scriptPreferences.userInteractionLevel = ui;
res;
