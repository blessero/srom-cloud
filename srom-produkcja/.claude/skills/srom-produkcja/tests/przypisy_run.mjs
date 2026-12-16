// Runs retype() of a generated <stem>_przypisy.jsx on stand-in notes: argv: jsx, JSON [[noteIndex, oldMarkedText, asteriskNote?], …]
// (*…* = Kursywa). The stand-in copies InDesign: new text takes the formatting of the first character it replaces.
import fs from "fs";
const src = fs.readFileSync(process.argv[2], "utf8");
const pick = (name) => { const a = src.indexOf(`function ${name}(`); return src.slice(a, src.indexOf("\n}\n", a) + 3); };
const NOTES = new Function(src.slice(src.indexOf("var NOTES = ["), src.indexOf("\n];", src.indexOf("var NOTES = [")) + 3) + "return NOTES;")();
const [retype, bodyStart, flat, plain] = new Function("OverrideType", pick("bodyStart") + pick("starLen") + pick("flat") + pick("plain") + pick("retype") +
  "return [retype, bodyStart, flat, plain];")({ CHARACTER_ONLY: 1 });
const out = [];
for (const [i, marked, star] of JSON.parse(process.argv[3])) {
  let chars = [], it = false;
  for (const c of "\u0004\t" + marked) { if (c === "*") it = !it; else chars.push({ c, style: it ? "Kursywa" : "-", local: false }); }
  const head = star ? [...star + "\r"].map((c) => ({ c, style: "-", local: false })) : [];
  chars = [...head, ...chars];
  const range = (a, b) => ({
    set contents(s) { const f = chars[a]; chars.splice(a, b - a + 1, ...[...s].map((c) => ({ ...f, c }))); },
    applyCharacterStyle(st) { for (const x of chars.slice(a, b + 1)) { if (st.name === "[None]") { if (x.style !== "-") x.local = true; x.style = "-"; } else { x.style = st.name; x.local = false; } } },
    clearOverrides() { for (const x of chars.slice(a, b + 1)) x.local = false; },
  });
  const note = { paragraphs: [...(star ? [{ appliedParagraphStyle: { name: "Przypis GWIAZDKOWY" }, characters: head.slice() }] : []), { appliedParagraphStyle: { name: "Przypis" }, characters: [] }], characters: { itemByRange: range }, insertionPoints: [], texts: [{ get contents() { return chars.map((x) => x.c).join(""); } }] };
  const doc = { characterStyles: Object.assign([{ name: "[None]" }], { itemByName: (nm) => ({ name: nm, isValid: true }) }) };
  retype(doc, note, NOTES[i]);
  let s = "", on = false;
  const kept = chars.splice(0, head.length).map((x) => x.c).join("") === (star ? star + "\r" : "");
  for (const x of chars.slice(2)) { const k = x.style === "Kursywa" || x.local; if (k !== on) { s += "*"; on = k; } s += x.c; }
  out.push({ i, kept, text: s + (on ? "*" : ""), prefix: chars[0].c === "\u0004" && chars[1].c === "\t",
             same: flat(plain(NOTES[i])) === flat(chars.slice(bodyStart(chars.map((x) => x.c).join(""))).map((x) => x.c).join("")) });
}
console.log(JSON.stringify(out));
