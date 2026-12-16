# RIP pitfalls — what cost time in earlier rips (read before step 1b/3/4b)

One line per trap: the symptom, the cheap fix. Added from the Davis RIP (03.11.2026). Lines are appended at the routing step
(workspace `CLAUDE.md` § Close of every session), not during a rip; the threshold is a trap that cost more than ten minutes or let
a wrong file past a gate. INJECT lessons go here too, in a `## INJECT` section added with the first one. Tool bugs are not listed
here (they go to a C-item), only what to do meanwhile; a line ending `(C<n>)` is deleted once that C-item is ticked in STATUS.md
§ For the skills.

## DOCX in (step 1a)
- **ODT (or RTF, DOC) from the author.** `docx_in.py` converts any non-DOCX input itself with soffice (into a temp
  dir) and says so in `_import.md` (since 3c76320, C55); if soffice fails it stops with one line naming the
  `soffice --headless --convert-to docx` command. The conversion keeps the footnotes (Bijak review, 15.11.2026: 5 of 5);
  still check footnotes, italics and tracked changes in the import report.

## PDF in (step 1b)
- **Publisher boilerplate mid-paragraph.** Open-access T&F/Routledge PDFs put CONTACT, ©, the licence text and the first footnote on the
  page-2 foot, which the extractor leaves in the middle of the Introduction's paragraph ("…both states aimed to transform removed |
  CONTACT… | children into…"). Look at page 2 as an image; cut the block and rejoin the paragraph. Same for running heads.
- **Tables float in print** (top of a page, mid-paragraph, even rotated 90° on their own page) and the extractor splits the paragraph
  around them and shreds the cells. Rebuild each table as a pipe table by hand from the page image, put it after the first paragraph
  boundary, rejoin the paragraph, and leave a `<!-- DO SPRAWDZENIA -->` comment with the printed position. Never trust cell text from the extractor.
- **Table notes break the extractor's marker order** (EXTRACT CHECK "marker order", "unmarked"): expected, read and resolve, do not chase.
- **Write the clean-up as a script** (`work/<id>/prep.py`: regex cuts, each asserted to match exactly once, logged to `prep_log.md`), never by
  hand-editing `_pdf.md`: a re-run after a fix must give the same file. Do the cuts that open a long dependency chain first (what you cut out
  of a paragraph must not be needed by a later cut).

## refs.json (step 3)
- **No `null` anywhere.** A `None` field (`container-title`, `publisher`, `issued`) makes pandoc stop with "expected String or Number, but encountered
  Null" and no key name. In `refs.py` helpers drop `None` values before dumping; if the error appears, grep refs.json for `null`.
- **A work cited only by a short form** ("Kaps, ‘Differences’, 146–7") still needs an entry, with `[BRAK …]` for what the author did not give:
  a note that mixes a key and the literal short form fails `check.py --keyed` ("page numbers lost"), and a literal note that names an author in
  refs.json fails it ("cited but not keyed"). Enter it, key the note, put the missing data in the queries. Never complete it from memory.
- **The author's slips stay as written** (`srom-as-written` for the form the original note uses: a misspelt surname, a shortened title), flagged in
  the notes sheet; otherwise the keyed check cannot find the author in the original note.

## Keying (step 4b)
- **Run `check.py --keyed` on a skeleton early** (every note literal, 5 notes keyed), then widen: 25 errors at once hide which are real.
- **A press/archive locator next to a key** ("*PZ* (31 May 1780): 5; [@x, s. 210]"): the check reads the colon page only when a key is present and
  then finds it lost. Write "…, s. 5" and flag the normalisation, or key the whole note.

## INJECT
- **Asterisk notes after any reflow:** they sit inside the page's first footnote and stay there when their marker moves to another page.
  Run `scripts/gwiazdki.sh` again after images or corrections, before the final pass (`references/indesign.md` § Asterisk notes).
- **The old `_gwiazdki.jsx` (until 16.12.2026)** put a `* ` before the title note's second paragraph (Pahulich `_CODE`); the new script stops on
  the count ("asterisk notes 9, markers 7"). Delete that asterisk, then run. Do not run a `_gwiazdki.jsx` still lying in an old build folder.
- **(history: `_ibidem.jsx` retired 09.12.2026)** **`_ibidem.jsx apply` retyped notes longer (until 01.12.2026; now it only shortens them back to Ibidem):** the story goes overset and an asterisk note lands a page from its marker; no step reflows.
  After Ibidem and after the final pass: autoflow, re-seat the asterisk notes (`gwiazdki.sh`), then verify (no overset, each note on its marker's page); `_ibidem.jsx apply` now prints `story overset: yes/no` (C58).
- **Anchor sentences hold footnote markers (U+0004) mid-sentence**, so `findText` on the sentence finds nothing. Match on `story.contents`
  with the markers stripped.
- **A recursive ExtendScript helper with a shared loop index loops inside InDesign, and a running script cannot be stopped from outside**
  (only a force-quit; the recovered copy is closed unsaved). Local index and a depth cap in every recursive helper; try it on a throwaway
  copy before the real document.
