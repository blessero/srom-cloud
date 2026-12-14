---
name: srom-przeglad-skladu
description: Reviews MB's provisional InDesign layout of a Studia Romologica (SROM) article for its illustrations. It answers what is missing that should be in, what should be dropped or downgraded (smaller, cropped), what should move closer to its text or gain or lose prominence, and whether image and text are in balance. Output is a critique with evidence and a short to-do list for MB. On request it also reworks a copy of the layout (`<file>_CODE.indd`): images re-placed, caption frames filled, decided tags cleared. Use for "przegląd składu", "krytyka składu", "weryfikacja składu", "layout review", "review my layout", "check the design", "czy czegoś nie pominąłem", "co wyrzucić / zmniejszyć / przesunąć", or a layout PDF with questions about which images to keep. Not for finding images or rights (srom-ikonograf), and not for writing the captions themselves (srom-podpisy, usually run in the same pass but a separate step).
---

# srom-przeglad-skladu — review of a laid-out article's images

**Where it sits.** RIP → TRANS → INJECT puts the text into InDesign with illustration tags (`{A S10-a}`). The tags
come from the broad choice MB made on the contact sheet (the `pick` and `rec` fields), which is also what the author
saw on the review page. MB then designs from the tags: he drops some, adds some from outside the choice, and sizes and
places each image. When the provisional layout is done he asks for this review. Ikonograf's job was breadth. This
review is the narrowing: a second pair of eyes on the choices as they now stand on the page. Captions (srom-podpisy)
usually follow in the same pass, but they are their own step and may have been written earlier.

