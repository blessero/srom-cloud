// srom_gwiazdki_run.jsx — srom_gwiazdki.jsx on a closed file, saved only on RESULT: OK (scripts/gwiazdki.sh).
// arguments: [0] indd, [1] srom_gwiazdki.jsx
//@target indesign
var SROM_GWIAZDKI_LIB = true, A = arguments, d = null, i, res = "", ui = app.scriptPreferences.userInteractionLevel;
for (i = 0; i < app.documents.length; i++) { try { if (app.documents[i].fullName.fsName === File(A[0]).fsName) { d = app.documents[i]; } } catch (e) {} }
if (d) { res = "!! " + d.name + " is open in InDesign: close it first. NOTHING CHANGED."; }
else {
  app.scriptPreferences.userInteractionLevel = UserInteractionLevels.NEVER_INTERACT;
  try {
    $.evalFile(File(A[1]));
    d = app.open(File(A[0]), false);
    if (run(d)) { report(d); d.save(); out.push("SAVED"); } else { out.push("not saved, the file is as it was"); }
    res = out.join("\n");
  } catch (e) { res = out.join("\n") + "\n!! " + e + " (line " + e.line + "); not saved"; }
  finally {
    if (d) { d.close(SaveOptions.NO); }
    app.scriptPreferences.userInteractionLevel = ui;
  }
}
res;
