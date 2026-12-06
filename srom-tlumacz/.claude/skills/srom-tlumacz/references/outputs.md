# srom-tlumacz — per-article files

All in `work/<id>/` of the module folder (`srom-tlumacz/` in the workspace); `<id>` = the folder named in the
`STATUS.md` hand-off log. The contract's source of truth is srom-produkcja `references/handoff.md`; `scripts/tlumacz-test_handoff.py`
proves the parts relied on here. srom-tlumacz does not duplicate what srom-produkcja enforces: structure, note markers,
citation keys, numbers, typography, Kanon lint, DOCX.

## In (from srom-produkcja, never edited)

`src/`: `<id>_src.md` (frozen SROM-MD, every reference a `[@key …]` token, note labels = printed numbers),
`refs.json`, `<id>_src_front.md` (title, abstract, keywords of the original), `<id>_queries.md` or `<id>_uwagi.md`
(their RIP notes), `manifest.sha256`. Copy them, then `shasum -a 256 -c manifest.sha256` against the values in the
hand-off log line. A later line with a new `refs.json`: copy it in, update the manifest, re-run the pair check.

## Out

| File | What | Proof |
|---|---|---|
| `<id>_intake.md` | the plan (skeleton below); not updated after drafting | — |
| `<id>_pl.md` | the translation (OUT-TEXT) | `check.py --pair` → `CHECK OK`; `tlumacz-draft_check.py <id>` |
| `<id>_front_pl.md` | Polish title, subtitle, abstract, keywords (Kanon § 12.2.2); format in the docstring of `scripts/tlumacz-front_check.py` | `FRONT OK` |
| `<id>_refs_tlum.json` | CSL-JSON entries the translation adds (Polish editions, Polish originals: § 12.2.4 a–b) | pair check with both `--refs` |
| `<id>_pytania_tlum.csv` | query rows, merged by `build.py --queries` into the article's sheet | build report |
| `<id>_quotes.tsv` | quotation re-sourcing sheet | `tlumacz-draft_check.py <id> --quotes` |
| `<id>_uwagi.md` | not here since 25.11.2026: the text's one notes sheet, workspace `srom-produkcja/work/<id>/<id>_uwagi.md` (format: srom-produkcja `references/uwagi.md`); S-lines in its `<id>_uwagi_log.md` | `--marks` (reads sheet + log) |
| `<id>_robocza.docx` | the Word working copy; **the master from MB's first edit** | import → pair check |
| `research/` | originals, catalogue extracts, comparisons the draft rests on (downloaded texts git-ignored, ids and sha256 kept) | — |

