// Runs retype() of a generated <stem>_ibidem.jsx on a stand-in note. argv: jsx, JSON [[number, noteText], …], and
// optionally "restore": then restore() runs instead (a note retyped in full goes back to Ibidem).
// The stand-in keeps one "italic" flag per character and copies InDesign where the old script went wrong: new text
// takes the formatting of the first character it replaces, and applying [None] keeps the look as a local override.
import fs from "fs";
const src = fs.readFileSync(process.argv[2], "utf8");
const pick = (name) => { const a = src.indexOf(`function ${name}(`); if (a < 0) return ""; return src.slice(a, src.indexOf("\n}\n", a) + 3); };
const MAP = new Function(src.slice(src.indexOf("var MAP = {"), src.indexOf("\n};", src.indexOf("var MAP = {")) + 3) + "return MAP;")();
const [retype, isRetyped, restore] = new Function("ITALIC", "OverrideType", pick("occurrences") + pick("retype") + pick("isRetyped") + pick("leadIn") + pick("ibidForm") + pick("flat") + pick("restore") + "return [retype, isRetyped, restore];")("Kursywa", { CHARACTER_ONLY: 1 });
const mode = process.argv[4] || "retype";
const out = [];
for (const [n, marked] of JSON.parse(process.argv[3])) {
  let chars = [], it = false;
  for (const c of "\u0004 " + marked) { if (c === "*") it = !it; else chars.push({ c, style: it ? "K" : "-", local: false, trk: -10 }); }
  const range = (a, b) => ({
    set contents(s) { const f = chars[a]; chars.splice(a, b - a + 1, ...[...s].map((c) => ({ ...f, c }))); },
    applyCharacterStyle(st) { for (const x of chars.slice(a, b + 1)) { if (st.name === "Kursywa") { x.style = "K"; x.local = false; } else { if (x.style === "K") x.local = true; x.style = "-"; } } },
    clearOverrides() { for (const x of chars.slice(a, b + 1)) { x.local = false; x.trk = 0; } },
    get tracking() { return chars[a].trk; },
    set tracking(v) { for (const x of chars.slice(a, b + 1)) x.trk = v; },
  });
  const characters = { itemByRange: range, item: (i) => ({ tracking: chars[i].trk }), get length() { return chars.length; } };
  const note = { get characters() { return characters; }, texts: [{ get contents() { return chars.map((x) => x.c).join(""); }, get characters() { return characters; } }] };
  const doc = { characterStyles: Object.assign([{ name: "[None]" }], { itemByName: (nm) => ({ name: nm }) }) };
  const ok = mode === "restore" ? restore(doc, note, MAP[n]) : retype(doc, note, MAP[n]);
  let s = "", on = false;
  for (const x of chars.slice(2)) { const i = x.style === "K" || x.local; if (i !== on) { s += "*"; on = i; } s += x.c; }
  const seen = isRetyped(note.texts[0].contents, MAP[n]);
  out.push({ n, seen, ok: !!ok, text: s + (on ? "*" : ""), tracking: chars.slice(2).every((x) => x.trk === -10) });
}
console.log(JSON.stringify(out));
