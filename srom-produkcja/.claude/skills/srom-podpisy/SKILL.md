---
name: srom-podpisy
description: Writes the captions of a Studia Romologica (SROM) article's illustrations from its InDesign layout. Each caption is opis + metryka, with translations of the foreign-language documents the images show, pull-quote options and cross-references that join images, text and sources. Use when MB asks to write captions, "podpisy", "napisy", "podpisy do ilustracji", "captions for <author>", "translate what's on the image", or gives a layout PDF (`SROM 2026/Skład/<Author>_t19.pdf`) and asks what goes under the pictures. Not for finding images, the register's data or permissions (srom-ikonograf), and not for the caption rules themselves (srom-kanon § 10). Also embeds the finished captions and translations in the article's InDesign file ("wstaw podpisy do InDesigna", "embed the captions").
---

# srom-podpisy — captions for a laid-out SROM article

MB lays out an article with dummy caption text, then asks for the real captions. A caption = **opis** (what the image
shows, why it is here) + **metryka** (data), by Kanon § 10.3; the register is Kanon § 10.2: dry, economical, no
evaluative adjectives, gravity from facts. The opis is MB's, but he asks for drafts, so write them so he can paste
them. **What he wants (MB, 08.12.2026):** think holistically and imaginatively, join the dots between images, text and
sources, and stay academic: only the narrative the reader needs, said economically. **And, after his corrections of
the first Pahulich and Tittel drafts (same day): succinct and technical, not narrative.** The readers are Romani-studies
and history specialists who can fill the gaps: the caption names, dates, quotes and locates; it does not describe what
the picture shows, explain what an image means, or tell what the field already knows (§ Writing, *Cut*).

## Inputs
| what | where |
|---|---|
| layout PDF | `SROM 2026/Skład/<Author>_t19.pdf`. **Pages 2 onward are spreads** (`pdfinfo -box`: 935 pt wide): PDF page *k* holds folios 2(k−1) and 2k−1. MB's page numbers are folios |
| image files | `SROM 2026/Articles/<Author>/`, named by the kontaktówka code (`S2-f.jpg`; `_LK` = a better copy, `2x scale`/Topaz = an upscale) |
| record | `workspace/srom-produkcja/work/<id>/ikonografia/`: `ikonografia.md` (§ 3 register, § 6 doubts), `kontaktowka.json` (rows: title, holder, why, metryka) |
| text | the Polish build (`work/<id>/build/<id>_pl.md`) or the translator's `srom-tlumacz/work/<id>/<id>_pl.md`; never the PDF's text layer (ligatures break) |
| rules | srom-kanon `references/kanon-redakcyjny.md` § 10 (structure, register, metryka formula, sets) |

`{A S2-f}` tags in the layout are leftovers of the image tagging and often a little shifted: a hint, not the placement.
Dummy captions say only that a box is there, and its size and place (a translation box, a caption line, a pull quote).
A dummy is often a copy of another image's caption (Tittel p. 32 carried Kraus's caption): never read it as the caption
of the image it sits under.
**MB's own captions in the .indd are the master** once he has edited them (14.12.2026: he had shortened most of the
v2 texts in the frames). Read them from the file before drafting (srom-przeglad-skladu `scripts/layout_map.py`), and
correct only errors in them: a fact, a typo, a page reference. Keep his cuts. `podpisy.md` then says which numbers the
frames hold.

## Method
1. **Map the layout.** Render the spreads (`pdftoppm -r 90`), view each, and list per folio which code sits where and
   which boxes it has: caption, translation box, pull quote. Match the pictures to the files by eye.
