---
name: srom-podpisy
description: Writes the captions of a Studia Romologica (SROM) article's illustrations from its InDesign layout. Each caption is opis + metryka, with translations of the foreign-language documents the images show, pull-quote options and cross-references that join images, text and sources. Use when MB asks to write captions, "podpisy", "napisy", "podpisy do ilustracji", "captions for <author>", "translate what's on the image", or gives a layout PDF (`SROM 2026/Skład/<Author>_t19.pdf`) and asks what goes under the pictures. Not for finding images, the register's data or permissions (srom-ikonograf), and not for the caption rules themselves (srom-kanon § 10).
---

# srom-podpisy — captions for a laid-out SROM article

MB lays out an article with dummy caption text, then asks for the real captions. A caption = **opis** (what the image
shows, why it is here) + **metryka** (data), by Kanon § 10.3; the register is Kanon § 10.2: dry, economical, no
evaluative adjectives, gravity from facts. The opis is MB's, but he asks for drafts, so write them so he can paste
them. **What he wants (MB, 08.12.2026):** think holistically and imaginatively, join the dots between images, text and
sources, and stay academic: only the narrative the reader needs, said economically.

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

## Method
1. **Map the layout.** Render the spreads (`pdftoppm -r 90`), view each, and list per folio which code sits where and
   which boxes it has: caption, translation box, pull quote. Match the pictures to the files by eye.
2. **Read the article whole**, then the paragraphs around each image: its axis decides what a caption keeps.
3. **Read every document image at full resolution** (crop and zoom the file, a third of a page at a time): transcribe
   what is legible, note page and line. Check what the image really shows against MB's description and the record's
   `why`. Both can be wrong: a table of Romani numerals taken for a list of names; "sadza" where the page says
   „śnieci ięczmienney”.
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
   - links to another article of the volume go in the notes, never in a caption.
6. **Metryka.** Take it from the register (§ 3) or the sheet row; where it is missing, or older than the holder's
   current record, re-read the record: the MDZ IIIF manifest (call number, licence), the Europeana record API
   (`dcIdentifier` = inventory number, date, a fuller description), the Deutsche Digitale Bibliothek API, Commons
   `extmetadata` → `Credit` (srom-ikonograf `references/sources.md`). Licences change (MDZ: CC BY-NC-SA → Public Domain
   Mark, 2026), and so does the rights line. Never bypass a bot check: use the API or leave a `[BRAK …]`.
7. **Write** (§ Writing), then **check**: every quotation against the transcription; every fact traceable to a record,
   the text or the page; anything unchecked is left out of the caption and named in the notes.

## Translation
- A full legible document passage the reader can read (a law, a letter, a chronicle entry): translate the passage
  that bears on the text, in full, in the box or the caption.
- A document shown mostly as an object (a broadsheet, a crop): one clause or one fact that carries the point
  (the 1719 patent: point five, the licence to kill; „Zigeuner” recurs throughout).
- A Latin or archaic formula familiar to specialists: render it inside the opis, narratively („„Zingara”, jak ją
  pospolicie nazywano”), never „po łacinie znaczy”.
- Old Polish stays in the original, transcribed as printed (j for i where the reader needs it), with a gloss only for
  an obscure word („tamquam complex banniti – jak wspólnik banity”).
- Where the text already translates the same words, reuse its wording, and for the rest check the Polish edition it
  cites (V19-105-style checklist). Race vocabulary in a historical quote follows the period word, as the text does;
  flag it in the notes.
- The translations are the editors', unless marked. A reading you are unsure of: translate only the clear clauses,
  „[…]” for the rest, and flag it.

## Writing
- Polish, Kanon § 10.2. Structure: `[opis], [datowanie], [rola] [twórca]. [Źródło]. [Prawa].` The opis may be
  several sentences; the date and maker close the last one. Do not repeat in the metryka what the opis says.
- Sets: one number, `Po lewej:` / `Po prawej:` / `Od góry:` (Kanon § 10.3), a full metryka each, `Obie:` for a shared
  source. The translation box text goes separately, marked as such.
- A real person in a photograph: name first, no framing beyond the record (Barbara Brutschi, 1852–1853).
- A painting or print made long after the scene says so plainly ("namalowany ponad sto lat później").
- No claim the sources do not make: who is in a painting, where a photo was taken, a statute's wording from memory.
- Pull quote: offer A/B: a sentence of the article, or a source tied to the image (attributed). Recommend one.
- Numbering „Il. n” in page order; note that the in-text references are still to be added.

## Deliver
- `work/<id>/ikonografia/podpisy.md`: header (date and time from `TZ=Europe/Madrid date`, the layout file and its
  date, „przekłady: redakcja”), then per image `**Il. n** (s. x) · <code>`, translation box, caption; at the end
  **Notes for MB** in English: *Decide* (pull quote, keep or drop, a crop), *Found and fixed in the data*, *Still open*.
  MB's own premises the check contradicts come first ("p. 13 shows numbers, not names").
- One STATUS.md line per text. If MB asks, update the record: § 3 rows with `Il.` and MB's files, § 6 entry,
  `kontaktowka.json`, rebuild with srom-ikonograf `scripts/kontaktowka_build.py`, backup to `workspace/_archive/<date>/`.
- Reply: corrections to MB's assumptions, the dots joined, the decisions, what is unverified; SendUserFile with the
  `podpisy.md` files as the last tool call.

Worked examples: `references/przyklady.md` (Pahulich and Tittel PTA, vol. 19, 08.12.2026).
