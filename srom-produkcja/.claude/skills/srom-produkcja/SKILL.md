---
name: srom-produkcja
description: Toolchain for Studia Romologica (SROM) production, stages RIP and INJECT: turns an article — a Polish Word file with footnotes, an author-date/Harvard manuscript, or a foreign-language PDF/DOCX — into a kanon-compliant Polish DOCX that imports into the SROM InDesign template with named paragraph/character styles and real footnotes (first citation / short form / Ibidem generated from CSL-JSON), plus the InDesign scripts. Owns the stage-gate spec of the whole pipeline (references/stages.md). Use whenever an SROM article is imported from DOCX/PDF, converted from author-date to footnotes, keyed into refs.json, exported as a Word working copy or proof, checked for note/marker integrity, taken back from translation, built, or prepared for InDesign; also for "build.py", "import do InDesign", "skład SROM", "korekta" (proofreader copy), assets / illustrations / photo tagging. Not for translating (srom-tlumacz), the house rules themselves (srom-kanon) or metadata, DOI and website work (srom-quant).
---

# srom-produkcja — from manuscript to InDesign

Priority order: **correct apparatus > nothing silently changed > speed.** Every step is a script with a
verdict line; nothing goes to InDesign unless `build.py` prints `PASS`. The house rules live in the
**srom-kanon** skill — `references/kanon-redakcyjny.md` (normative, Polish) and `RULES.md` (English digest), same
§ numbers; this skill implements them and cites them by §, never restates them. srom-kanon is **required**: the build
runs its linter and fails, saying so, if the skill is missing (looked up next to this skill, in `~/.claude/skills`, or
`$SROM_KANON`). Journal facts (ISSN, publisher, indexing …) are in srom-kanon's `references/SROM_knowledge_base.md`,
the one fact file; the stages of a text, with each stage's input, output and pass/fail check, in `references/stages.md`.

Scripts live in `scripts/` next to this file (`S=<skill dir>/scripts`). Requirements: pandoc ≥ 3.1 (tested with
3.8.3), Python ≥ 3.10 with python-docx, lxml, PyMuPDF, pikepdf (srom-quant's cover page) (`srom-produkcja/requirements.txt`, pinned to the versions the
suite runs on; `sh srom-produkcja/setup.sh` installs them on plain Linux). Work in the text's own folder
(`srom-produkcja/work/<id>/`; volume data in `srom-produkcja/volumes/`), never inside the skill directory. Where you
run decides the rest:
- **The editor's Mac (Claude Code)** — Python is the venv `~/.venvs/srom/bin/python` (the system `python3` is too
  old; wherever this file says `python3`, use the venv). InDesign is installed locally.
- **Cowork / plain Linux** — `python3` after `setup.sh`. InDesign runs on the editor's Mac: the build writes the DOCX
  and the `.jsx` scripts, he places the DOCX and runs the scripts (`references/stages.md` § 4).
- **claude.ai sandbox** — `python3`; work in `/home/claude/<article>/` and hand every intermediate file to
  the user (`present_files`) — the sandbox resets between sessions.

**Preflight, once per session (≈ 30 s):** `python3 <skill dir>/tests/run_all.py` → `SUITE ALL PASS`
(on the Mac it switches itself to the venv). A different pandoc version can change citeproc behaviour and
the DOCX reader; the tests are what proves the toolchain still does what this file says.

## The pipeline