2. **Read the article whole**, then the paragraphs around each image: its axis decides what a caption keeps.
3. **Read every document image at full resolution** (crop and zoom the file, a third of a page at a time): transcribe
   what is legible, note page and line. Check what the image really shows against MB's description and the record's
   `why`. Both can be wrong: a table of Romani numerals taken for a list of names; "sadza" where the page says
   „śnieci ięczmienney”.
   Handwritten names (Kurrent, engraved labels): transcribe only the readings you are sure of, and list the doubtful
   ones in the notes (Weissenbruch's plate: six of twenty names in the caption).
   An image's own label beats the record's paraphrase. Durheim's album writes „falsch Barbara Pfister”, i.e. an alias
   the police thought false, so the caption says „alias”, not „też Pfister”.
4. **Decide what to translate** (§ Translation). A text box marks a translation MB expects.
5. **Join the dots.** Use only what the sources hold, and tell it by the choice of facts, never by commentary:
   - the same formula or accusation across images (*vulgo dicta*, *vulgarely called*: 1424, 1567, 1577, 1581; Roma as
     spies, 1424 and 1498); a cross-reference „(il. n)” when one image explains another;
   - a sentence the text quotes from the page: give what the quote leaves out (its „[…]”) or what follows, never the
     quote again;
   - a pair on one spread (MB: "the emperor's ploughing as propaganda against real people toiling"): hint through
     the facts chosen („prowadzi pług chłopa” beside „oracze na numerowanych zagonach”);
   - a pair placed together only to fill a page: look for a real link before calling it accidental (Kant's
     „od Pytii po Cygankę” beside Chodowiecki's fortune-teller);
   - links to another article of the volume go in the notes, never in a caption;
   - **an engraving printed inside a press article** (Harper's Bazar 1876, „A Lincolnshire Gang”): the article is the
     document. Quote the passage that bears on the text (the ages, the miles walked) rather than describing the scene.
     The metryka is the issue and pages, with the painting named in the opis;
   - **a law shown by its first page**: give the clause that bears on the text, even when it stands on a page the
     image does not show, with that page number (1867 Gangs Act § 4, s. 1502). Its link to another image goes in the
     facts chosen (Harper's „eight is the age”);
   - **is it the right article?** Before captioning, grep the volume's other `ikonografia.md` records for the item.
     An image the text does not discuss but another article quotes belongs there (Pahulich Il. 6, the 1773 Pressburg
     raid: Davis & Perheentupa's S1-a, their n. 186): say so in the notes.
6. **Metryka.** Take it from the register (§ 3) or the sheet row; where it is missing, or older than the holder's
   current record, re-read the record: the MDZ IIIF manifest (call number, licence), the Europeana record API
   (`dcIdentifier` = inventory number, date, a fuller description), the Deutsche Digitale Bibliothek API, Commons
   `extmetadata` → `Credit` (srom-ikonograf `references/sources.md`). Licences change (MDZ: CC BY-NC-SA → Public Domain
   Mark, 2026), and so does the rights line. Never bypass a bot check: use the API or leave a `[BRAK …]`.
7. **Write** (§ Writing), then **check**: every quotation against the transcription; every fact traceable to a record,
   the text or the page; anything unchecked is left out of the caption and named in the notes.
   **Page references to the text inside a caption („(s. 21)”) move with the layout.** Re-check every one against the
   current layout before delivering (Tittel: the motto moved from s. 4 to s. 5 and the 1788 quote from s. 17 to s. 21
   between two layouts). A holder's page that refuses scripted requests (Villanova: „We could not process this
   request”) leaves the rights line as `[BRAK: prawa]` and goes to MB's to-do list as a check in his browser.

## Translation
- A full legible document passage the reader can read (a law, a letter, a chronicle entry): translate the passage
  that bears on the text, in full, in the box or the caption.
- A document shown mostly as an object (a broadsheet, a crop): one clause or one fact that carries the point
  (the 1719 patent: point five, the licence to kill). But read the whole document first: if the strongest matter
  is more than one clause, say so in the notes and offer a full page with a translation box of the numbered points that
  bear on the text (the same patent, read whole: outlawry, hanging at 18, children kept back, penalties painted on
  border posts, a bounty), with a short-caption variant for the smaller layout.
- An inscription or label in Latin, German or French: give it in the original, italic. A Polish scholar reads it.
  Translate it once, in brackets, only where the caption's point rests on it, at its first occurrence in the article
  (il. 1: *Zingara vulgo dicta* („zwana pospolicie Cyganką”); il. 9 then has only *Singara vulgo dicta siue erratica
  femina Orientalis*). Never weave it into a narrative sentence (v1 „*Zingara*, jak ją pospolicie nazywano, z dzieckiem
  na ręku…” was rejected as too narrative), never „po łacinie znaczy”. A title in English, German or French in the
  metryka is not translated in the opis either.
- Old Polish stays in the original, transcribed as printed (j for i where the reader needs it), with a gloss only for
  an obscure word („tamquam complex banniti – jak wspólnik banity”).
- Translate from the original's syntax, never from a secondary paraphrase: v1 of the Cornova line turned the subject
  into the object („Cygana choćbyś wybielił” for «Ţiganu şi d'a înălbi», i.e. „Cygan, choćby i zbielał”).
- Where the text already translates the same words, reuse its wording, and for the rest check the Polish edition it
  cites (V19-105-style checklist). Race vocabulary in a historical quote follows the period word, as the text does;
  flag it in the notes.
- The translations are the editors', unless marked. A reading you are unsure of: translate only the clear clauses,
  „[…]” for the rest, and flag it.

## Writing
- **Cut** (MB, 08.12.2026, corrections to Pahulich and Tittel; before/after in `references/przyklady.md`):
  - what the reader sees: the child on her arm, the flask, the cart wheels, guests at a table;
  - what an image means or does: the emperor at the plough „as a model of the labour forced on settled Roma” — the
    pairing on the spread says it; the same for any juxtaposition: choose the facts, add no gloss;
  - what the field knows: that Bielski copied Münster, what *Neubauern* meant, a collector's life dates and career;
  - a translated title when the original stands in the metryka;
  - a discrepancy with the text in a full sentence: one bracket, „(w tekście artykułu: 1499)”;
  - background that explains why the photo is there: one clause in brackets („(pręgierze, krzyże pokutne, miejsca
    sądów)”), not a biography.
  The opis is normally one sentence; a second only for a quoted passage or a fact the reader cannot supply. Position
  words are short: „U góry: …, u dołu: …”, never „Pod spodem wierszyk”. A gloss is a word: *Heiden* – poganie.
- Polish, Kanon § 10.2. Structure: `[opis], [datowanie], [rola] [twórca]. [Źródło]. [Prawa].` The opis may be
  several sentences; the date and maker close the last one. Do not repeat in the metryka what the opis says.
- Sets: one number, `Po lewej:` / `Po prawej:` / `Od góry:` (Kanon § 10.3), a full metryka each, `Obie:` for a shared
  source. The translation box text goes separately, marked as such.
- A real person in a photograph: name first, no framing beyond the record (Barbara Brutschi, 1852–1853).
- A painting or print made long after the scene says so plainly ("namalowany ponad sto lat później").
- No claim the sources do not make: who is in a painting, where a photo was taken, a statute's wording from memory.
- Pull quote: offer A/B: a sentence of the article, or a source tied to the image (attributed). Recommend one.
- Numbering „Il. n” in page order; note that the in-text references are still to be added.

### Typography (Kanon § 3.4, § 7.2): write it as markup, the embed step applies it
`podpisy.md` marks italics with `*…*` inside the caption text, so nobody sets it by hand in InDesign. Apply the
Kanon, no more:
- **Italic**: titles of works in the metryka and in the opis (book, collection, article, chapter given as a locator,
  pamphlet, painting, print); a cited foreign word, Latin formula or foreign exonym, as a word, without quotation
  marks (`*Zigeuner*`, `*vulgo dicta*`, `*Zingara*`, `(*Neubauern*)`, `(niem. *Ziegeunerin auß Orient*)`); Romani and
  foreign forms listed with a gloss (`*Duj* – *Du* – *Zwey* (dwa)`).
- **Inverted italics**: in an italic title the foreign exonym, a foreign word or a Latin formula goes roman: end the
  italic and restart it (`*Edict, daß die* Zigeuner *[…] werden sollen*`). Never `**`, never `_`.
- **Roman, in „ ”**: every quotation, foreign or translated, and a heading quoted from the document in the opis (a
  chapter heading, a title page, `„O Cyganach”`); journal and newspaper titles (`„Preßburger Zeitung”`); series.
- **Roman always**: names of persons, places (`Zigeunerstock` the crossroads), institutions, ethnonyms, collection
  names (`Sammlung Frölich`).
- No bold, no small caps, no underline in a caption. Non-breaking spaces are not typed: the style „Podpisy” has the
  GREP rules (Kanon § 3.3). A standalone line `*Label:*` is a section marker (below), not italic text; a paragraph
  that opens with an italic label ending in „:” (`*Wariant do B:* …`) is set flush left as a note.
- A licence name (`CC BY-SA 4.0.`) is written plainly; the embed step makes it a hyperlink (Kanon § 10.3 pt 5).

### Structure of `podpisy.md` that the embed step reads
Per image `**Il. n** (s. x) · <codes>` (a spread: `(s. 14–15)`); then either one caption paragraph, or sections
introduced by a standalone label line: `*Ramka z przekładem …:*` (translation box), `*Podpis:*` / `*Podpis (wariant …):*`
(caption), any other label (pull-quote text). One text box per section. Everything from `## Notes for MB` on is ignored.

## Deliver
- `work/<id>/ikonografia/podpisy.md`: header (date and time from `TZ=Europe/Madrid date`, the layout file and its
  date, „przekłady: redakcja”), then per image `**Il. n** (s. x) · <code>`, translation box, caption; at the end
  **Notes for MB** in English: *Decide* (pull quote, keep or drop, a crop), *Found and fixed in the data*, *Still open*.
  MB's own premises the check contradicts come first ("p. 13 shows numbers, not names").
- **Embed in the layout** (MB, 08.12.2026): `python3 scripts/embed_podpisy.py <id> [--page N=P]` puts every section of
  `podpisy.md` into the article's InDesign file (`work/<id>/sklad/`) as a text box on the pasteboard beside the page of
  its illustration, on the layer „Podpisy – robocze (poza stroną)”: captions in style „Podpisy” (centred), translations
  and pull quotes flush left, italics and licence hyperlinks applied, a bold label line on top of each box. Boxes are
  scratch material: not printed or exported; MB copies a text into the real frame or deletes the layer. Notes and
  InDesign comments were rejected (no character formatting). Details:
  - run it only after the text is final: a re-run replaces the layer, edits made in the boxes are lost;
  - the file is saved; it refuses one that is open with unsaved changes. A copy of the .indd goes to a temp folder
    (path printed). The .idml is not regenerated. InDesign must be installed; it need not be running;
  - it warns when an image whose link starts with a kontaktówka code sits on another page than `podpisy.md` says
    (Pahulich Il. 11: the layout moved it from p. 29 to p. 28): re-run with `--page 11=28`;
  - `--dry-run` parses only (box count, italic runs, links); `--no-save` leaves the document open and unsaved;
  - after a run: tell MB the box count, the warnings, and that the pasted text keeps italics and links.
  - with a review copy beside MB's file (`<name>_CODE.indd`, srom-przeglad-skladu) the folder holds two .indd files and
    the script stops: name the target with `--indd`;
  - writing the captions straight into the real frames of that copy, rather than into pasteboard boxes, is the review
    skill's hands-on step (its `references/indesign.md`: no auto-height on a frame with text wrap; check each filled
    frame's full text).
- One STATUS.md line per text. If MB asks, update the record: § 3 rows with `Il.` and MB's files, § 6 entry,
  `kontaktowka.json`, rebuild with srom-ikonograf `scripts/kontaktowka_build.py`, backup to `workspace/_archive/<date>/`.
- Reply: corrections to MB's assumptions, the dots joined, the decisions, what is unverified; SendUserFile with the
  `podpisy.md` files as the last tool call.

Worked examples: `references/przyklady.md` (Pahulich and Tittel PTA, vol. 19, 08.12.2026).