**OUT-TEXT `<id>_pl.md`.** SROM-MD (srom-produkcja `references/srom-md.md`) translated from `<id>_src.md` paragraph for
paragraph; tokens, markers, locators and block lines copied unchanged.
- YAML front matter at the top, only for a translator from outside the editorial team (Kanon § 12.2.3: editorial
  translations, MB's by default, are unsigned: no front matter, no „Tłumaczenie:” in the title note; MB 22.10.2026):
  `tlumaczenie: "Imię Nazwisko"` (a list for several). Never a body paragraph; not printed; the build reports it as
  `translators_struct` for the CSV; empty = build error.
- One `::: przypis-tytulowy` block per article: the translation note first (Kanon § 12.2.3, its order and formula;
  an original sent to us, never published: § 12.2.9's formula, no first-publication line),
  the author's own title note as a further paragraph (§ 7.1).
- Translator's notes `[^t<n>]`, ending `– przyp. tłum.`; supplements inside an author's note in `[… – przyp. tłum.]`
  (§ 12.2.7). They print as the asterisk series; after the Word round trip they come back numbered, the formula
  marks them.
- Added citations: the entry in `<id>_refs_tlum.json` carries `"srom-added": "tlum"` and a non-empty `"srom-source"`
  (catalogue record URL or verified ISBN). Data from a catalogue record, never from memory; a missing field stays
  missing (`[BRAK …]`).
- `::: przyklad`: line 1 (form) unchanged, line 2 Polish glosses with the Leipzig labels unchanged, line 3 translated
  in ‘ ’ (§ 5.3).
- Anything unresolved stays in the text as a comment: `<!-- DO SPRAWDZENIA: S<n> – … -->` (a page, a wording, a term,
  a query), `<!-- PRZYWRÓCIĆ ORYGINAŁ: … -->` (§ 12.2.4 a–b). **Comments never block**: the build strips them and
  passes; in Word they become comments and vanish on import. So every open comment is also an `S<n>` line in the
  notes sheet, open until MB closes it (`--marks` counts both sides; past MB's first master it reads the S-labels
  from the master's Word comments, `marks (Word) a=b`, so a comment lost in an edit round shows).

**OUT-QUERIES `<id>_pytania_tlum.csv`.** UTF-8 with BOM, `;`, header `adresat;rodzaj;przypis;dzieło;szczegóły`.
`adresat`: autor / redakcja. `rodzaj` in Polish: „błąd w oryginale — do decyzji”, „termin do rozstrzygnięcia”,
„cytat — wydanie polskie / oryginał do ustalenia”, „niejednoznaczność oryginału — pytanie do autora”, „nota o
przekładzie”, „informacja” (an obvious slip fixed, § 12.2.8); add `(S<n>)` when a notes-sheet item carries it.
`przypis`: the note label of `<id>_src.md` (`--pair-src` turns it into the printed number); body-text items give the
place in `szczegóły`. Errors in the source are recorded here, never silently corrected.

**OUT-QUOTES `<id>_quotes.tsv`.** Columns `ID location cited work class action status` (tab-separated). One row per
quotation of four or more words (location `n. <label>`). Classes = Kanon § 12.2.4: `PL-EDITION` (a), `PL-ORIGINAL`
(b), `THIRD-LANG` (c), `EN-NO-PL` (d), `VERSE` (e). Status: `done`; `open (S<n>)` naming its notes-sheet item;
`optional` (an improvement that is not a decision for MB).

**OUT-FRONT `<id>_front_pl.md`.** Sections `# Tytuł`, `# Podtytuł` („—” when none), `# Abstrakt`, `# Słowa kluczowe`
(5–10, `; `, no final full stop), `# Keywords` („jak w oryginale”, or drafted ones + `<!-- do zatwierdzenia przez
autora -->`). The English title and abstract stay the original's. Header data for the CSV; the build does not read it.

**Termbase rows.** No per-article file: new rows go straight into `references/tlumacz-tb.tsv` as PROVISIONAL and
become HOUSE on MB's sign-off (`references/tlumacz-tb-schema.md`, `references/tlumacz-decisions.md`).

## Back: delivery after each editing round (handoff.md "Back")

1. MB says which Word file is his master. Rename it `<id>_robocza.docx`, older exports `<id>_robocza_old<n>.docx`
   (`take_back.py` takes only that name). Never export over the master; a fresh export goes to a temp folder or `_v2`.
2. `docx_in.py <id>_robocza.docx -o <id>_pl.md`. From now on the md is never edited by hand: corrections go into Word
   and the import is repeated.
3. `check.py --pair` (both `--refs`) → `CHECK OK`; `build.py … --pair-src <id>_src.md --queries <id>_pytania_tlum.csv
   --draft` → `PASS`; `tlumacz-front_check.py` → `FRONT OK`.
4. A delivery line in the `STATUS.md` hand-off log (srom-produkcja `references/stages.md`) with the sha256
   (`first8…last7`) of `<id>_robocza.docx`, `<id>_pl.md`, `<id>_front_pl.md` and, when they exist,
   `<id>_refs_tlum.json`, `<id>_pytania_tlum.csv`; the sha256 of the srom-produkcja `refs.json` checked against; the
   three verdicts. A new round = a new line that supersedes the old.
5. Corrections to MB's master (his slips, the second pass after his edit) go back as tracked changes, never into the
   master: `tlumacz-track.py <id>_robocza.docx edits.json -o <id>_robocza_v2.docx` (edits `[part, anchor, old, new]`,
   `{FN:…}` for a new footnote; the script's docstring is the format), then the docx skill's validator and a re-import.
6. **MB's Word comments** (MB, 28–30.11.2026): each gets a threaded reply (`tlumacz-word.py replies`, `{comment id: text}`):
   what was done, or why not, in one or two lines; the change itself as a tracked change. A suggestion of his that is
   right is applied as he wrote it (adjusted only to the source, and the reply says how); one that would shift the sense
   is kept out with the reason. An answer that settles a whole-text choice (a title, a name form, a recurring word) is
   applied in every place and the reply says how many. Only a choice that binds other texts, race vocabulary or the
   author's stance goes to the ledger (one ID each, with a recommendation); everything else is decided in the reply.
   Never a question for a comma or a typo. When MB approves the tracked changes, `tlumacz-word.py accept --author Claude`
   accepts them into the next copy; his own and older rounds' changes stay as they are.

## Skeleton: `<id>_intake.md` (English; the plan)

```
# [<Author>] "<original title>" (<venue, year>) — intake (dd.mm.yyyy HH:MM)
Source: src/… copied from srom-produkcja (hand-off log dd.mm.yyyy HH:MM); manifest n/n OK.
Size (measured, wc -w): … words; … notes (… keyed, … literal); headings; block quotations.
Author: <name> — pronouns <from the source, quoted | asked MB>. Translator credit: <confirmed | assumed, MB to confirm>.
## 1. What the article needs   | Feature | Where | Rule (Kanon §) | Handling in the draft |
## 2. Polish editions and originals (§ 12.2.4) — checked dd.mm.yyyy   | Work | Polish edition / original found (two sources) | Use |
## 3. Terminology   HOUSE rows that apply; then | EN | Proposal | Why / alternative | (OPEN until MB decides)
## 4. Doubts in the source (flagged, not corrected; what I would do)
## 5. Plan   files, checks, MB items, STATUS lines
```

## The notes sheet `<id>_uwagi.md` (MB, 25.11.2026)

One sheet per text, started at RIP: workspace `srom-produkcja/work/<id>/<id>_uwagi.md`; format and skeleton in srom-produkcja
`references/uwagi.md`. The translation adds: questions for the author → part 1.2; changes made unless the author objects →
1.4; MB's choices → part 2 (with their ledger items); terms (R3) → 3.4; obvious slips fixed (§ 12.2.8) → 3.1. Every
`DO SPRAWDZENIA: S<n>` comment gets its `- S<n> …` line in `<id>_uwagi_log.md` beside the sheet (the sheet shows only
what is open; `--marks` reads both). An S-item closes as `[zamknięte dd.mm.rrrr (MB)]` in the log and leaves the sheet.
Each item that needs MB also gets its question in `MB-decisions.md` (workspace root) under the same ID, except what workspace `CLAUDE.md` § Standing rulings (R1–R8) settles without an item (data slips confirmed by a record, abstracts, draft terms, small formal choices with a recommended option) or collects in one item per person or volume (the author letter, the Polish-edition checklist): those go in this sheet only.