**Default output is the critique** (MB 14.12.2026). Touch InDesign only when MB asks for it ("zrób kopię", "apply",
"wstaw", "popraw w kopii"), and then only in a copy (§ Hands-on). Be critical (MB: "be critical of my choices … I need
to know"): a wrong choice of his is named with evidence, never smoothed over (memory: question MB's settled choices).
An aesthetic call he makes is respected once he gives the reason, but say what it costs.

## Inputs
| what | where |
|---|---|
| layout PDF | `SROM 2026/Skład/<Author>_t19.pdf`. Pages 2 onward are spreads (`pdfinfo -box`, 935 pt wide): PDF page *k* holds folios 2(k−1) and 2k−1. An export from the .indd may be single pages: check the page size |
| the .indd | `workspace/srom-produkcja/work/<id>/sklad/<id or name>.indd` (MB's master; never written to) |
| record | `work/<id>/ikonografia/`: `ikonografia.md` (§ 0 proposal, § 3 register, § 5 left out, § 6 doubts), `kontaktowka.json` (`pick`, `rec`, `why`, `also`) |
| taste | srom-ikonograf `references/patterns.md`: read §§ 1–14 and the text's § Cases before judging |
| text | the Polish build or the translator's `<id>_pl.md` (the text layer of the PDF breaks on ligatures; use it only to find page numbers) |
| captions | `ikonografia/podpisy.md` if srom-podpisy has run |

Before acting on anything MB states about the layout ("I dropped S11", "S16-b is now half a page"), check it against the
record and the layout itself. Where they disagree, say so in one line (memory: check MB's facts against the record).

## Method
1. **Map.** Run `scripts/layout_map.py <indd> [--anchors "phrase|phrase"]` (§ Tools). It lists, per page, every placed
   image (its link, effective ppi, and whether it is on the pasteboard), every caption frame and its text, every tag left in
   the text with its page, and the pages of the anchor phrases. Then render the PDF (`pdftoppm -r 45`) and look at every
   spread as a contact sheet. Match each picture to its sheet code by eye, not by file name alone.
2. **Anchors and drift.** For each image, find the passage it belongs to: its tag, the quote, the name, the law. Record
   its page. Some drift is fine, but **not more than two pages** (MB 14.12.2026: "not like a page or two drift"). An image
   further away is a "move", and the review says where it could go. A move changes the text flow: say which other
   anchors it shifts.
3. **Balance of the whole.** Count the image pages (full = 1, half = 0.5) against the text pages before the bibliography.
   Flag:
   - three image pages in a row;
   - two spreads with the same motif (two gallows scenes, two Fraktur pages);
   - a colour cluster (MB: "getting too colourful");
   - **text artefacts** (pages of print or manuscript the reader cannot read without the caption): count them and apply
     patterns § 4 *The quoted page is a false friend* and § 14.

   Tittel, 14.12.2026: about 13 image pages in 40 was too many. MB had already cut, and the review cut one or two more.
4. **Each image on merit.** One line each: keep / downgrade (smaller, crop) / drop / move, with the evidence from the
   record, the text and the page.
   - A spread is for an image whose point dies at one page: legible names (the Weissenbruch plate), a scene with many
     figures. An image that reads at half a page gets half a page.
   - Two images of one motif can both stay when they show different phenomena: the threat on a border plate, and a
     trial's named, executed people. Then vary their weight: one spread, one half page.
   - The weakest images to look at first:
     - a decorative scene that shows nothing the text argues (Doerstling's *Kant at table*);
     - an image that lives only through its caption (the Zigeunerstock crossroads: no post visible);
     - a second print page close after a stronger one (Kant 1788 three pages after the 1777 blow-up);
     - an image whose metryka is still incomplete.
5. **Omissions.** Go through the sheet's `rec`/`pick` główne that are not in the layout, and the images parked on the
   pasteboard. For each, say whether it is essential, nice to have, or rightly out. "Essential" needs a reason the
   reviewer can check: the article's hinge (the one place the subject word appears), a source the text names and shows
   nowhere else, a real person. Also say when the absence of something is right, so MB does not have to wonder.
6. **Swaps and alternatives.** When MB asks "would X fit there instead", read the text around the new place: its date,
   genre, the people and laws it names. Answer with the fit at both places (Tittel: the Gießen plate fits pp. 14–15 by
   date, a year after the 1725 edict, but fits p. 33 better, because of "the same laws in early modern Germany …
   execution"). Where no clear call can be made, give the alternatives and what would decide between them, and leave it
   to MB.
7. **Tags.** List the tags still in the text. Each one is either *decided* (its image is placed or rightly out) or
   *open* (an image parked on the pasteboard, a fallback that waits on a permission). In a hands-on pass only decided
   tags are removed (§ Hands-on).
8. **Captions** are a separate step: srom-podpisy, usually right after this one. The review only notes what a caption
   must fix: a name variant the record contradicts ("Barbara Pfister" is an alias in the police album), a page reference
   that has moved.

## Report (to MB, concise, in English)
1. **Fix first**: MB's premises the check contradicts; errors in the layout (a dummy caption left in, a wrong page
   reference).
2. **Answers to his questions**, each a verdict with its reason in two or three lines.
3. **Critique**: the per-image calls of step 4 that change something, then what is missing (step 5).
4. **To do (MB)**: numbered, one line each, his actions only (decide, check in his browser, ask a holder, rename the
   copy). Things the session did are not to-dos.

Record: one dated entry in `work/<id>/ikonografia/przeglad-skladu.md` (newest on top). It holds the findings and MB's
answers when they come. Rulings worth keeping for other texts go to srom-ikonograf `references/patterns.md` (§ Cases of
the text, or a principle), the same day. Add one STATUS.md line for the text.

## Hands-on (only when MB asks)
1. Copy the .indd to `<name>_CODE.indd` in the same `sklad/` folder. MB's file stays untouched. With two .indd files in
   the folder, srom-podpisy's `embed_podpisy.py` needs `--indd`.
2. Work in **small steps, each saved on its own**, through `scripts/indd_run.sh` (a timeout on every call): moves; then
   new caption frames; then text fixes in existing frames; then tags; then parked images. Read `references/indesign.md`
   before the first step: it records what hung InDesign and what broke.
3. After the last step: check that no text frame is overset, that the anchor pages match the targets, and that no stray
   frames are left. Export `<name>_CODE.pdf` beside the copy and send it with SendUserFile.
4. MB's own caption texts in the frames are the master once he has edited them. Change them only for errors (a fact, a
   typo, a page number) and keep his cuts.

## Tools
- `scripts/layout_map.py <indd> [--anchors "a|b|c"] [--pages 2,6,14]`: runs `layout_map.jsx` in InDesign (opened without
  a window, closed unsaved) and prints the inventory. Read-only.
- `scripts/indd_run.sh <body.jsx> <indd> [spec.json]`: runs a step on the copy with a 240 s limit. Every body gets `doc`,
  the spec `S`, `log[]`, `fillText(tf, text, italicRanges)` and `r(bounds)` from `indd_head.jsx`, and saves itself.