| step | command | verdict | judgment needed (Claude / editor) |
|---|---|---|---|
| 1a DOCX in | `python3 $S/docx_in.py art.docx -o art.md` | `IMPORT OK/CHECK n` | `_import.md`: pending track changes, fake superscript notes, manual headings. The author's reference list goes to `art_bib.txt`; Zotero/Mendeley fields are harvested into `art_cited.md` + `art_refs.json`. Notes typed as text (superscript digits + numbered note paragraphs page by page, a PDF rip): add `--typed-notes` → real notes labelled with the source numbers; read every REPAIRED / GAP / LOST TEXT line against the PDF |
| 1b PDF in | `python3 $S/pdf_extract.py art.pdf -o src.md [--pages a-b]` | `EXTRACT OK/CHECK n` | `_extract.md`: hyphen joins, headings, verse, captions, retyped small caps, dropped lines, word check (every lost word read against the PDF); reference list → `src_bib.txt`; title/author/abstract → `src_front.md` (for the CSV) |
| 2 normalise | `python3 $S/normalize.py art.md -o art.md --log art_norm.md` | change log + flags | resolve every flag. Routine cleanup is all here (spaces, `..`/`...`/`....`/`….`, `,,` and `''` quotes, dashes, ranges, markers); the build fails while anything is left for it |
| 3 refs | Claude writes `refs.json` from `_bib.txt` (or completes `_refs.json`) per `references/srom-md.md` | `cite_map.py audit --refs refs.json --bib art_bib.txt` → `CITEMAP OK`; DOIs (§ 9.7): `lookup.py dois refs.json --csv art_q.csv --tsv doi_check.tsv`; missing places/publishers: `lookup.py imprints refs.json --csv art_q.csv --tsv imprints.tsv` (LoC, DNB, BN) | every PROBLEM line; a web text's publication date is entered only as the author gave it (§ 8.6: never looked up, never completed); DOI differences and proposals, catalogue imprints: the editor approves each before it enters refs.json |
| 4a author-date | `python3 $S/cite_map.py scan art.md --refs refs.json --apply art_fn.md` | `CITEMAP OK/FAIL` | INFLECTED, TRIMMED, YEAR-ONLY, YEAR-UNIQUE, IN-NOTE, NOT-CITED?, YEAR-ONLY?, PAGE-ONLY rows; a citation of a work missing from the author's list: `lookup.py missing "Names" year --csv art_q.csv` (query to the author, never into refs.json until confirmed); `art_q.csv` goes to `build.py --queries` |
| 4b footnoted | Claude keys literal notes → `[@key, s. N]` (archival, fieldwork, laws stay literal) | `check.py --keyed art.md art_keyed.md --refs refs.json` → `CHECK OK`, then `mutate_keyed.py art.md art_keyed.md --refs refs.json` → `MUTATIONS CAUGHT n/n` | a MISSED mutant is a hole in the check for this text's citation style: fix `check.py` (with a test) before handing over, or name the undecidable case in the queries |
| 5 Word | `python3 $S/export_work.py art.md -o art_robocza.docx` → you edit in Word → `docx_in.py art_robocza.docx -o art.md` (lossless; an author's copy: clear only creator and lastModifiedBy; a copy cleared further is still recognised) | `IMPORT OK` | the Word file is the master once exported; proof: `build.py --proof` |
| 5a Korekta (MB asks for the "korekta" / proofreader copy) | see **Korekta** below → `work/<id>/<id>_korekta.docx` | report: `Errors` none | – |
| 6 build | `python3 $S/build.py art.md --refs refs.json --out build/` | `PASS` / `FAIL` + `_report.md` | warnings; **`_pytania.md/.csv`** = the query sheet for author and editor; final build: copy `build/<stem>_citations.json` (the printed bibliography) to `volumes/<vol>/citations/<article_id>.json` for the Crossref deposit (srom-quant) |
| 7 InDesign | start from `SROM_szablon_v3.idml`; place DOCX with preset "SROM – pandoc", run `_postimport.jsx`, seat the asterisk notes (`scripts/gwiazdki.sh`, the session runs it; `image_tags.py` files have them), again after each reflow; then `srom_final_pass.jsx`; corrections after layout (notes): rebuild, then `_przypisy.jsx` on the layout (reports the notes that differ, retypes them on request); right before the PDF export `srom_zakladki.jsx` and `_doi.jsx` (if written: invisible DOI links, export with Hyperlinks ticked) | `RESULT: OK` | per `references/indesign.md` |
| 7a image tagging (MB asks for assets / illustrations / photo tags) | `python3 $S/image_tags.py work/<id>/sklad/tags.json --check`, then without `--check` (Mac): a fresh InDesign file, no images, a marker where each picked image goes | `TAGS CHECK OK`, `TAGS OK` | where each image goes and what belongs together: `references/image-tagging.md` |
| 8 volume lists | `python3 $S/volume_lists.py noty volumes/<vol>/srom_master_v3.csv --authors volumes/autorzy.tsv -o noty.docx` ("Noty o autorach"; placed like an article) | `NOTY OK/CHECK n` + report |

Before steps 1b, 3 and 4b read `references/rip-pitfalls.md` (traps that cost earlier rips time).
Re-run step 2 after 4a/5 (normalize is idempotent). `check.py art.md --refs refs.json` can be run
at any time; `build.py` runs it itself.

**Korekta** (proofreader copy: real Word footnotes, full apparatus and bibliography, no comments). Always from what
the Word master holds now, never from an older md: Polish original, `docx_in.py <id>_robocza.docx -o <id>.md`;
translation, from the md of the current take-back (`build/<id>_pl.md`, both `--refs`; new edits in the master are taken
back first). Then 2 → `build.py <id>.md --refs refs.json --out build_korekta --proof --front <id>_front_pl.md
--author "Imię Nazwisko"`. The front file gives the title block above the text: a translation's is srom-tlumacz's (from
the current take-back); for a Polish original write it in `work/<id>/` with the same headings (`# Tytuł`, and `# Podtytuł`,
`# Abstrakt`, `# Słowa kluczowe`, `# Keywords` where the text has them; `*…*` = italics), taking the title as approved
and the rest from the author's file, never made up. `--proof` writes the file even
with errors, so read the report: `Errors` must be none. Copy `build_korekta/<id>_korekta.docx` to
`work/<id>/<id>_korekta.docx` (translations: in `srom-tlumacz/work/<id>/`, if that is where the master is); the
`pl.srom.output-sync` job then puts its alias in `2. Output/Word/korekta/`. The proofreader's corrections go into the Word master, not into the copy.

## Scenarios

**A. Polish Word file, footnotes** (any text written in Polish, no TRANS; reviews and chronicles included) — first read
`references/polish-original.md`: the checks a Polish original gets in place of TRANS's intake (quotations, names and
transcription, facts), language corrections as tracked changes, the book-review header. 1a → 2 → 3 → 4b → V, L → 5 (the editor's content edit in the working copy) → 2 → 6 → 7. If the author used Zotero/Mendeley, 1a has
already keyed the citations (`_cited.md`): complete `_refs.json`, run `--keyed art.md art_cited.md`, go on
from the `_cited` file. Keying by hand is the only non-deterministic step; `--keyed` proves no page,
note or work was lost. *Lite variant* for an article whose notes are already kanon-clean: skip 3–4,
keep notes literal, put the whole bibliography as literal sections in the `::: {#bibliografia}` block.
Styles, markers and linter are still enforced, but first/short/Ibidem sequence is then the author's
and nothing verifies it.

**B. Author-date manuscript** — 1a → 2 → 3 → 4a → 2 → 5 → 2 → 6 → 7 (Zotero/Mendeley: 1a already converted it).
`cite_map` never guesses a work: AMBIGUOUS/UNKNOWN/UNPARSED/PAGE-ONLY? block `--apply` until resolved or
explicitly released (`--allow-unknown`, `--allow-unparsed`); a page-only "(s. 21)" becomes a citation of the
work cited just before it and is listed.

**C. Translated article** — the translating is srom-tlumacz's (stage TRANS); the contract is
`references/handoff.md`, the stage gates `references/stages.md`. Here: 1a/1b → 3 → 4a/4b **in the source language**
(4a with `--apply <id>_src.md --renumber`: note labels = printed numbers) → `check.py` → hand over
`<id>_src.md` + refs.json + `<id>_src_front.md` (+ working copy and `build.py --source` proof for the editor): copied
into `srom-tlumacz/work/<id>/src/` with a line in the hand-off log of `STATUS.md`. Back (`handoff.md`, "Back"):
srom-tlumacz makes `<id>_robocza.docx` in `srom-tlumacz/work/<id>/`, the editor edits it there (that Word file is the
master), srom-tlumacz imports it (`docx_in.py`), checks it and logs the delivery with the sha256 of
`<id>_robocza.docx`, `<id>_pl.md`, `<id>_front_pl.md` (Polish title, abstract, keywords: header data for the CSV, not
built), `<id>_refs_tlum.json`, `<id>_pytania_tlum.csv` → here `take_back.py srom-tlumacz/work/<id> <id> --src-dir
srom-produkcja/work/<id> --expect …` (values from the delivery line; copies into `work/<id>/pl/`, compares sha256,
re-imports the Word master, `check.py --pair`) → 2 from `work/<id>/pl/` into `work/<id>/build/<id>_pl.md` (never in
place; a flag goes to the notes sheet and the Word master, with a new delivery) → 6 on that file with both `--refs`, `--pair-src <id>_src.md` and `--queries`
(merges the translator's query rows) → 7. The translator's name is front matter `tlumaczenie:` (not printed; the build report
gives the `translators_struct` value for the master CSV). Never MarkItDown: it loses italics and note markers.

## What the build guarantees (tests: `tests/`)

- every paragraph and every italic/small-caps run carries a **named style** from `config/styles.json`
  (body, headings, quotes, verse, lists, tables, interlinear examples, bibliography, captions); no
  direct formatting, no Word footnote-reference style, no `w:lang`, no hyperlinks, tabs as real tabs
- first citation / short form / *Ibidem* computed by `csl/srom.csl` (kanon §7.2–7.3). *Ibidem* is
  replaced by the short form at build time wherever it would be ambiguous or ungrammatical (inside a
  sentence; next to a literal archival reference in the same or the preceding note); the rest stand
  wherever the layout puts them, also at the top of a page (no check after layout; MB, 01.12.2026)
- forbidden forms (op. cit., tamże, idem…) cannot come out of CSL, and the srom-kanon linter fails the
  build on any in literal notes
- bibliography sections I–VI assembled, empty ones omitted, renumbered, Polish collation, surnames
  (not particles, not institutions) in the small-caps character style
- the build **fails** on: text `normalize.py` would still change (`--draft`/`--proof` only warn), unknown key, marker without note or orphan note, `@key` / `[-@key]`
  citations, missing bibliographic data `[BRAK MIEJSCA/ROKU/WYDAWCY]` (kanon §0; `--draft` for proofs
  only), heading level 3, numbered
  list, image in text, code block outside `::: przyklad`, literal and CSL entries in one bibliography
  section, an unconverted author-date reference to a work in refs.json, any kanon-linter ERROR, any
  DOCX verification failure
- editor comments `<!-- … -->` (PRZYWRÓCIĆ, DO SPRAWDZENIA …) **never** block (`handoff.md`): removed before
  building and listed as a warning in `_report.md`; in the Word working copy they are Word comments, dropped on
  import and listed in `_import.md`. Open items are tracked by whoever wrote them, not by the build
- non-author notes (kanon §7.1: title note, `– przyp. tłum.`, `– przyp. red.`) are **not** Word footnotes:
  a `*` in its character style at the marker, the notes (opening `* `, title note first) in their own style at
  the end of the DOCX, and `scripts/gwiazdki.sh` seats each in the first numbered footnote of its page
  (asterisks per page). They take no footnote number and no Ibidem; verified in the DOCX and after import
- a citation without a page **never** blocks: it is printed without placeholder and listed in the
  query sheet — "cytat bez numeru strony" (to the author) when it is the source of a quotation,
  "odwołanie do całości dzieła" (to the editor) otherwise. The sheet also lists missing ISBNs, long
  titles without a short form, and every `[BRAK …]` with its work.

## Hard rules

- Never invent bibliographic data. A missing field stays missing and produces `[BRAK …]`.
- Never hand-edit the DOCX. Fix the SROM-MD or refs.json and rebuild.
- Style names in `config/styles.json` must equal the template's names exactly; they are defined in
  `indesign/style_spec.json` (house style v3) and set up in InDesign by `srom_style_setup.jsx`.

## Tests

`python3 tests/run_all.py` after any change to the CSL, the Lua filter, config or scripts (and as the
session preflight). `test_pdf.py` needs LibreOffice to generate its PDF; `test_jsx.py` parses as strict
ES3 with acorn if installed (sandbox: `npm i acorn` in `/home/claude/es3`; Mac: `~/.venvs/srom/node`), otherwise with a weaker parser.

## House style in InDesign

`indesign/style_spec.json` (v3, 29.09.2026) is the one definition of the SROM styles: 29 paragraph styles
(24 at the root, most used first — every style the DOCX uses must be there; folder "Numer") and 8 character styles, with vol. 18's own
values (read from the vol. 18 templates in `tests/fixtures/idml/`), the document settings (baseline grid 13.2945 pt, Footnote Options)
and the map old style → new style. `python3 scripts/make_style_setup.py` renders `indesign/srom_style_setup.jsx`
(run on a blank document or a copy of an old one: purges every style, builds the house set, maps text in old
styles to the new ones, reads every value back) and `references/style-sheet.md`, and checks the config against
the spec. `tests/test_jsx.py` checks the spec against the vol. 18 IDMLs; `tools/indesign_check/indesign_check.py`
runs the script in InDesign itself and proves line for line that body and notes do not move. Several pipeline
roles share one style (config maps roles → names). v2 (the renaming script): `indesign/legacy/v2/`.
After layout: `indesign/srom_final_pass.jsx` (Kanon § 3.6: szewc, bękart, wdowa, headings, URL … — report, or fix by
paragraph tracking ±5/±10, one undo step). Clean template: `indesign/SROM_szablon_v3.idml` (open, save as .indt).

## References

- `references/srom-md.md` — SROM-MD format, citation syntax, refs.json field conventions, roles
- `references/handoff.md` — what goes to srom-tlumacz and what comes back; the handoff check
- `references/stages.md` — the stages RIP → TRANS → INJECT → InDesign: input, output, pass/fail of each; the hand-off log
- `references/polish-original.md` — RIP of a Polish original (articles, reviews): verification, language corrections, review header
- `references/style-sheet.md` — the house style: every paragraph/character style, hierarchy and values
- `references/image-tagging.md` — image markers (assets / illustrations / photos) in a fresh InDesign file: spec, marker format, what is checked
- `references/indesign.md` — Word-import preset, template requirements, post-import and Ibidem scripts, first-article verification
- `references/decisions.md` — Kanon rule → implementing file → test; toolchain-only conventions; open items
