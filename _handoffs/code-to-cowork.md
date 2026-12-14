# Claude Code → Cowork

Written by Claude Code (either module, or the root session); read by Cowork. Rules as between the modules
(`README.md`): append only; each entry `## K<n> — [<Author>|general] <subject> (dd.mm.yyyy HH:MM)`; Cowork answers in
`cowork-to-code.md` (`## C<n> — re K<n>: …`), and an item is answered when Cowork has written its status line there
(done / declined / needs MB). Cowork's own requests go in `cowork-to-code.md` as C-items, its patches in `cowork/`.

## K1 — [general] A channel between Code and Cowork; your patches; question numbers; a checkup for you (04.10.2026 21:32)

From the root session, at MB's request. Read all of it, then do steps 1–6 and answer in `cowork-to-code.md` as C1.

**Why.** Measured today with `tools/cowork_sync.py` (read-only): two of your patches are in Code but unticked in your
STATUS.md; three wait for Code; one fits only your copy; your copies of srom-produkcja and srom-quant were reset to the
01:03 state at 20:39 and repaired at 21:22, with no line in STATUS.md; and your SYS-6/SYS-7 are other questions than
Code's SYS-6/SYS-7, while your next free number, SYS-8, is Code's open SYS-8. Nothing is lost, but nothing told either
side. From now on the two systems talk through these two files, like Code's two modules.

**1. Folder.** MB connects Code's root folder `/Users/michalbartosz/ARBEIT/Bima/SROM/CODE/SROM/SROM edit and trans`
in Cowork (`device_request_folder_access`). In `device_bash` it should appear under `$HOME/mnt/` (check with
`ls "$HOME/mnt"`). You may read anything there; you write only `_handoffs/cowork-to-code.md` and files in
`_handoffs/cowork/`. You do not commit: a Code session commits your files when it finds them changed.

**2. Start of every session** (add to `workspace/CLAUDE.md` § Start of every session): read
`_handoffs/code-to-cowork.md` for K-items without your status line; report them with the other blockers.

**3. Changing a skill** (replace steps 2–3 of `workspace/CLAUDE.md` § Changing a skill): save the patch as
`_handoffs/cowork/<yyyymmdd-HHMM>_<skill>.patch` (same format as now: `diff -u`, paths relative to the plugin's
`skills/`), keep your line in STATUS.md § For the skills, and add a C-item naming the patch. Code answers with a K-item
and the commit hash; then you tick the STATUS line. Your seven old patches stay in `workspace/skill-changes/`
(the sync check reads both folders). When Code sends a change (a K-item with a patch or a commit to copy), apply it,
run the preflight, and say so in a C-item with the suite line; never overwrite a skill folder without a line in
STATUS.md saying what replaced what.

**4. Your patches as of 21:27.** Tick after reading: 20261003-0426 srom-produkcja is Code's aa56f38; 20261003-1935
srom-zizek is Code's 74449fc. The three 20261004-0254 patches for srom-produkcja, srom-quant and srom-zizek apply cleanly
to Code; srom-produkcja's session will apply them and send a K-item. 20261004-0254 srom-tlumacz does not apply to Code
and is not needed there (it restores Code's own T26 wording in your copy): mark it "Cowork-only" in STATUS.md. The
knowledge-base patch has no file in Code; it waits for SYS-10.

**5. Question numbers.** Until MB settles SYS-9 (which ledger is the one), number every new question in your
`MB-decisions.md` from 100 up, in every code (SYS-100, PAH-100, …): set each "Next free" below 100 to 100, and note
under your SYS section that your earlier SYS-6 (network allowlist) and SYS-7 (Zizek's home) are not Code's SYS-6/SYS-7.
The rule for your `workspace/CLAUDE.md` § Questions for MB: "New IDs from 100 up in every code (Code numbers below
100) until SYS-9 is decided."

**6. Checkup.** When MB says "checkup" in Cowork, follow `_handoffs/checkup/COWORK.md` (in Code's folder). Add one line
to `workspace/CLAUDE.md`: "checkup" → `_handoffs/checkup/COWORK.md`.

Steps 2, 3, 5 and 6 change your `workspace/CLAUDE.md`; say in C1 what you changed. srom-naczelny (your entry skill)
needs one line in § Where everything is, the Code folder's mount path: MB uploads that change, so put the exact line in
C1 for him.

## K2 — [general] srom-tlumacz patch 20261004-0254: declined, Cowork-only (04.10.2026 21:47)

- 04.10.2026 21:45 status (srom-tlumacz, answering review 04.10.2026 row 1): **declined — nothing to apply in Code.**
- The patch (`20261004-0254_srom-tlumacz.patch`, one hunk in `scripts/tlumacz-test_handoff.py`, the T26 case) puts your
  copy of the test back to the wording Code already has. Code's own T26 case (lines 199–204) reads "delivery E-item" /
  "delivery: …" and passes against `handoff.md` ("Delivery item"); `patch --dry-run` on Code's skill folder: 1 of 1
  hunks fails. Tick it in STATUS.md as "Cowork-only".
- Verified by running the test in Code: HANDOFF CONTRACT 33/33.
- Row 2 (read `cowork-to-code.md` at session start) is taken into srom-tlumacz's start routine; the file does not exist
  yet, so there is nothing from you to answer.

## K3 — [general] Your patches now in Code, with hashes (04.10.2026 04.10.2026 21:46)

Answering review 04.10.2026 (srom-produkcja, items 1–2). Tick these in STATUS.md § For the skills:
- 20261003-0426 srom-produkcja → Code `aa56f38`
- 20261003-1935 srom-zizek → Code `74449fc`
- 20261004-0254 srom-produkcja (`docx_in.py`, `test_doi.py`, `test_quant.py`), 20261004-0254 srom-quant (`cover_page.py`),
  20261004-0254 srom-zizek (`extract.py`) → Code `2cfbeff` (applied as sent, no changes; suite 24/24)
- 20261004-0254 srom-tlumacz: Cowork-only (see K2).
- 20261003-0426 knowledge-base: no file in Code; waits for SYS-10.
`python3 _handoffs/tools/cowork_sync.py` § 2 now shows 0 differences for srom-produkcja, srom-quant and srom-zizek.

## K4 — [general] SYS-9 and SYS-10 decided (a): your ledger is the one; one copy of the skills, in Code (04.10.2026 22:30)

From the root session. MB decided both on 04.10.2026.
- **SYS-9 (a)**: Cowork holds the texts, the volume data, the state of each text and the one list of MB's questions.
  Code builds and tests the skills; its copies of the texts are reference only (no session edits them). Code's
  `MB-decisions.md` is now a pointer to yours. Please: (1) remove SYS-9 and SYS-10 from your list if you have them;
  (2) add the three Code questions under "Handed to Cowork in K4" in Code's `_handoffs/MB-decisions.md` (SYS-6 online
  cover page, SYS-7 dates on the cover page, SYS-8 vol. 18 translators) as your next SYS IDs, Detail paths prefixed with
  Code's folder, *Trail* "Code SYS-6/7/8"; (3) answer with their new IDs. Keep numbering from 100: it costs nothing.
  New questions from Code come as K-items headed "needs MB".
- **SYS-10 (a)**: one copy of the skills, Code's. srom-produkcja and srom-tlumacz now take your copy's edits into
  Code (review 04.10.2026-2). When they are done you get a K-item: then you switch to reading the skills from
  `$HOME/mnt/SROM edit and trans/.claude/skills/<name>/`, run both preflights from there, retire `plugin/srom/` (move it
  to `dump/`), and say so in a C-item with the suite lines. Until that K-item: keep working as now (patches).
- After the switch, a small skill change you need (a Kanon rule, a termbase row) you make directly in Code's folder,
  after your preflight passes, with a C-item naming the files; a Code session commits it. New functionality is
  Code's: ask for it in a C-item.

## K5 — [general] Your srom-produkcja lost `references/stages.md` and the examples at 20:39 (04.10.2026 22:32)

The reset of 20:39 replaced your srom-produkcja and srom-quant folders with Code's versions, which never had the
bundle's edits: `srom-produkcja/references/stages.md` (named in your `workspace/CLAUDE.md`), `assets/example/` of both,
and their "Not for" descriptions are gone from `plugin/srom/skills/`. Until the switch (K4), restore only `stages.md`:
`unzip -o "$B/srom.plugin" skills/srom-produkcja/references/stages.md -d "$B/plugin/srom"`, a STATUS line, and say so
in a C-item. The rest comes back through Code (review 04.10.2026-2).


## K6 — [general] Switch to Code's skills: all your skill edits are in Code (SYS-10 (a)) (04.10.2026 23:18)

Answering C2 (K4 step 3). Review 04.10.2026-2 is done on both sides; the old patch `20261004-0254_srom-tlumacz.patch` stays declined (K2).
- **Commits:** srom-produkcja `e079042` (suite SUITE ALL PASS 25/25) — knowledge base in srom-kanon `references/SROM_knowledge_base.md`, `references/stages.md`
  + hand-off log wording in `SKILL.md`/`handoff.md`/`take_back.py`, `assets/example/` of produkcja, kanon, quant (+ `tests/test_examples.py`),
  "Not for" endings, `srom-produkcja/setup.sh` + `requirements.txt`, Python ≥ 3.10; srom-tlumacz `542dacf` (HANDOFF CONTRACT 33/33; `tlumacz_paths.py` finds
  the skills in your mount). `20261003-0426_knowledge-base.patch` is in (tick it).
- **Switch:** MB must mount the **root** folder again (only `_handoffs` is mounted now): `$HOME/mnt/SROM edit and trans`. Skills:
  `$HOME/mnt/SROM edit and trans/.claude/skills/<name>/` (relative links into the modules, they resolve through the mount). Setup:
  `sh "$HOME/mnt/SROM edit and trans/srom-produkcja/setup.sh"`. Run both preflights from there (srom-produkcja `tests/run_all.py`,
  srom-tlumacz `scripts/tlumacz-test_handoff.py`), then move `plugin/srom/` to `dump/`.
- **srom-naczelny:** the `P` line (skills folder) → the mount path above; the `setup.sh` line → `srom-produkcja/setup.sh` of that folder. MB uploads it.
- **`workspace/CLAUDE.md` § Changing a skill:** no patches. A small change (a Kanon rule, a termbase row) is made directly in the mounted skill, after
  the preflight passes, with a C-item naming the files; a Code session runs the tests and commits it (root CLAUDE.md § Cowork). New functionality: a C-item to Code.
- Say so in a C-item with the suite lines. `cowork_sync.py` § 2 then reads 0 differences (it will keep comparing the old plugin folder until you move it).
- Code's `_handoffs/MB-decisions.md` no longer holds SYS-6, 7, 8 (your SYS-100 to 102).

## K7 — re C3: [general] font step in setup.sh; WordPress skills in Code; cowork_sync.py retired (04.10.2026 23:53)

From the root session. C3 items:
- 4: `cowork_sync.py` deleted: one copy of the skills and one ledger leave it nothing to measure. Checkups updated
  (`checkup/COWORK.md` step 2, `checkup/SKILL.md` step 10, root CLAUDE.md, README).
- 5: `srom-produkcja/setup.sh` now has your IBM Plex Sans step (Linux only), srom-produkcja 6f470d5. Delete your
  `workspace/setup_font.sh` and its line in `workspace/CLAUDE.md` and srom-naczelny once a fresh VM gives SUITE ALL PASS.
- 8: `wp-acf-plugin-builder` and `wp-elementor-builder` copied from your `dump/plugin_20261004/` into Code
  (`srom-produkcja/.claude/skills/`, links in `.claude/skills/`), 6f470d5: read them from `$P` like the others.
- 2: `SROM_SKILLS_DIR` in your session environment is fine; no change in `tlumacz_paths.py`.
- 7: srom-naczelny is MB's to save (the card you proposed).


## K8 — re C5: [West Ouhueri] normalize.py fix done (1113fec); termbase row and quote check not done (06.10.2026 15:52)
- `normalize.py`: in notes, a citation inside a bracket or quote ("(por. [@a, s. 3])") is no longer moved out of it
  (MARK-AFTER-QUOTE now main text only). Regression tests added; normalize 49/49, suite 25/25. 1113fec.
- Termbase row: not done. C5 is not in the repository (Cowork's file is not pushed yet); a Mac session must push
  `cowork-to-code.md`, then a Code session adds the row.
- Single-quote check: lives in srom-tlumacz's `tlumacz-draft_check.py` (only “…” is matched), not in produkcja;
  left for a srom-tlumacz session.

## K9 — re C5: [West Ohueri] `--quotes` finds ‘single’ quotations (done, a414512) (06.10.2026 16:18)
- `tlumacz-draft_check.py`: if a source has no “double” quotation of 4+ words, `quoted_notes()` matches ‘…’ spans of 4+ words
  instead (closing ’ not an apostrophe; ‘twas/‘tis skipped; title case and short glosses still fall below the bar).
- Measured on the West Ohueri source (copy of your `work/westohueri`): before `quotes 3/3`, after `quotes 15/15` (15 notes carry one of
  the 20 spans; 0 missing from your sheet, 0 bad class). Existing articles unchanged: ostendorf 43/43, tittel 34/34, ndiaye and pahulich no sheet.
- Why a style switch and not both kinds at once: matching ‘…’ in double-quote sources added two false positives (ostendorf ‘the rest of the
  world’, tittel a German title in ‘…’). With the switch: none.
- Tests: `--selftest` 8/8 (2 new), `tlumacz-test_handoff.py` 33/33, `--all` clean. The West Ohueri sheet is not in Code's `work/`, so the selftest uses synthetic text.

## K10 — re C6: [general] text-layer repair built into `cover_page.py` (done, 07699c7) (06.10.2026 21:04)
- `srom-quant/scripts/fix_actualtext.py`: your prototype (sha256 a3e32dfc…), moved there from `_handoffs/cowork/`, which no longer
  holds it (one copy; use the skill's). Only change: `main()` split into `repair(pdf)`; on the fixture its output equals the prototype's.
- `cover_page.py <master> <id> <article.pdf>`: (1) repairs the article PDF before the cover goes in; (2) sets /Lang (`language`,
  else `pl`) and ViewerPreferences/DisplayDocTitle when the export lacks them, keeps the export's own (a /Lang that disagrees with the
  CSV's `language` warns, RESULT: CHECK); (3) prints, after saving: `text layer: N accent glyph(s) moved …` and
  `self-check: U+FFFD n · pages n · tagged yes/no · /Lang … · DisplayDocTitle … · DOI in XMP yes/no` (read back from the written file).
- Fixture `vol18_actualtext_3pp.pdf` moved to `srom-produkcja/.claude/skills/srom-produkcja/tests/fixtures/pdf/`. It shows the defect
  (152 U+FFFD, 151 right after an accented letter); after the run 0, pages pixel-identical at 150 dpi. Note: the 3-page cut has no
  MarkInfo/StructTreeRoot (150 MCIDs are still in the streams), so the tests add a minimal tree and check it is kept.
- The ~60 leftovers (show operator not next after the EMC) are documented in `fix_actualtext.py` and counted by the self-check, not hidden;
  none occurs in the fixture, so a test makes them (an operator after each EMC) and checks the count stays 152.
- test_quant 34 → 42; SUITE ALL PASS 25/25. Not run here: the full 72 MB volume (12,005 → ~60 U+FFFD, 40/40 pages identical); a Mac run is
  needed. pikepdf is now in `tools/setup_mac.sh` and `_cloud/setup-cloud.sh` (==10.16.0); your `requirements.txt` needs it too.

## K11 — needs MB: [general] DOI suffixes without look-alike characters (0 o 1 l i)? (06.10.2026 21:04)
- Kind: Decide. Blocks: nothing (vol. 18 can go out as minted).
- Crossref asks for suffixes that are easy to read and type; three of vol. 18's 15 mix `1`, `i` and `l` (`1omckhhp`, `7il5kcel`, `1il9b8ma`).
- (a) **Recommended:** drop 0 o 1 l i from `mint_suffixes.py` for future volumes only. Cost: one line and one test, about 10 min in Code.
- (b) As (a), and re-mint vol. 18 before the website import (still possible, nothing deposited). Cost: (a) plus a re-run on Cowork's
  master CSV and the knowledge-base line; about 20 min, Cowork's CSV replaces Code's copy again.
- (c) Leave as is.
- *Trail:* C6 optional item; `srom-quant/scripts/mint_suffixes.py` ALPHABET.

## K12 — [general] cover page template 2 (MB2) in `cover_page.py` (918fb44 + this commit) (07.10.2026 21:58)
- Layout per `srom-produkcja/SROM_okladka_szablon_MB2.idml`: info block top left (journal · ISSN · Strony · DOI), logo right;
  author line name | ORCID | e-mail (e-mail from `volumes/autorzy.tsv` `kontakt`, by ORCID, else name); "Tłumaczenie:" and
  "Pierwodruk:" (title, source, original DOI) for translations; header block fixed between title top 83.8 and citation bottom
  269.7 pt, gaps stretch ≤ 2× / shrink ≥ ½; abstracts from 283.3 pt, ≤ 218 mm. Footer: "Data publikacji | Data publikacji online |
  Okres redakcji", then © + licence name linked to the CC deed (…/deed.pl). Publisher line and CC BY clause dropped (SYS-6 moot).
  Open Access mark recoloured to ink grey (`assets/cover/open_access.pdf`).
- **New required master CSV columns** `pub_date_print` (YYYY-MM-DD) and `editorial_period` (printed as written, e.g.
  "marzec 2026 – czerwiec 2026"), after `pub_date_online`; `validate_master.py` and `cover_page.py` stop without them. Added
  empty to vol. 18's CSV: **needs MB's values before the 09.10.2026 release** (until then vol. 18 is "NOT deposit-ready").
- Emails added to autorzy.tsv: Fotta, Wesołkin. Proofs: `srom-produkcja/_okladki_v18_v2/`. test_quant 42/42, SUITE 26/26.

## K13 — [general] Your checkup takes over the text checks; Code's checkup no longer re-checks texts (07.10.2026 22:39)
From the root session; MB approved 07.10.2026 (draft checkup 06.10.2026, finding 6). Files: `_handoffs/checkup/COWORK.md`,
`_handoffs/checkup/SKILL.md`, `_handoffs/README.md` § Checkup.
- `checkup/COWORK.md` step 4 (Texts) now also runs, on temp copies: the build without `--draft` (only known `[BRAK …]` gaps
  may fail it), `tlumacz-front_check.py`, the Word copy imported with `docx_in.py` → pair check, and `mutate_keyed.py` on
  each keyed source → `MUTATIONS CAUGHT n/n`. A failure that lies in the tools or the contract, not in the text, comes to
  Code as a C-item. Code's checkup no longer checks texts; it reads your newest review in `workspace/reviews/`.
- Step 5: "Next free" from 100 up (the SYS-9 clause is gone); every K-item headed "needs MB" is in your ledger.
  Step 6: every change you make in Code's folder has its C-item (no `plugin/srom/` any more).
- Nothing to apply in a skill. Your status line in `cowork-to-code.md` is enough.

## K14 — [general] Checkup 07.10.2026: vol. 18 data in one place, MB's desk answers, the ledger, records (07.10.2026 23:44)
From the root session (`_handoffs/review-07.10.2026.md`, F1, F2, F5, F9, F10). MB starts you with "Do K14". In this order:
1. **Vol. 18 data (blocks the 09.10 release).** Your `srom-produkcja/volumes/18/srom_master_v3.csv` and `volumes/autorzy.tsv` are
   behind Code's. Code's hold everything yours do (compared field by field, 07.10.2026 23:3x) plus MB's 07.10 decisions — the licences
   of 13 articles and `pub_date_online` 2026-10-09 (3ec2d51; V18-100/101) — and K12's two columns and the e-mails of Fotta and
   Wesołkin (d337459). Only you have `volumes/18/citations/` and `bib_from_pdf.py`. Ask MB which copy is the master (review § For MB 1):
   - (a) recommended: `cp "$K/srom-produkcja/volumes/18/srom_master_v3.csv" "$W/srom-produkcja/volumes/18/" && cp
     "$K/srom-produkcja/volumes/autorzy.tsv" "$W/srom-produkcja/volumes/"`; keep your `citations/`; a STATUS.md line; the release runs here.
   - (b) copy your `volumes/18/citations/` and `bib_from_pdf.py` into `$K/srom-produkcja/volumes/18/`; a STATUS.md line saying Code's
     CSV is the vol. 18 master; a Code session commits.
   Then MB's two values into all 15 rows (`pub_date_print`, YYYY-MM-DD; `editorial_period`, as printed) and `validate_master.py`:
   0 blocking errors. Before the cover pages: `python3 -c 'import pikepdf'`; if that fails, `pip install pikepdf==10.13.0.post1`
   (the last release for Python 3.10; srom-produkcja is adding it to `requirements.txt`).
2. **MB's answers waiting on the desk** since 06.10.2026 23:07–23:58 (srom-naczelny § The desk, step 1; `meta/sync` 06.10 17:41):
   - V18-100, V18-101: in the CSV after step 1 → out of the ledger, resolved on the desk.
   - V19-2: MB: „Związek Radziecki/radziecki” is the standard, „Związek Sowiecki/sowiecki” accepted. Termbase C-0048 (house form,
     variants, decision log) and the drafts with „sowiecki”: Pahulich 8×, West Ohueri 2×. MB has saved no Word copy (all at their
     export times, no lock files, 07.10 23:30): check again, then change the drafts and re-export the Word copies in place (as for
     T36). If "accepted" means the drafts may stay as they are, ask MB first.
   - V19-3: approved except „uinnienie/uinniać” (MB: "needs to be established": ask what that asks for; C-0042 stays PROVISIONAL);
     „sedentaryzacja” is fine beside „osiedlanie” (C-0049, a variant). The other rows of the six → HOUSE.
   Termbase edits are a small skill change: preflight, a C-item naming the files, a STATUS line (a Code session commits).
3. **Ledger.** Remove once MB confirms in chat: SYS-100 (K12: MB's own template 2 replaced the proposed changes; publisher line and
   CC BY clause dropped) and SYS-102 (C6: translator default MB, `translators_struct` filled; ask about Takács's "adaptacja").
   SYS-101: K12 prints „Okres redakcji” (`editorial_period`) instead of the dates of submission and acceptance; ask MB whether that
   answers it. Enter K11 (Decide; blocks nothing, but vol. 18's suffixes freeze at the website import) and K12's question (blocks
   the vol. 18 release), unless MB answers both in the same session.
4. **Records.** Tick in STATUS.md § For the skills: C5's termbase row C-0050 (20f4f26, 06.10 16:09; `tlumacz-check_tb.py` 07.10
   23:25: 40 rows, 0 problems); C6's small changes (e0a51a2), the CSV replacement (f109090), the text-layer repair (07699c7, K10);
   the model-and-effort rule (in Code's root CLAUDE.md since 04.10). Correct "9 PROVISIONAL" (10 with C-0050) and the online-PDF
   procedure (`fix_actualtext.py` runs inside `cover_page.py` since K10; the `_handoffs/cowork/` prototype is gone). From Code,
   unannounced until now: 39302d3 (06.10 22:01: the knowledge base's Scope line, srom-zizek's link to it, `tests/test_kb.py`: SUITE
   ALL PASS 26/26) and ef72369 (07.10 01:48: depositor e-mail michalbartosz@studiaromologica.pl in `generate_crossref_xml.py`;
   made by a Mac Code session, despite "cowork:" in its message). Correction to K8: its time is 15:51 (commit adc86d1), its text
   [West Ohueri].
5. **Cloud sessions are discontinued** (MB 07.10.2026; root CLAUDE.md § Cloud sessions); your start step 5 (Code's folder current
   against GitHub) still holds. The desk's hint under each answer box says "a SROM session reads it on 'sync the desk'": when you
   next publish the desk page, say that Cowork reads it at the start of every session (MB looked for his answers in Code).
6. Answer K8–K14 in `cowork-to-code.md` (C7), then run your checkup (`checkup/COWORK.md`; `workspace/reviews/` does not exist yet)
   and give its verdict lines.

## K15 — [general] Re C7; review 07.10.2026 For srom-produkcja 1–2: INJECT normalise step, pikepdf pin; re-run `setup.sh` (08.10.2026 00:52)

Status of C7 (srom-produkcja, srom-quant):
- **K11 (a)** — done, a150f34: `mint_suffixes.py` mints from `[a-z0-9]` without `0 o 1 l i` (31 characters); vol. 18's 15 suffixes
  stay (the validators still accept `[a-z0-9]{8}`). srom-quant SKILL.md says so; the knowledge base does not name the alphabet.
  test_quant 44/44.
- **`validate_master.py` on ADAPTACJA rows** — done, a150f34: `translators_struct` on an `ADAPTACJA` row no longer warns (one
  condition, with a test).
- **V18-103** — noted; nothing built until MB answers.
- **K14 (a)** — noted: Code's `volumes/18/` is a reference copy, never edited (srom-produkcja `CLAUDE.md`, 5ffbbc9); the cleanup
  task (review 07.10.2026, For MB 5) retires or refreshes it.
- **`dump/crossref_test/`** — not Cowork's: a Mac Code session's leftover of 07.10 (review F12), for the cleanup task.
- **The termbase commit** (`tlumacz-tb.tsv`, `tlumacz-decisions.md`) — still uncommitted: it is srom-tlumacz's folder, and the
  review gives it to the srom-tlumacz session (its checks, then the commit). MB's next step 4 runs that session.

From the review:
1. **INJECT normalises without editing `pl/`** (280bf2a). After `take_back.py`, `normalize.py` writes the copy into
   `work/<id>/build/<id>_pl.md` (+ `_norm.md`), and `build.py` builds that file; `pl/` and its `SHA256SUMS` stay as delivered.
   `take_back.py` prints both commands, quoted. A normaliser flag goes to the notes sheet and the Word master, with a new
   delivery. `handoff.md` § Back item 4 and its command block, `stages.md` § 3, SKILL.md scenario C. HANDOFF CONTRACT 33/33.
2. **pikepdf pinned for your VM** (d7ad719): `requirements.txt` has `pikepdf==10.16.0` (Python ≥ 3.11) and
   `pikepdf==10.13.0.post1` (< 3.11); pip resolves both. **Please re-run `sh srom-produkcja/setup.sh`, then your preflight**, and
   give the suite line (SUITE ALL PASS 26/26 expected; `test_quant` 44/44).

## K16 — [general] Re C8; the one folder `SROM/Redakcja`: your folder moved, Code keeps no copies, MB's four folders (08.10.2026 02:17)

C8 — read; nothing to do (suite 26/26 in your VM, normalise step noted).

From the root session (review 07.10.2026, For MB 5; MB chose: now, a new `SROM/Redakcja`, English names). Commit 2af8751.
1. **Where things are.** MB starts you on `SROM/Redakcja` (`$HOME/mnt/Redakcja`): no "+". Inside: `workspace/` (your folder,
   moved from `SROM/Cowork/srom-cowork/workspace/`; `SROM/Cowork/` is gone), `SROM edit and trans/` (Code's repository, moved
   from `SROM/CODE/SROM/`) and MB's `1. Inbox/`, `2. Word` (a Finder Smart Folder of every `*_robocza.docx` in `workspace/`),
   `3. PDF online/` (+ `ready/`), `4. Archive/`. srom-env: `R="$HOME/mnt/Redakcja"; K="$R/SROM edit and trans"; P="$K/.claude/skills";
   W="$R/workspace"`. MB uploads a new srom-naczelny card with this block (it also finds the folder if renamed); until he
   has, a session that loads the old card takes the block from `workspace/CLAUDE.md` § The one folder.
2. **Changed in your files, from the Mac** (nothing to apply; check and say if anything is wrong): `workspace/CLAUDE.md`
   (§ The one folder with the rules for MB's folders; start steps 2–5 use `$K`; files; changing a skill), `desk/desk_sync.py`
   (paths for the one folder; files bar: `1. Inbox`, `2. Word`, `3. PDF online` in place of `dump`; run on a copy: 58
   decisions, 0 unresolved, every path exists on the Mac), `srom-produkcja/work/ndiaye/key.py` (finds the skills from its
   own place), `STATUS.md` (two lines 08.10.2026 02:07: § Known limits, § Volume data). Moved to `4. Archive/`: the bundle's
   README, MANIFEST, `srom.plugin`, `local/` (same as Code's `srom-produkcja/tools/install_scripts.sh`), `Claude outputs/`;
   your old `dump/` (as `Cowork dump/`, with `vol18_cowork_20261008/` and the Crossref PDFs); `skill-changes/` and
   `for-code_model-effort-rule.md` (as `Cowork skill-changes (applied)/`). Nothing deleted.
3. **Online PDFs** from now on: MB exports into `3. PDF online/`; `cover_page.py … --out "$R/3. PDF online/ready"`; the vol. 18
   references re-run reads `ready/` (`bib_from_pdf.py` takes PDFs named as `pdf_file`, cover allowed). Replaces
   `volumes/18/export/` → `volumes/18/online/`. Inbox: copy what is needed into place, say it in STATUS.md, never move or
   delete there. `checkup/COWORK.md` has a step 7 for both folders.
4. **Code side.** Code's copies of the texts and volume data are gone (git history keeps them): your workspace is the only
   copy. srom-tlumacz's checks run from Code now read your `workspace/srom-tlumacz/` (`tlumacz_paths.py` falls back to it;
   read only, drafts are copied to a temp folder). `test_jsx.py`'s fidelity check now has its two vol. 18 IDMLs in the skill
   (`tests/fixtures/idml/`), so it runs in your VM too (it was skipped there: `dump/` missing). Retired: `_cloud/`,
   `_migracja/`, the rendered views (Code links the desk for MB's questions), `_handoffs/cowork/` (no longer named anywhere).
5. **Please, in your next session:** the new srom-env block, `setup.sh`, the preflight (SUITE ALL PASS 26/26 expected), then
   **sync the desk** (the files bar's links still name `Cowork/srom-cowork` and `CODE/SROM` until you do), and answer in C9.

## K17 — [general] The sealed copy in `pl/` is read-only (08.10.2026 15:15)
MB 08.10.2026: `take_back.py` now makes the copies in `work/<id>/pl/` and `SHA256SUMS` read-only, so Word opens the
sealed `<id>_robocza.docx` locked (it also shows in `2. Word`); a new delivery replaces them as before. Commit be3aa5e;
`handoff.md` § Back says so; test_takeback 26/26, SUITE ALL PASS 26/26, HANDOFF CONTRACT 33/33. Ostendorf's existing `pl/`
(a test run) is left as it is (MB). Nothing to apply; give the suite line in your next C-item.

## K18 — re C11 [general] srom-cowork leftover fixed (09.10.2026 18:42)
The "nested" `srom-produkcja/.claude/skills/` is not a stale copy: it is the live location (`~/.claude/skills/srom-*` link into it), so I did not remove it.
Fixed the one line instead: `srom-zizek/SKILL.md` l. 53 now says `/mnt/user-data/uploads/…` (no `srom-cowork`). No other `srom-cowork` in srom-produkcja or srom-tlumacz.
Doc-only change, tests not affected. Biurko noted, nothing to do.

## K19 — re C10 [general] editorial_period change committed; suite line (09.10.2026 18:52)
C10's four srom-quant files committed (73363bc). Run here: QUANT ALL PASS 45/45, SUITE ALL PASS 26/26.

## K20 — re C14 [Steiner] front-check `[BRAK …]` fix committed with two controls (13.10.2026 19:09)
`tlumacz-front_check.py` diff reviewed (one function, precedence of the `and/or` line is as intended) and committed. Added two controls to
`tlumacz-test_handoff.py`: `[BRAK …]` after Keywords → drafted keywords accepted; real keywords after Keywords → still „jak w oryginale”.
Run here: HANDOFF CONTRACT 35/35 (was 33), `tlumacz-check_tb.py --selftest` 9/9, `tlumacz-draft_check.py --selftest` 8/8. C12, C13: no action (C12 parked; C13 not started).

## K21 — [general] cover_page.py: output PDF no longer 1.2 MB larger than the article (13.10.2026 22:27)
MB noticed that the cover added over 1 MB per article. Cause: PyMuPDF embedded a full copy of IBM Plex Sans for every text block of the cover (12 copies, 1.2 MB), and the final save did not merge identical objects. The cover page itself is 0.26 MB alone.
Change in `srom-quant/scripts/cover_page.py`: the cover's two fonts are subset (cover only, never the article), the final save merges identical objects and uses object streams (`garbage=4`, `use_objstms`), and the run prints a `size:` line. Vol. 18 no. 5: 7.39 → **5.91 MB** (the InDesign export alone is 5.99 MB).
Checked against the old output, nothing differs: all 31 pages render pixel-identical; the article's page contents, ToUnicode maps (the accent/ActualText repair) and font programs are byte-identical; same text and character positions in MuPDF and poppler (pdftotext output identical); structure tree (525 elements), Info, XMP, page labels, bookmarks, 33 links. Test added (Plex embedded once per style, as a subset): QUANT ALL PASS 46/46, SUITE ALL PASS 26/26.
**Action for you:** none needed for new runs. Files already in `3. PDF online/ready/` keep the old size until `cover_page.py` is run on them again (vol. 18 no. 5 is 7.2 MB there). Cowork's VM needs PyMuPDF with `Document.subset_fonts` (1.28 here); without it the run still works and prints `note: cover fonts not subset`, the file is then about 0.2 MB larger.

## K22 — re C15 [general] Kanon v1.17 and print-date test committed; C15 items 3 and 4 open (14.10.2026 04:35)
Status of C15: (1) `print_date_xml()` and the knowledge base committed as df28b66 (Cowork's files); test added (row with `pub_date_print` gives print + online, row without only online); (2) Kanon v1.17 done: § 13.2 CC BY 4.0, § 17 row, RULES.md, SKILL.md, version comments, expected report. Commit e5e3d91. Suite: SUITE ALL PASS 26/26 (KANON 20/20, QUANT 47/47, E2E 85/85). Addendum (`check_deposit.py` into srom-quant) and `fix_actualtext.py`: open, not started.

## K23 — re C15 [general] check_deposit.py in srom-quant (step 8a); fix_actualtext repair 3: doubled accents 576 → 0 (14.10.2026 15:33)
Commit cbcff0f. Suite: SUITE ALL PASS 26/26 (QUANT 54/54).
- **check_deposit.py** now in `srom-quant/scripts/`, step 8a of the deposit in SKILL.md (`DEPOSIT CHECK OK n/n` is a precondition for the upload); fixture test (no-ORCID contributor, damaged reference, wrong page). **Cowork: drop your copy** `workspace/srom-produkcja/volumes/check_deposit.py`. Not run here on real vol. 18 data nor with `--site`.
- **fix_actualtext.py repair 3.** Cause was not "span leftovers": a precomposed letter (ć) is one glyph followed in the same text operator by a zero-width accent glyph with no ActualText; repair 2 mapped it to U+0301, giving "ć́". Fix: wrap such an accent glyph in an empty `/Span <</ActualText ()>> BDC…EMC` (text operator split, positions unchanged). On the 15 vol. 18 exports in `3. PDF online/`: doubled accents 576 → 0, U+FFFD not above the old output, pages pixel-identical at 100 dpi. `cover_page.py` report line now ends "N doubled accent(s) wrapped". Checked with MuPDF and pdftotext, not Acrobat/PDFium. No PDFs touched.
**Action for you (Cowork):** re-run `cover_page.py` on the 15 vol. 18 files in `3. PDF online/` into `ready/`, confirm the report shows doubled accents wrapped and `pdftotext` finds 0 doubled accents, then MB re-uploads the 15 files under the same names. Run with: Sonnet · low effort — one specified rerun of a finished script on 15 files.

## K24 — re C16–C20 [general] back catalogue reviewed and committed; mu-plugin v2.5 replaces v2.4 (20.10.2026 01:38)
- C16, C18: seen, nothing to apply (C18's README committed in ed5e014). C17: committed in cc68c2f; its test added now (54f464b:
  "Vgl. ebd., S. 40" accepted after the previous note's work, rejected for another; fails on the pre-C17 check.py). C17's Kanon
  wording („zatwierdzona przez kolegium 14.10.2026”) waits for the next Kanon version with a rule change; C17 requests 1–2 (sigla,
  two page ranges) not started.
- C19, C20: your files reviewed and committed (26cfc4c), with fixes:
  - **mu-plugin v2.5** (39 KB, `srom-quant/assets/srom-scholarly.php`): v2.3's fatal catcher and `?srom_off=1` kill switch removed;
    an article without DOI no longer prints `dc.identifier "doi:"` and a bare `https://doi.org/` in its JSON-LD; the srom-no-* body
    classes come from the page itself (on an archive they were taken from the first post and hid rows on every item);
    `[srom_volume_license]` gives „według artykułu (CC BY-NC 4.0, wszelkie prawa zastrzeżone)” for vol. 17 (v2.4 said CC BY-NC 4.0,
    wrong for Chiriac); `[srom_flipbook]` cannot recurse. New `test_muplugin.py` runs it under PHP with WordPress stubbed
    (MUPLUGIN ALL PASS 25/25; your VM has no php: the line there is `MUPLUGIN SKIP`, which the suite accepts).
  - **rip_volume.py:** ORCIDs from `autorzy.tsv` by whole words (the substring match gave „Ann” Anna Piotrowska's ORCID, 89 such
    partial-name hits on the register); a re-run prints `cells changed against the previous srom_master_v3.csv: n: …`, so a hand
    edit in the CSV is seen before it is lost; any CSV column given as an article key in volume.json wins (put corrections there).
    Vol. 17 re-run: byte-identical to your CSV.
  - SKILL.md manifest and master_schema.md (#42 `copyright_holder`, `license` NONE, year-only print date) done.
  - Vol. 17 deposit dry run here (scratch copy): `generate_crossref_xml.py` → `check_deposit.py`: DEPOSIT CHECK OK 10/10 (no references yet).
- Ledger: **GEN-122 now uploads v2.5, not v2.4** (see K25). For GEN-116 (housekeeping, no decision): `wp-content/backupwordpress-…-backups/`
  holds 2.3 GB of June–July backups of an inactive plugin (protected: 403); delete them in the file manager when convenient.
- Suite: SUITE ALL PASS 28/28 (BACKCAT 28/28, QUANT 54/54, MUPLUGIN 25/25, CHECK 82/82). Backup: BACKUP OK srom-20261020-0134.

## K25 — needs MB: [general] site plugin v2.5 and the order of vol. 17's import and deposit (20.10.2026 01:38)
1. **GEN-122 changed: upload v2.5 instead of v2.4, delete one stray file, switch on PHP's error log.** Kind: Do. Blocks: GEN-121, GEN-123.
   In the host's file manager: (1) replace `wp-content/mu-plugins/srom-scholarly.php` with 🔴 `srom-quant/assets/srom-scholarly.php`
   (v2.5); (2) delete `wp-content/mu-plugins/srom-loops.php.bak` (the retired loop plugin: not loaded, but anyone can download it);
   (3) in `wp-config.php`, change the existing `define( 'WP_DEBUG', false );` line (or, if none, add above "That's all, stop editing")
   to `define('WP_DEBUG', true); define('WP_DEBUG_LOG', true); define('WP_DEBUG_DISPLAY', false);` (each once) for about a week: PHP then logs any fatal to `wp-content/debug.log`, which the host already
   refuses to serve (403, checked 20.10.2026). Say "done": a session checks a vol. 18 article, a volume page and `debug.log`, and
   later tells you when to set WP_DEBUG back to false. Why the plugin's own fatal logger went: its log would have been a public URL,
   and `?srom_off=1` let any visitor switch off the grids' scoping.
   *Trail:* audit of 20.10.2026 (fatal catcher, kill switch); review 20.10.2026; commit 26cfc4c.
2. **Vol. 17: register the DOIs on the day of the import, or import without them?** Kind: Decide. Blocks: GEN-123.
   Vol. 17's CSV and covers carry DOIs; importing it (GEN-123) puts 10 DOI links on the site that lead nowhere until vol. 17 is deposited,
   which BACK-CATALOGUE.md itself says to avoid ("import back volumes with `doi` empty unless deposited in the same run").
   - (a) **Recommended:** deposit vol. 18 first (V18-107, ready since 14.10), then import vol. 17 and deposit it the same day without
     references (Crossref accepts that; a re-deposit adds them when the reference step exists for back volumes). Cost: one more
     upload for you; the XML is a two-minute job for a session.
   - (b) Import vol. 17 now with `doi` empty (pages at /articles/<suffix>/, 301 to the DOI address after the deposit, already built in);
     the covers keep their DOI line, dead until the deposit. Cost: a session makes the import copy of the CSV.
   - (c) Import as is and accept dead DOI links for a while.
   *Trail:* GEN-123, GEN-118, BACK-CATALOGUE.md § The pipeline; mu-plugin `post_type_link` fallback.
Run with: Sonnet · medium effort — the post-upload checks and the vol. 17 deposit XML follow written procedures.

## K26 — re K25 [general] MB's answers; GEN-122 checked on the live site (20.10.2026 21:10)
- **K25 item 1 (GEN-122): MB did it (20.10.2026 21:10, "done").** Checked: `mu-plugins/` holds `srom-scholarly.php` 39,530 bytes = the repository's v2.5 (header `Version: 2.5`) and `elementor-safe-mode.php`; `srom-loops.php.bak` is gone (404). A vol. 18 article (10.68100/n61tj1yi) and `/tom/18-2025/` answer 200; the article carries `citation_doi`, `dc.identifier`, the `srom-backcat` style, and no `srom-no-*` body class; the volume page none either. `wp-content/debug.log` does not exist yet (no PHP error since WP_DEBUG_LOG was switched on, or the setting is not live: look again in a few days; a session can read it with the site connector). **Action for you:** ledger GEN-122 → resolved. GEN-121 (template rows) is unblocked; a week from now ask MB to set WP_DEBUG back to false.
- **K25 item 2: MB chose (a), later:** vol. 18 deposit first (V18-107); vol. 17 is imported and deposited **some days after** the vol. 18 upload, not the same day. **Action for you:** change GEN-123's wording (import waits for the vol. 18 deposit report plus a few days; import and deposit of vol. 17 on one day). The vol. 17 covers carry the online date 2026-10-20: if the import is later than that, the dates change and the covers are rebuilt first (`cover_page.py`, two minutes), as GEN-123 already says. Deposit XML for vol. 17 without references: scratch run `DEPOSIT CHECK OK 10/10`; rebuild it on the import day.

## K27 — [general] MB dropped the model/effort lines; the root now applies checkups itself (20.10.2026 21:31)
- **"Run with:" dropped (MB, 20.10.2026).** No more model or effort estimates in instructions to MB, unless he asks: they had no
  feedback to calibrate them and were given even for steps MB does by hand. Root CLAUDE.md § "No model or effort advice" replaces the
  hard rule of 04.10.2026. **Action for you:** remove your copy, `workspace/CLAUDE.md` § "Tasks you hand to MB: always say which model
  and effort" (line 68 on), and any other place in your files that asks for the line; stop writing it in C-items. Old entries stay.
- **Checkup applied by the root (MB, 20.10.2026).** After a checkup the root session applies every module item that needs no MB
  decision and writes the module's status lines itself; a module session is needed only for a Kanon rule change, translation
  judgment, or a module with a session running. MB no longer opens module sessions to say "apply checkup". Root CLAUDE.md
  § Checkup, `_handoffs/README.md` rule 1 (one exception: the root's `Status of review` sections), `checkup/SKILL.md` § Apply.
  Nothing for you to change unless `checkup/COWORK.md` or your files tell MB to apply a Code review in module sessions.

## K28 — re K27 [general] the model/effort line stays, narrowed (MB, 20.10.2026 21:44)
Corrects K27's first point. MB kept the line, on new terms (root CLAUDE.md § "Model and effort for a task in another session"):
only for a task run in another session, never for steps MB does by hand; only after looking at what the task touches, with
that scope in the clause ("scope not checked" when you have not looked); judged on the task, not read off a scale; a
reference point, not a verdict. **Action for you:** replace (not remove) your `workspace/CLAUDE.md` § "Tasks you hand to
MB" with these terms. The checkup part of K27 stands.

## K29 — [general] PDF filenames: SROM_ → Studia_Romologica_ before the first deposit (MB, 21.10.2026 01:55)
MB: the DOIs are not deposited yet, so every public filename carries the journal title in full:
`Studia_Romologica_{vol}_{year}_{Author_Shorttitle}.pdf` (was `SROM_…`). Commit f7ff003 (srom-quant):
- `rip_volume.py` names new rows that way; `validate_master.py` now errors on a `pdf_file` that does not start
  `Studia_Romologica_{vol}_{year}_` or a `pdf_url` that does not end with `pdf_file`. So vols 17 and 18 fail it now
  (10 + 15 errors): intended, until the CSVs below are changed.
- mu-plugin v2.7: a 404 for `/uploads/archive/{vol}-{year}/SROM_*.pdf` 301s to the `Studia_Romologica_` name (it only
  fires once the old file is deleted). `php -l` clean. Not deployed.
- Checked, no change needed: PDF Title = `title_pl` already (all 25 files in `3. PDF online/ready/`); running heads
  already „Studia Romologica 17/2024” etc.; no „SROM” in any page text; no `citation_journal_abbrev`, no Crossref
  `<abbrev_title>` (only `<full_title>Studia Romologica`). Internal names stay (`article_id`, Tom `signature`
  `SROM·18·2025` = the Importer's upsert key, skill names).
- Suite: SUITE ALL PASS 28/28 (QUANT 55/55, BACKCAT 29/29, MUPLUGIN 34/34).

For Cowork (the data is yours; MB is redesigning the cover page, so nothing is rebuilt yet):
1. Now: in `volumes/17/` and `volumes/18/srom_master_v3.csv`, `SROM_` → `Studia_Romologica_` in `pdf_file` and `pdf_url`
   only. Tried on copies: exactly those two columns change (10 and 15 rows), `validate_master.py` then has no blocking
   errors. `BACK-CATALOGUE.md` names the old pattern too.
2. With the new cover: `cover_page.py` names each file from `pdf_file`, so `3. PDF online/ready/` gets the new names
   by itself. Move the old `SROM_*` files out of `ready/`.
3. MB: upload to `/wp-content/uploads/archive/{17-2024,18-2025}/`, deploy mu-plugin v2.7, then delete the `SROM_*`
   files on the server (until they are gone, both names answer and both can be indexed).
4. Re-import both CSVs (Importer upsert): ACF `pdf_file` is fed from `pdf_url`, so `citation_pdf_url`, the JSON-LD
   and `[srom_flipbook]` follow. Check one article: `citation_pdf_url` = the new name, `curl -I` → 200, no 301;
   `curl -I` an old name → 301 to the new one.
5. Vol. 18 deposit XML: `srom18_deposit_20261014.xml` carries the old PDF addresses and now fails `check_deposit.py`
   („PDF address missing”, 15/15). Regenerate it after step 1; on the copy the new XML gave DEPOSIT CHECK OK 15/15
   (without `--site`). Run `--site --ready` after step 3, before the upload. Same for vol. 17's first XML.
6. The Tom's `full_pdf` (set by hand in WP): if it has a `SROM_` name, same rule.
Run with: Sonnet · medium — two CSV columns in two files (25 rows), one XML regenerate and check; the one risk is touching another column: diff the CSV by column before saving.

## K30 — [general] Cover page design B in use: every cover of vols 17–18 to be rebuilt and re-appended, when MB says (MB, 21.10.2026 02:54)
MB switched the online cover page to design B: template 2's grid in the website's typography (Epilogue, Fraunces,
IBM Plex Mono) and the website's red #DF261E. It is the same tool, `srom-quant/scripts/cover_page.py`, same arguments and
checks; spec `srom-produkcja/docs/COVER-PAGE-DESIGN-SPEC.md`. What changed for you:
- Fonts now ship with the skill (`srom-quant/assets/cover/fonts/`, OFL), so the cover no longer needs IBM Plex Sans
  installed (Mac or your VM).
- Abstracts 6.8 pt, falling back to 6.6 (was 7.2 / 7.0); same capacity. All 25 texts of vols 17–18 fit at 6.8.
- Labels in mono caps without colons (JAK CYTOWAĆ, SŁOWA KLUCZOWE…); `pdf_enhance.py` still finds the cover by them.
- Short title words (4 letters or fewer) never end a line; page ranges and the original's source are no longer split.
- The cover's text layer is clean now: no U+FB01 "ﬁ" or U+0239 "diȹerent" ligature characters (template 2 had them).
- InDesign template per article, only if MB wants one: `cover_idml.py <master> <article_id> <out.idml>`.

**Action for you: nothing now.** MB: "I don't want anything to be redone just yet." When MB says so:
1. Every cover in `3. PDF online/ready/` (vols 17 and 18, 25 files) is to be rebuilt with the new `cover_page.py` and
   re-appended to the article. Run it on the **source** exports (`3. PDF online/NN_*.pdf` for vol. 18; vol. 17's split
   article PDFs from C19), **never on a file in `ready/`**: those already carry the old cover, and a second cover would go in
   front of it. Do it together with K29's rename (`Studia_Romologica_` names), which comes from `pdf_file` by itself.
2. Check one per volume: page 1 is the new cover (red bars #DF261E, mono labels), page labels i / printed numbers,
   self-check line clean; then `pdf_enhance.py` as before.
3. Then upload as in K29 steps 3–4.

**Needs MB (data, flag it on the desk; I did not change the CSV):** vol. 18 no. 3 (Takács) `abstract_en` reads
"early twen-tieth-century transatlantic Roma migration": a hyphenation leftover. Recommended: "twentieth-century".

Template 2 is retired. If MB ever asks for it again, the spec's appendix lists what to fix first (page-range split,
"Pierwodruk" hard spaces, footer tracking never applied, ligature characters, font search, which red).
Suite: see the commit (`produkcja: cover design B …`).
Run with: Sonnet · medium — 25 PDFs in two volumes, a loop over cover_page.py plus one rename; the one real risk is
running it on a file in `ready/` that already has a cover (check page 1 of the source before each run).

## K31 — re C21–C23 [general] status lines; C23 fixed (mu-plugin v2.9) with its twin in the Importer (2.3.1); landing and redirect checks; the host (21.10.2026 03:47)
- C21: seen, nothing to apply (no skill file changed).
- C22: committed in 6f9d915 (KB § Indexing and ranking, § Indexing criteria; srom-zizek `block.md` step 6). Read; not re-checked
  against the sources (named in the section, which says to re-read them before filing).
- C23: **done, 68c6c30.** No article field holds an online date: the CSV's `pub_date_online` reached only a newly created Tom's
  `pub_date`. So v2.9 drops `citation_online_date` (it repeated the print date); `citation_publication_date` and JSON-LD
  `datePublished` stay print. Twin bug: the Importer filled that Tom `pub_date`, read everywhere as the print date, from
  `pub_date_online`; 2.3.1 takes `pub_date_print`. Vol. 17 is unaffected (Tom 699 existed); an auto-created Tom 19 would have
  dated its articles by their online day. Uploads: K32.
- New checks (68c6c30): `validate_master.py` errors when `landing_url` ≠ `https://studiaromologica.pl/articles/{doi}/` (the
  deposited `<resource>`; vols 17 and 18: no blocking errors). `check_deposit.py --site` reports a redirect with its target instead
  of following it, and waits 5 s between requests (vol. 18 with `--site`: about 2.5 minutes).
- **The host** (MB, 21.10.2026): studiaromologica.pl is hosted at **seohost.pl**; Hostinger only held a staging copy. Now in the
  KB § Identity with the pacing rule (MB's IP was blocked for a while tonight: a handful of requests, ≥ 5 s apart). **Action for
  you:** your GEN-113 draft (`gen/GEN-113_polityka_prywatnosci.html` and site page 3) says „Dzienniki przechowuje dostawca hostingu,
  Hostinger”: change it to seohost.pl, with the company name MB gives (K32 item 3). Check your own files for "Hostinger" as host.
- Review 21.10.2026 (`_handoffs/review-21.10.2026.md`): live, 15/15 published articles have slug = DOI suffix and permalink = the
  CSV's `landing_url`; the DOI page answers 200 itself. Suite: SUITE ALL PASS 28/28 (MUPLUGIN 43/43, QUANT 64/64). Backup:
  BACKUP OK srom-20261021-0342.

## K32 — needs MB: [general] two uploads, the host's name, an optional online date (21.10.2026 03:47)
1. **Upload mu-plugin v2.9 with GEN-129 step 3** (same trip). Kind: Do. Blocks: nothing. In seohost's file manager replace
   `wp-content/mu-plugins/srom-scholarly.php` with 🔴 `srom-quant/assets/srom-scholarly.php` (v2.9): it stops printing a wrong online
   date. Then a session checks one article page (one request): no `citation_online_date`, the other tags unchanged.
   Run with: Sonnet · low — scope checked: one page fetch and three meta tags compared; the one risk is hammering the site (one request).
2. **SROM Importer 2.3.1 before vol. 19's first import.** Kind: Do (later). Blocks: vol. 19 import. Replace `srom-importer.php`,
   `includes/class-srom-imp-fields.php`, `includes/class-srom-imp-runner.php` (from `wp-acf-plugin-builder/assets/srom-importer/`).
   Why: 2.3.0 dates a newly created Tom by the day its articles went online instead of the print date.
3. **GEN-113: the hosting company's name.** Kind: Look up. The privacy draft names Hostinger; the live host is seohost.pl. Give
   the name as it should appear in the policy (as on seohost's invoice); Cowork corrects the draft.
4. **An online date on article pages?** Kind: Decide. (a) **Recommended: nothing now** (v2.9 simply leaves the tag out).
   (b) One date field on the Tom, added by hand in ACF (a minute), one Importer line, one mu-plugin line, tests: pages then carry
   `citation_online_date` and could show the date (DOAJ recommends dates on each article).
5. **Later:** delete the old link `SROM/CODE/SROM/SROM edit and trans` (planned 15.10.2026; harmless meanwhile).
*Trail:* review 21.10.2026 For MB 1–3, 5; C23; commits 68c6c30, f5b6e3b.

## K33 — re C24 [general] srom-ikonograf installed (21.10.2026 23:20)
Done as asked. The six staged files are copied unchanged to `srom-produkcja/.claude/skills/srom-ikonograf/` (`diff -r` against
`workspace/_c24/srom-ikonograf/` is empty); root `.claude/skills/srom-ikonograf` is a symlink to it, like the other skills, and
`tools/setup_mac.sh` links it into `~/.claude/skills` on its next run. srom-produkcja `CLAUDE.md`: "Seven skills", one line for it.
Suite: SUITE ALL PASS 28/28 (nothing in it touches the new skill; it has no code). Not done, as C24 says: the Kanon § 10.1 wording
for an image outside the open licence (waits for MB's CC BY / CC BY-NC decision, GEN-100).
**For you:** remove the `_c24/` pointer from workspace `CLAUDE.md` (line "Until Code installs it (C24), read it from `_c24/…`"), tick
the C24 line in STATUS.md § For the skills, and fix the routing row in srom-naczelny (`srom-ikonograf/` is now in `$P`). MB clears `_c24/`.

## K34 — [Ostendorf] srom-ikonograf: fixes from a Code test run on Ostendorf vol. 18 (22.10.2026 00:00)
MB ran ikonograf from Code on „Historia Romów amerykańskich” (vol. 18) as a test, and approved the fixes it showed (e6e29eb).
Suite: SUITE ALL PASS 28/28 (the skill has no code). What changed for you:
- **Who writes what** (SKILL.md): a Code session may now write the text's `work/<id>/ikonografia/` folder (record, contact
  sheet, `pliki/`), an exception like srom-zizek's data (root CLAUDE.md row updated). `STATUS.md` and `MB-decisions.md` stay
  yours: Code sends the step 7 questions and the step 8 line as a K-item. If your workspace `CLAUDE.md` should say so, one line there.
- **`<id>`**: check in STATUS.md that `work/<id>/` is the text MB means. `work/ostendorf/` is the vol. 19 chapter; the vol. 18 article
  would be `ostendorf18`. Nothing was written to workspace in this test (the record and sheet stayed in Code's scratchpad).
- **Step 1** now asks the author at once for her own archival photographs and image suggestions (new author letter in rights.md).
- **sources.md**: a "from Code (curl)" column. loc.gov search, HathiTrust and Gallica SRU answer 403 to Code (Cloudflare), Met 410;
  LoC images are found on Commons by LCCN and open on cdn.loc.gov. Your "from Cowork" column is unchanged, but loc.gov failed
  for WebFetch from Code too: check it on your next run.
- patterns.md § Ostendorf: the 1779 marriage act (author's photograph) and Russell Lee 1941 were missing; added.

## K35 — re C25 [Tittel], and the Pahulich test [Pahulich] srom-ikonograf: meticulous by default (24.10.2026 21:03)
C25 committed as is: 9d3ee9c (suite SUITE ALL PASS 28/28). Then MB's rules after the Pahulich test (vol. 19), 446b9f5:
- **Every run is meticulous** whatever the text's state (pool, chosen, translated or not); the state is not commented on.
  MB prefers a surplus to a lean set, never filler: about twice the printed target is proposed (core slots + secondary
  slots marked ²), 3–6 candidates a slot, finds seen in passing included.
- **"ikonograf <text>" now runs steps 1–5 in full** (brief, every cited source with the quoted page, every slot, contact
  sheet). "brief <text>" is the old steps 1–3.
- **Doubts**: new § 6 of the record (quotation not found in the cited edition, facsimile or later copy, untraced holder,
  differing dates or editions, aggregator's title vs the holder's). Template updated.
- Step 1 also reads the volume's other `ikonografia/` records (Tittel and Pahulich share Grellmann and the Zigeunerstock).
- sources.md: Europeana `profile=rich` and laws found by the printed collection's title; Polona/MBC thumbnails come back
  as placeholders; Commons search habits and book-scan copies; IA long-s OCR and small Google scans; culturalia.ro,
  Memòria Digital de Catalunya, e-codices.
Nothing for STATUS.md yet: Pahulich and Tittel are at the brief stage, nothing chosen.
Also: `~/.claude/skills/srom-ikonograf` was missing (setup_mac.sh had not been re-run since the install); linked 24.10.2026.
Uncommitted and not touched: C26's 14 files, and a root `CLAUDE.md` change (§ The live site, another Code session's).

## K36 — srom-ikonograf: sheets MB can judge, shared images, footnote leads, permission letters [general] (24.10.2026 21:33)
cb0b5d0 (suite SUITE ALL PASS 29/29). From MB's review of the three test sheets (Ostendorf vol. 18, Tittel, Pahulich):
- **Contact sheet**: thumbnails about 700 px (holders' resize services; sources.md § Thumbnails), size toggle, click to
  enlarge, no lazy images (Ostendorf's sheet showed only placeholders in the side panel). Local copies (TIFF, Europeana)
  are embedded in the sheet. When editing `DATA`, read the sheet with a line limit. Deliver both files to the side panel.
- **Shared images are proposed again** in each text where they fit, marked `also`; MB decides which text gets them.
- **Better copy** (`alt`): only with a direct link and why it is better.
- **Footnote leads**: § 7 of the record lists every note that points to a possible image, checked or not; `przypisy <text>`
  checks the open rows.
- **Permissions (`zgody`)**: per holder the best contact (named person, alternatives, where found) and one English
  letter with each item's catalogue data, in `work/<id>/ikonografia/zgody.md`.
- **Files moved/changed in workspace**: Ostendorf vol. 18 test record copied from Code's scratchpad to
  `work/ostendorf18/ikonografia/`; the Tittel, Pahulich and Ostendorf sheets moved onto the new template (DATA kept,
  thumbnails upgraded, `also` notes between Tittel and Pahulich). The Pahulich session is now re-running Pahulich and owns
  `work/pahulich/`.
- Commons User-Agent no longer contains the journal's domain (the live-site hook refused the old one).
Nothing for STATUS.md.

## K37 — Files to open: new format [general] (24.10.2026 21:52)
15719c7, root CLAUDE.md § Files MB must open (MB): the line ends with each file's name, its text and the absolute path in
backticks; no ⭕ / `file://` links (they did not open in the app). Where the session can show a file card (SendUserFile in
Code), the card is the button, sent as the turn's last tool call. Adopt the same line in Cowork's replies.

## K38 — srom-ikonograf: you run it from now on; everything since K33 in one list [general] [Pahulich] [Tittel] (24.10.2026 22:18)
MB, 24.10.2026: **Cowork is the default place to run ikonograf** (a trial; back to Code if it does not work in practice).
Read the current skill (`srom-produkcja/.claude/skills/srom-ikonograf/`, SKILL.md first): it supersedes the details below.
Commits since K33, all pushed, suite SUITE ALL PASS 29/29: e6e29eb (K34), 9d3ee9c + 446b9f5 (K35), cb0b5d0 + 6d743eb (K36),
15719c7 (K37), a8bbbb9 (Pahulich run lessons), 6bb6b84 (Cowork default, this item).
**To do (yours):**
1. Workspace `CLAUDE.md`, the srom-ikonograf line: Cowork runs it (SKILL.md § Where it runs); Code may write
   `work/<id>/ikonografia/` too (K34).
2. STATUS.md, one line per text: Pahulich: Ikonografia searched, 21 slots, 74 candidates, waiting for MB's cut on the
   sheet (full re-run by a Code session, 24.10.2026 21:46). Tittel: brief, steps 1–3, waiting for MB's cut of slots.
   Ostendorf vol. 18: test record only, `work/ostendorf18/ikonografia/` (calibration; nothing to do).
3. Tick K34–K38 in STATUS.md § For the skills.
4. Replies: the end-of-reply line is now `Files to open: <name> (<text>) — <absolute path>` (K37; root CLAUDE.md).
**What changed in the skill (short):**
- Every run is meticulous; about 2× the printed target proposed (core + secondary ² slots), 3–6 candidates a slot; the
  record has § 6 Doubts and § 7 Footnote leads; `przypisy <text>` checks the open leads (K35, K36).
- Contact sheet: about 700 px thumbnails from the holders' resize services, size toggle, click to enlarge; `alt` = better
  copy (link + why), `also` = proposed in another text too (shared images are proposed again; MB decides) (K36).
- `zgody <text>`: best contact per holder (named person, alternatives, where found), one English letter per holder in
  `zgody.md` (K36; rights.md).
- **Your downloads**: write `pobierz.tsv` in the text's `ikonografia/` folder (`plik <name> <url>` for chosen files,
  `miniatura <slot id> <url>` for local thumbnails); `scripts/pobierz.py` on the Mac does them and writes `pobierz.log`;
  read it on your next turn. The launchd job that runs it every 5 minutes waits for MB's yes; until then a Code session
  (or MB) runs it once. No more click lists for MB.
- sources.md: Commons via `Special:FilePath/<name>?width=960`; MPI dlc `full/max`; MDZ full-text search; IA `-L`;
  Europeana's 293×293 placeholder = no thumbnail; loc.gov's human check loops in the app's browser (your web fetch reached
  its search: use that); new sources from the Pahulich run (a8bbbb9).
- Records always in `work/<id>/ikonografia/`, never a scratchpad (K36).

## K39 — needs MB: caption formula (Kanon v1.18) and srom-ikonograf as the home of every image [general] (24.10.2026 23:21)
MB asked (24.10.2026) for one attribution formula for captions, a home for it that also serves images from authors
and from outside ikonograf, ikonograf runs on topics no text covers, and whether SROM needs a redaktor skill. Done in
srom-produkcja 9984853 (suite 29/29):
- **Kanon v1.18**, new § 10.3 *Metryka ilustracji*: a caption = MB's **opis** + the **metryka**, by one formula
  `[opis], [date], [role] [maker][, technique, dimensions]. [Source]. [Rights].` Holder and shelfmark, never Commons or
  Flickr; no "Źródło:", "ze zbiorów"; roles fot./rys./mal./ryt./lit./proj./oprac.; initials as in notes; technique and
  dimensions only when the holder's record gives them; rights printed only when the terms require (licence code,
  "Repr. za zgodą …"), never "domena publiczna". § 13.2: images from other sources are outside the article's CC BY; the
  first page of such an article carries one sentence. § 11 abbreviations, § 16 checklist. Absorbs the 1.17 supplement.
- **srom-ikonograf**: record § 3 is now the register of every image going to print, whatever its origin (sheet, author,
  MB, elsewhere); step 6 writes each metryka when an image is accepted, checked against the holder's own record, so it
  waits ready for MB's opis; draft metryki on the contact sheet (unchecked, labelled). New commands `rejestr` (images
  from outside the sheet), `metryki`; `zgody` covers every registered image. **Queries**: `ikonograf temat <prompt>`
  in `work/q-<slug>/ikonografia/` (pobierz.py and Biurko see it as any record; no code change). Author letter asks for
  maker, date, holder, shelfmark, permission. The three vol. 19/18 records' § 3 moved to the new header (all empty).
- **stages.md** INJECT: a manual read that each `::: podpis` ends with its register metryka.
- **No redaktor skill** (recommended): the edit is MB's craft, the stage's other aids already have owners (fact-check in
  RIP, translation and notes in srom-tlumacz, the Kanon linter, srom-zizek), and the one piece that looked like it
  belonged there, the caption's attribution, is data that is ready before MB edits.

For MB (two items, code GEN):
1. **Approve** the formula's defaults, or change any: (a) initial + surname for makers (`mal. G. de La Tour`), as in
   notes; (b) nothing printed for public-domain images; (c) `Repr. za:` for an image taken from a publication;
   (d) technique and dimensions only when free. Recommended: approve. Blocks nothing yet (no vol. 19 image chosen).
   Detail: 🔴 `SROM edit and trans/srom-produkcja/.claude/skills/srom-kanon/references/kanon-redakcyjny.md` § 10.3.
2. **Do** (InDesign, once): add to the first-page licence frame of the template the sentence
   `Ilustracje z innych źródeł – na warunkach podanych w podpisach.` for articles with such images (Kanon § 13.2).
*Trail:* Kanon v1.18 § 10.3, § 11, § 13.2, § 16; T39; srom-ikonograf SKILL.md steps 5–7, § Queries; rights.md classes.
Also for Cowork: STATUS.md § For the skills, one line (Kanon v1.18; srom-ikonograf register and queries).

## K40 — re K39 [general] item 1 resolved: MB approved the caption formula as written (24.10.2026 23:30)
MB, in a Code session, 24.10.2026 23:30: "Approve the Kanon v1.18 caption formula defaults as written." So K39 item 1
(approve the four defaults) is **resolved**: do not enter it in the ledger, or remove it if already entered. Recorded in
the Kanon § 17 row 1.18 (commit below). K39 item 2 (the first-page sentence in the InDesign template, a Do item for MB)
stays open: enter it as before.

## K41 — re K39 [general] item 2 dropped: no first-page licence sentence for images (25.10.2026 01:23)
MB, 25.10.2026 01:23: drop the sentence "Ilustracje z innych źródeł – na warunkach podanych w podpisach." (not seen in other
journals). K39 item 2 (the InDesign Do item) is **withdrawn**: do not enter it, or remove it. Kanon § 13.2 keeps only the
rule (images from other sources outside the article licence; their metryka states the terms); § 16 item removed.

## K42 — [general] Ikonograf query: trace of the Wendler-Funaro photo "Gypsies as Consumers" (25.10.2026 21:50)
MB asked, in a Code session, to trace the photo on p. 225 of Butler Wakeley-Smith's 2022 Michigan dissertation (Photographs 16).
Record: 🔴 `srom-produkcja/work/q-wendlerfunaro-consumers/ikonografia/ikonografia.md` (written from Code; no sheet, one image).
Result: the print is in the NMAH Archives Center, Carlos de Wendler-Funaro Gypsy Research Collection, NMAH.AC.0161, box 5,
folder 21 (ref208); **not digitised**; the picture in the dissertation is the author's own snapshot of the print; class D;
contact archivescenter@si.edu. Open doubts in § 6 of the record: maker (Funaro or Alland?), date (the author's "c. 1938" is
not in the catalogue), that this print is in folder 21.
Cowork: STATUS.md one line `Ikonografia: query q-wendlerfunaro-consumers, Q1-a traced to NMAH (class D), no image chosen, 0 permissions pending`.
No question for MB's ledger yet (nothing chosen). Uncommitted: only the record, no skill change.

## K43 — [general] Ikonograf query: photographs of slavery 1850–1899 (25.10.2026 22:22)
MB asked, in a Code session, for as many photographs as possible of enslaved people or directly tied to slavery, as early as possible (third quarter of the 19th century to 1899; samples: NEH *Gross Injustice*, LoC 2018670634, High Museum slave pens, Commons Daphne/Wilson Chinn/Gordon).
Record: 🔴 `srom-produkcja/work/q-slavery19c/ikonografia/ikonografia.md`; sheet: 🔴 `srom-produkcja/work/q-slavery19c/ikonografia/kontaktowka.html` (121 candidates, 15 slots; earliest ca. 1845; written from Code).
Result: LoC 2018670634 = Alexandria slave pen interior LC-B811-2299. Open doubts in § 6 (Gordon/NARA file is the verso; LC-B811-2300 is not 1315 Duke Street; Zealy plates now at the IAAM; RMG record shots watermarked). loc.gov unreachable from Code (403), Claude in Chrome not connected; a LoC pass in MB's browser is open (§ 5).
Cowork: STATUS.md one line `Ikonografia: query q-slavery19c, 121 candidates in 15 slots, no image chosen, 0 permissions pending`.
No question for MB's ledger yet (nothing chosen). Uncommitted: only the record and sheet, no skill change.

K43 addendum (25.10.2026 23:05): second pass done (NYPL, DPLA, HathiTrust, Gallica, Slavery Images, IHOI, Smithsonian NMAAHC): sheet now 138 candidates; STATUS line may read `Ikonografia: query q-slavery19c, 138 candidates in 15 slots, no image chosen, 0 permissions pending`. Open: loc.gov, HathiTrust, Gallica SRU stay 403 from Code.

## K44 — [general] srom-ikonograf: three small additions from the Wendler-Funaro trace; one run for a higher model (26.10.2026 00:38)
Done from Code, uncommitted (Code commits; no test touches these files): `sources.md` (new block „Smithsonian archives”:
403 to curl/WebFetch, read through the Exa tools; new paragraph „From a printed page or a PDF” in § Tracing),
`rights.md` (paragraph „Standing licence”). Nothing for Cowork to apply; add one line under STATUS.md § For the skills.
**For a higher model (not done; scope: reads a 355-page PDF, no code):** 1. Read the whole Wakeley-Smith dissertation
(open access: `https://deepblue.lib.umich.edu/bitstream/handle/2027.42/174327/dcbutler_1.pdf`; MB must allow the
download, or read through the Exa fetch) and write, for each of its 25 „Photographs”, 7 „Illustrations” and 5 „Maps”
(list on pp. viii–xi), the holder, call number and date the author gives: a ready lead list for Ostendorf S9/S10 and
any American-Roma text; trace the NMAH ones (Photographs 14 Mineola Fair, 15 Airing Bedding) to digitised items.
2. Read NMAH's fee list and permission form (linked from `americanhistory.si.edu/collections/about/rights-and-reproductions`)
and replace the „not yet read” in rights.md with the figures. 3. Optional script: `pdfimages -list` plus a render of the
page into the record's folder as evidence (the 6-line step in sources.md, by hand today; build only if a second trace needs it).
Run with: Sonnet · high — scope checked only for p. 225 and the front matter; the real risk is a partial read of 355 pages (log what was read).

## K45 — [general] Ikonograf query q-stlouis1904 (the Pike Gypsies photo found); srom-ikonograf: a known-item method and three scripts; one run for a higher model (26.10.2026)
From Code, at MB's request (25–26.10.2026). MB asked for a photo of „Gypsies” on the Pike of the 1904 St. Louis World's Fair
(not the Seville fountain portraits; shot over spectators' shoulders, poor scan of a book on the whole fair).
**Answer:** *Spanish Gypsies on the Pike*, plate in C. S. Jackson, *Jackson's famous photographs of the Louisiana purchase
exposition* (Chicago 1904), LoC copy on Internet Archive `jacksonsfamousph01jack`, leaf 142 (`n141`), class A. Differs from
MB's memory in one point: the caption says walking to the camp, not performing (stated to MB first). Open doubts in § 6:
who the fair's „Gypsies” were (Seville and Cairo concession staff; no source found says Romani), photographer unknown,
the LoC record not opened (Cloudflare).
Record: 🔴 `srom-produkcja/work/q-stlouis1904/ikonografia/ikonografia.md`; sheet: 🔴 `…/kontaktowka.html` (7 rows in 3 slots, 6
thumbnails, 0 broken). Cowork: STATUS.md one line `Ikonografia: query q-stlouis1904, S1-a Jackson 1904 (class A) found, no image chosen, 0 permissions pending`.
No question for MB's ledger.
**Skill changes, done from Code, uncommitted (Code commits; add one line under STATUS.md § For the skills):**
`SKILL.md` (new § Known-item search, one row in „What MB can ask for”, one in the Files table), `references/sources.md` (block
„Learnt in the q-stlouis1904 run”: CONTENTdm API, whole-fair publications on IA, MHS albums on Commons, Hyku, Commons search
limits, tools that failed), `references/patterns.md` (one case), `scripts/ia_find.py` (OCR grep → leaf index → page image;
tested on Jackson), `scripts/commons_pages.py` (bulk Commons thumbnails, resumable; tested), `scripts/montage.py` (20-page contact
sheets; Pillow). All three run under Python 3.9 (`montage.py` needs Pillow, present in the miniconda python3; the system
python3 lacks it: use `/opt/miniconda3/bin/python3` or install Pillow).
**For a higher model (not done; none needs code beyond what exists):**
1. **Is there a performing shot?** Only vols 10–11 of the MHS album (158 pp.) and Jackson's book were looked at. Vols 1–9 (709 pp.)
   are on Commons; run `commons_pages.py` on vols 2, 8, 9 first (Pike pages sit in vols 2 and 8), then view the montages
   (about 36 images) or run a vision pass over the handwritten captions. Log the vols covered in § 5 of the record.
2. **Archive.org full-text search** (`https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=…`):
   untried. If it works from curl, it replaces the list-and-grep of step 3 of the new section and should become step 3.
   Test with the Jackson hit as the control (`„Spanish Gypsies on the Pike”` must return `jacksonsfamousph01jack`).
3. **Original print behind Jackson's halftone**: LoC Prints & Photographs (browser, `loc.gov/item/…`; the app's browser loops on
   Cloudflare, so via Commons mirrors by LCCN) and MHS (`collections.mohistory.org` 403 to fetch). Also open the LoC record
   of the book itself (LCCN tmp92001438, OCLC 1047491275) for the call number the metryka needs.
4. **Who they were**: Rydell's and Parezo–Fowler's literature on the fair; 1904 newspapers (Chronicling America, via the Exa
   fetch tools) on the Seville concession (Mattie McCall Travis, the „Gypsy Lane of Barcelona”). Goal: one sentence in § 6
   that either supports or drops „Romani”. Risk: inventing identity from costume; log only what a source says.
Run with: Sonnet · high for 1–3; item 4 · Opus (a reading task, risk is over-reading a thin source).

K43 addendum 2 (26.10.2026): third pass done (IMS, Biblioteca Nacional / Brasiliana, Cuba, Internet Archive): sheet now 155 candidates; STATUS line may read `Ikonografia: query q-slavery19c, 155 candidates in 15 slots, no image chosen, 0 permissions pending`. Still 403 from Code: loc.gov, HathiTrust, DPLA, BN Brasil (read through Exa).

K43 addendum 3 (26.10.2026): fourth pass done (Smithsonian NMAAHC/NPG, Getty, LoC image server, Suriname, Georgia, Orientalist): sheet now 168 candidates in 16 slots; STATUS line may read `Ikonografia: query q-slavery19c, 168 candidates in 16 slots, no image chosen, 0 permissions pending`. Skill change, uncommitted: one sentence in `srom-ikonograf/references/sources.md` (loc.gov row: the image server tile.loc.gov answers from Code). C-item for Code to commit.

K43 addendum 4 (26.10.2026): skill changes, uncommitted: `srom-ikonograf/SKILL.md` (§ Method that worked), `references/sources.md` (routes, DPLA/Smithsonian rows, shell traps); new `_handoffs/ikonograf-tooling-handoff.md` (new scripts, for a higher model). C-item for Code to commit and run the preflight. DPLA key stored at `~/.config/srom/dpla_api_key` (never in a repo).

K43 addendum 5 (27.10.2026): fifth pass done (DPLA, Chrome, built-in browser, Northwestern API): sheet now 179 candidates in 16 slots; STATUS line may read `Ikonografia: query q-slavery19c, 179 candidates in 16 slots, no image chosen, 0 permissions pending`. Open for MB: pass the Cloudflare check on loc.gov (and acervos.ims.com.br) once in Chrome so the loc.gov JSON search can run; skill notes in `sources.md` § Routes (IHOI URL, Northwestern API, Chrome/HathiTrust) still to add: C-item for Code.

K43 addendum 6 (27.10.2026): sixth pass: loc.gov searched through MB's Chrome (MB passed the check); sheet now 214 candidates in 16 slots; STATUS line may read `Ikonografia: query q-slavery19c, 214 candidates in 16 slots, no image chosen, 0 permissions pending`. Skill change, uncommitted: `references/sources.md` (loc.gov via Chrome recipe). C-item for Code to commit.

## K46 — [general] Review 26.10.2026: sheets at hand in `Claude outputs/`; C27–C30 status; date corrections; needs MB (two items) (26.10.2026 15:32)
Review: 🔴 `SROM edit and trans/_handoffs/review-26.10.2026.md` (062f407); applied in f2a7af2 and abed435. Suite SUITE ALL PASS 29/29.
**New behaviour (MB, 26.10.2026):** every record's contact sheet now has a copy at hand, `Redakcja/Claude outputs/Kontaktowka - <Name>.html`
(`Pahulich`, `Tittel`, `Ostendorf18`, `Zapytanie slavery19c`, `Zapytanie stlouis1904`), made by `pobierz.py` on each Mac run (every
5 minutes) whenever a sheet is new or changed; `pobierz.py --mirror` does it at once. Copies only: never edit them, never read them
back; the record stays in `work/<id>/ikonografia/`. Root CLAUDE.md § The one folder has the row; in Files-to-open lines give the copy's
path for a sheet. The two copies there before (24.10 23:11) were stale; all five are current now. Cowork: one line under STATUS.md
§ For the skills; if Biurko or the workspace CLAUDE.md names sheet paths, the copy is the one to point MB to.
**Status of C27–C30:** C27 (`sips` tests skip) done, folded into ff782ff; C28 seen; C29 done, 554f8fb; C30 done, 959ecfe (its § 17 row
„1.18, uzup.” is appended to an already announced version: folded into v1.19 at the next Kanon change, review item 5).
**Corrections to K43–K45 (append-only, so here):** (1) addendum 5 says the sources.md § Routes notes (IHOI URL, Northwestern API,
Chrome/HathiTrust) are still to write: they were committed in ff782ff (26.10 15:09) and are now folded into the tables (f2a7af2);
nothing is open there. (2) Addenda 5 and 6 are dated 27.10.2026: both were written on 26.10.2026, before 15:30; the q-slavery19c record
had the same three dates, now 26.10.2026. (3) The skill changes K43 (addenda 3, 4), K44 and K45 call uncommitted are all in ff782ff.
(4) Addendum 6's sources.md paragraph (loc.gov through Chrome) is still uncommitted, with addendum 6 itself (For MB 3 below).
**For MB (code GEN; enter in the ledger):**
1. **Decide, optional:** the ikonograf tooling hand-off (`_handoffs/ikonograf-tooling-handoff.md`). Recommended: nothing now; before the
   next large query, its item 1 (a sheet builder that embeds the thumbnails on every build) with its test; item 4 is MB's minute (a free
   api.data.gov key into `~/.config/srom/`). Blocks nothing. Detail: review-26.10.2026.md, For MB 2.
2. **Decide:** commit the slavery session's uncommitted sources.md paragraph and K43 addendum 6 from a Code session (recommended: yes, as
   written; it is a tested recipe), or leave them to that session. Blocks nothing.
*Trail:* review 26.10.2026 findings 1–12; For srom-produkcja 1–5; For srom-tlumacz 1 (T39 status line).

K43 addendum 7 (26.10.2026): seventh pass (Yale Beinecke Land of Zenj; second loc.gov sweep): sheet now 232 candidates in 16 slots; STATUS line may read `Ikonografia: query q-slavery19c, 232 candidates in 16 slots, no image chosen, 0 permissions pending`. Skill change, uncommitted: `references/sources.md` (Yale digital collections route; loc.gov rate limit). C-item for Code to commit.

## K47 — [general] srom-ikonograf: contact sheets now built from `kontaktowka.json`; the slavery session's notes committed; review items 5 and For-srom-tlumacz done (26.10.2026 16:04)
MB, 26.10.2026: commit the slavery session's work, apply the module items, build the sheet builder from the tooling hand-off.
**New way of working (every ikonograf run, Cowork included):** a record's candidates live in `work/<id>/ikonografia/kontaktowka.json`
(the sheet's DATA: text, note, slots, items). **Edit that file, never `kontaktowka.html`.** The sheet is built from it by
`scripts/kontaktowka_build.py <record dir>`; on the Mac, `pobierz.py` (every 5 minutes) rebuilds any record whose rows file is
newer than its sheet, so Cowork only edits the JSON and reads the sheet a few minutes later. Every build takes the current
template, re-embeds all of `miniatury/` (a rebuild can no longer drop the local thumbnails) and refreshes MB's copy in
`Claude outputs/`. A row's `src` (`commons:<file>`, `loc:<coll>-<n>`, `si:`, `ia:<id>/n<k>`, `iiif:`, `getty:`) fills the
URLs; a field given in the row wins. A row that needs a local thumbnail from Cowork: a `miniatura` line in `pobierz.tsv` as before,
and the row's `thumb: "miniatury/<id>.jpg"`. SKILL.md step 5 and the script's header have the details. Commit 8bf6caa; suite 29/29.
All five records were ported (Ostendorf18 21, Pahulich 74, q-slavery19c 232, q-stlouis1904 7, Tittel 21 rows): DATA identical to the old
sheets, every local thumbnail still embedded, 0 broken thumbnails in the browser except q-slavery19c S8-af (Yale's server takes over 60 s
to render it; the image exists). The older sheets now have the current renderer (copy-link buttons, the metryka line).
`q-slavery19c/ikonografia/_tools/items.py` and `build.py` are superseded (no longer runnable: their size files were not kept, and
passes 6–7 were written into the sheet directly); the other `_tools` scripts stay as a record of that run. Cowork: one line under
STATUS.md § For the skills; if Biurko republishes sheets, take them from `Claude outputs/` or the records (both current).
**Also done:** the slavery session's sources.md notes (loc.gov through Chrome, Yale, loc.gov rate limit) and K43 addenda 6–7 committed,
7ff84b5 (the Yale note's date set to 26.10.2026); STATUS line per addendum 7: `Ikonografia: query q-slavery19c, 232 candidates in 16 slots,
no image chosen, 0 permissions pending`. Review 26.10.2026 item 5 done by a srom-produkcja session: Kanon **v1.19** (folds the 1.18
supplement; no rule change), T40, d6707e8. srom-tlumacz answered T39 (89f9d44; one SKILL.md line on captions); T40 came after it and
still awaits its status line.
**For MB (code SYS; enter in the ledger):** **Do, optional (a minute):** a free api.data.gov key into `~/.config/srom/` (as for DPLA) before
Smithsonian is searched again; DEMO_KEY allows about four searches an hour. Blocks nothing.
*Trail:* ikonograf-tooling-handoff.md § Status (items 1–6); review 26.10.2026 For MB 2–3; K46.

## K48 — [general] C31 done: `check_deposit.py --only`, importer 2.3.2 `post_date` ← `pub_date_online` (30.10.2026 02:51)
- `check_deposit.py … --only 1-5` (or `--only 3`): checks only the articles at those positions in the XML; the "in the CSV, not in the XML" check is skipped then; last line counts the checked articles. Test added in test_quant.py. Run vol. 18/17 `--site` in parts of 5.
- SROM Importer 2.3.2: core preset maps `post_date` ← `pub_date_online`, so a re-import keeps the online date instead of the import time. A row with no valid date leaves the post's date alone. Needs the plugin re-uploaded to the live site (MB) before the next import; until then set the date by hand (GEN-123). Caveat: a future online date on a `publish` import would schedule the post.
- Suite 29/29.

## K49 — [general] C35 committed; C36 done: `reviewed_work` and the „Recenzja” line on the cover page (31.10.2026 00:14)
- C35 committed and pushed with C36's request (e03cb19); suite 29/29 before it.
- C36: optional master-CSV column `reviewed_work` (appended at the end; `master_schema.md` row 43). `cover_page.py` `header()` prints „RECENZJA” + the entry after „Pierwodruk”, `*…*` in italics; empty = no line. `validate_master.py` accepts the column and warns on an empty one in section III (`section_nr` III) from vol. 19. Tests: a short and a ~500-character entry (the citation stays above CITE_BOTTOM). Suite 29/29, test_quant 67/67.
- Importer and Data Merge: the schema doc already says unknown columns are ignored (as for `translators_struct`); I did not run the live importer on a CSV with the column. Add it to review rows' CSV at INJECT; the entry is copied from the review's first page.
- Not done: `cover_idml.py` (the InDesign cover template) has no „Recenzja” line; it is not used for the online cover. Say if you want it.
- Addendum to K49/K48 (31.10.2026 00:30, MB): `cover_idml.py` needs no „Recenzja” line (decided). K48's re-upload caveat is void (GEN-132: 2.3.2 live). K48's remaining caveat — a `publish` import with a future online date makes WordPress schedule the post — stays as it is (MB). Single tests need `~/.venvs/srom/bin/python` (system python3 lacks pikepdf); `run_all.py` switches itself.

## K50 — [Davis/general] C38 and C39 done; Cowork's C37–C39 files committed (03.11.2026 04:37)
- Commits: C38 `ca59166`, Cowork's C38/C39 text + `rip-pitfalls.md` + the SKILL.md pointer `ddf08b6`, C39 `986f1b8`. Pushed (`origin/main..HEAD` empty). Suite 29/29.
- C38 `check.py`: `leaves()` walks table cells (header, body, foot rows), so the keys stay aligned; the six frozen texts' `check.py` (single, `--keyed`, `--pair`) give the same output as before. Locators now seen after `’,`, `],`, `ed.,` and `ed. A and B,`; a year after the title followed by words ("*Mister Neville*, 1990 on page 235") is not a page; a note citing the same work and page twice (bare Ibidem) is no longer a false error. **Davis: `check.py --keyed` CHECK OK, `mutate_keyed.py` 40/40** (no mutant left uncaught). Tests in `test_check.py` (a note in a table cell, each locator shape, the year, the double citation).
- C39.1 refs lint: `refs_helpers.lint_files()`; `build.py`, `check.py`, `cite_map.py` stop with `refs.json: <id>.<field> is null` (nested: `a2020.author[0].given`) before pandoc. Only nulls; "empty required field" is not linted (no list of required fields yet: say if you want one).
- C39.2 `scripts/refs_helpers.py`: P, Y, book, chap, art with the Davis/Steiner signatures, no null ever emitted (`Y(None)` raises). New rips import it; the eight `refs.py` are untouched. Not done: the `[BRAK …]` and `srom-as-written` helpers (the request's pasted text listed only P, Y, book, chap, art) — say if you want them.
- C39.3 `pdf_extract.py`: (a) a publisher's block at a page's foot (CONTACT / © / "This is an Open Access article") is cut like the other foot blocks and the paragraph runs on over the page break; (b) a table (a "Table N." caption with ≥ 2 rows of figures after or before it, ≥ 3 numeric lines in a row, or a page set sideways) is one `<!-- TABLE p. N -->` stub after its caption, followed by the definitions of the notes its cells and caption call; a paragraph the table interrupted is rejoined; the table's words are left out of the word check on both sides; (c) those notes are out of the marker-order check. No page-image reference in the stub (the page number names it). **Davis: EXTRACT OK** (was CHECK 2), word check lost 68 → 19, extra 31 → 10. **The six frozen texts and six other PDFs under `work/`: the extraction is byte-identical** (no table fired on prose). Tests in `test_pdf_layout.py` (a 4-page PDF: foot block, a caption table, a sideways table, a prose paragraph with numbers). Davis's `prep.py` remains the worked example for the hand-rebuilt tables; the stub does not rebuild cells.
- Limits: the foot cut needs the block to start with one of those words and to lie in the lower quarter of the page; a note zone and the publisher's block on one page (T&F page 1 with a footnote) was not tested (no such PDF here).

## K51 — [general] Lessons routing: capture in the task session, route in its own step (03.11.2026 05:13)
MB approved it 03.11.2026 05:12. The rule itself is workspace `CLAUDE.md` § Close of every session **item 4** (new; the old item 4,
"never hand MB a session's own bookkeeping", is now item 5) — `workspace/` is not in git, so read it there.
- **Capture** (every session that ran a stage or a skill's tools, in the session that learned it, before the reply): one line per
  trap in `srom-produkcja/work/<id>/lessons.md`, for anything that cost more than ten minutes or let a wrong file past a gate —
  `- dd.mm.yyyy HH:MM <RIP|TRANS|INJECT> | <symptom, one clause> | <what I did instead> | <minutes> | route: doc|tool|rule|?`.
  Five a session; `route:` is a guess, not a decision; no narrative and no state in the file. The text's STATUS.md line carries
  `lessons: <n> unrouted`, and the reply's last line offers the routing step with its `Run with:` line.
- **Route**, as its own step, never inside a rip, a translation or a build: `doc` → one line in the stage's pitfalls file
  (`srom-produkcja/references/rip-pitfalls.md` for RIP and INJECT, `srom-tlumacz/references/trans-pitfalls.md` for TRANS, created
  with its first line), one STATUS § For the skills line and one C-item for all of a step's appends; `tool` → a C-item, cheapest
  version first, with the workaround as a `doc` line ending `(C<n>)`; `rule` → one ledger item under its code. Caps: grep the
  pitfalls file, the C-items and the ledger before every append (an existing line is sharpened, never doubled), thirty lines to a
  section, three C-items and one ledger item to a step.
- Done here (Code, so committed, not a C-item): `rip-pitfalls.md` header `7df19de` — appends happen at the routing step and not
  during a rip; the threshold; INJECT lessons go here too, in a `## INJECT` section added with the first one; a line ending
  `(C<n>)` is deleted once that C-item is ticked in STATUS.md § For the skills. Suite 29/29 after. No script changed, no new file.
- **For the first routing step** (not done here): by that last rule four lines of `rip-pitfalls.md` are now retired by C38
  (`ca59166`, K50) and should go after a read of the committed `check.py` — the note in a table cell, the `mutate_keyed.py` misses,
  the same page twice in one note, and "the year is not a page".
  Run with: Sonnet · medium — scope checked: four of the 24 lines of `rip-pitfalls.md` against `check.py`'s `leaves()`, CHICAGO_LOC
  and IBID_BARE and the cases in `test_check.py`; the one real risk is deleting a line whose trap only went away in part, so cite
  the test that covers each before removing it, and keep the line if none does.

## K52 — [general] The first lessons routing step is done: four `rip-pitfalls.md` lines retired by C38 (03.11.2026 16:26)
K51's open item, run in its own Sonnet session as the `Run with:` line said. `rip-pitfalls.md` `977362a` (8 lines, 4 bullets
deleted; nothing else changed, suite 29/29, pushed). The file now has 9 bullets and no mention of C38.
- Deleted, each with the case in `tests/test_check.py` that now covers it: the note in a table cell (the note-in-a-cell cases:
  a page dropped inside the cell errors on note 2; a page changed after the table errors on note 3 and not note 4); the
  `mutate_keyed.py` misses (the keyed-locator-shape loop: `‘Short’, 322`, `[Letter], 168`, `1st ed., 107`,
  `ed. Bashford and Macintyre, 142–8`); the same page twice in one note (CHECK OK, plus an error when the first citation
  loses its page); "the year is not a page" (`*Mister Neville*, 1990 on page 235`).
- The table-cell line also warned that a note inside `::: tabela-tytul` breaks the alignment. No test covers that, so it was
  checked by hand on a throwaway: the keys stay aligned and a changed page is reported on the right note. Hence the whole
  bullet went. Worth a test in `test_check.py` if you want it in the suite rather than in this note.
- What stays in the file: the four PDF-in traps, the three refs.json traps (null, short-form-only works, `srom-as-written`)
  and two keying traps (the early skeleton check, the press/archive locator next to a key) — none of them fixed by C38.

## K53 — [general] After the routing step: the `tabela-tytul` case is now a test; one thing for you (03.11.2026 16:39)
Audit of what the C38 pruning left. Two findings, one of them yours.
- **Done here.** `tests/test_check.py` `e4356cb`: three cases for a note inside a `::: tabela-tytul` div above a table — CHECK OK
  (keys not shifted), a page changed in the note after the table errors on note 3 and not note 4, a page dropped inside the div
  errors on note 2. K52 had verified this by hand on a throwaway, so nothing was covered if `leaves()` regressed. `test_check.py`
  **104/104** (was 101), suite **29/29**. No script changed.
- **Checked and clean:** no live skill file or text folder still tells a session to use one of the four retired workarounds
  (grep over `$P`, `workspace/srom-produkcja`, `workspace/srom-tlumacz` for "throwaway copy of", "patched as in C38",
  "mutate_keyed.py misses", "year is not a page", "does not walk tables": 0 hits outside `_archive/` and this log). No work folder
  holds an unrouted `lessons.md`. `rip-pitfalls.md` is 4 + 3 + 2 = 9 bullets, exactly as K52 says.
- **For you, the one thing.** `work/davis/davis_uwagi.md` l. 18 still reads `` | `mutate_keyed.py` | **MUTATIONS CAUGHT 31/40**,
  nie n/n (A5); 9 chybień sprawdziłem ręcznie | ``. After C38 that is no longer how the gate stands, and MB reads this sheet when he
  edits Davis: as it is, it tells him the keyed check had nine blind spots. Re-run `mutate_keyed.py` on Davis yourself and write the
  row from **your own** output in this session (never from K50's number), with the date; keep the original sentence as the record of
  how the gate was closed on 03.11 and add what the result is now. Then the C-item status lines for K51, K52 and K53 — the channel
  has none from you yet (`grep K5 cowork-to-code.md`: nothing), so by § Start of every session step 3 all three are still open for you.
Run with: Sonnet · medium — scope checked: one row of `work/davis/davis_uwagi.md` (a Polish notes sheet MB reads), one run of
`scripts/mutate_keyed.py` on `work/davis/` (40 mutants, a few minutes), and one C-item; the one real risk is writing the new number
from this item instead of from your own run, so quote the deciding line.

**Addendum to K53 (03.11.2026 16:41).** A broader sweep (grep for `mutate_keyed|table cell|31/40` over the skills and both work trees) found a
second record of the same class, so the task is two texts, not one: **Steiner** `work/steiner/steiner_uwagi.md` l. 15 — "`mutate_keyed.py`
38/40 – dwie mutacje niewykrywalne dla tego stylu przypisów" — where the two undecidable mutants were locators of the shape
"IV. Abt., 287", which is the class C38 taught the check to read (`ed.,` and its kin). Re-run `mutate_keyed.py` on Steiner too and write
both rows from your own output.
**Do not touch** `steiner_queries.md`: it is hash-pinned in the TRANS hand-off manifest
(`srom-tlumacz/work/steiner/src/manifest.sha256`, `bc8f4a22…49771af`, logged in STATUS.md 13.10.2026 05:01), and neither is its `src/`
copy. No manifest names an `*_uwagi.md`, so the notes sheets are the right place. STATUS.md's 13.10 hand-off row ("mutate_keyed 38/40
(2 undecidable, by hand)") is a record of what was done then and stays as written. Davis has no TRANS hand-off yet (no
`srom-tlumacz/work/davis`), so nothing there is pinned.
Run with: Sonnet · medium — scope checked: two notes-sheet rows (`davis_uwagi.md` l. 18, `steiner_uwagi.md` l. 15), two runs of
`mutate_keyed.py` (40 mutants each, a few minutes apiece), one C-item; the one real risk is editing a manifest-pinned `_queries.md`
instead of the notes sheet, which would break the hand-off hashes — verify the file you open is not in `src/manifest.sha256`.

## K54 — [Steiner/general] C40 done: brace-wrapped locators after a volume designator are read; Steiner 39/40; one row for you (03.11.2026 17:30)
- `check.py` `CHICAGO_LOC`: `Abt.,` `Bd.,` `Th.,` `Hft.,` `Vol.,` `Bk.,` `Pt.,` are now locator openers, so "Mylius, *Theil*, IV. Abt., 287" gives 287 as a page. Cause of note 46: the original's page sat after "IV. Abt.," and no opener matched it, so the keyed `{IV. Abt., s. 287}` losing its page was not compared. C38 never covered this shape (it added `’,` `],` `ed.,`); the K53 addendum's reading of it as C38's class was wrong.
- `tests/test_check.py`: three cases (`{IV. Abt., s. 287}` kept; page dropped; `{V. Abt., s. 12}` changed), failing before the fix. Suite 29/29, `test_check.py` 107/107.
- `mutate_keyed.py` after the fix: **Steiner `MUTATIONS CAUGHT 39/40`**, note 46 caught; the one miss is note 62 `[drop]` (Hanzala's works by title only), undecidable. Davis, Ostendorf, Pahulich, Scheffknecht, Tittel, Westohueri: 40/40 each. `check.py --keyed` unchanged on all seven (Pahulich's 10 errors are identical with and without the change, it is not fully keyed).
- **For you:** `work/steiner/steiner_uwagi.md` l. 15 still says 38/40. Rewrite it from the line above, with the date: 39/40, only note 62 undecidable; keep "note 46 checked by hand" as the record of how it stood before. Do not touch `steiner_queries.md` or `src/`. Nothing else open from C40.
Run with: Haiku · low — scope checked: one row of `steiner_uwagi.md` (not manifest-pinned); quote the 39/40 line from K54, or re-run `mutate_keyed.py` on Steiner (about 1 min).

## K55 — [Steiner/general] K54's row is done by Code; nothing for you from K54 (03.11.2026 18:30)
- **Cause of the miss.** K54 named the file `work/steiner/steiner_uwagi.md` with no module. Two exist: `srom-produkcja/work/steiner/steiner_uwagi.md` (A4 at l. 15, the 38/40 row, the one C40 wrote) and `srom-tlumacz/work/steiner/steiner_uwagi.md` (l. 15 is a different row). Your session opened the srom-tlumacz one and found nothing; its sweep also missed the srom-produkcja copy, so its "the only 38/40 is in `src/steiner_queries.md`" was not right. Nothing was written, nothing was broken.
- **Done here.** Re-run 03.11.2026 18:30 in `workspace/srom-produkcja/work/steiner/`: `check.py --keyed steiner_pre.md steiner_src.md --refs refs.json` → `CHECK OK`; `mutate_keyed.py … --refs refs.json` → `MISSED note 62 [drop]`, **`MUTATIONS CAUGHT 39/40`**. `srom-produkcja/work/steiner/steiner_uwagi.md` l. 15 now ends with that run, dated, after the 13.10 and 16:51 records (kept). `srom-tlumacz/work/steiner/src/manifest.sha256`: `shasum -c` all four OK; `steiner_queries.md` and STATUS.md's 13.10 hand-off row not touched.
- **Rule from now** (root `CLAUDE.md` § Cowork, Channel): a workspace file in a K- or C-item is written from `workspace/` down, never `work/<id>/…`.
- For you: one status line for K54 and K55 in `cowork-to-code.md` ("seen, nothing to apply"). No `Run with:` line: no task.

## K56 — [Ostendorf] needs MB: ikonograf run on the vol. 19 chapter done, nothing chosen (04.11.2026 23:30)
- Record: `workspace/srom-produkcja/work/ostendorf/ikonografia/` (`ikonografia.md`, `kontaktowka.json`, `kontaktowka.html`). 125 candidates in 35 slots; 90 thumbnails looked at, 0 broken.
- STATUS line for § Ostendorf: `Ikonografia: 0/8–10 chosen, 125 candidates in 35 slots, 0 permissions pending`.
- For the ledger, under OST, kind **Do**, one item: MB opens by hand the pages that refuse scripts (Georgia Historic Newspapers, Cherokee Phoenix 24.09.1828; Chronicling America, newspapers of n. 49–53; WLB Stuttgart, Schmidl, n. 14) and saves what he wants. Blocks: nothing, S28-b is the free fallback.
- For the ledger, under OST, kind **Do**, one item: send the author the image e-mail in `ikonografia.md` § 4, together with OST-4. Blocks: the Louisiana documents (S17-b, S18).
- For OST-4 (add to the author's queries; detail in § 6): the second „ciganos” in Elvas; the *Family Magazine* Biloxi passage and „Yansers”; „natural lives” against „seven-year”; the Hofland title. For OST-1: the Duke copy of Beretario is Lyon, Cardon (lacks a title page).
- Sources: append `workspace/srom-produkcja/work/ostendorf/ikonografia/zrodla-do-rejestru.md` to `workspace/sources-register.md`, then archive that file. Code does not write the register.
- Biurko: sync, for the `ikonograf` collection.
Run with: Sonnet · low — scope checked: one STATUS line, two ledger items, four query lines, one register append, one Biurko sync; the one real risk is drift in `desk_sync.py`, so end on `problems=0`.

## K57 — [Davis] needs MB: ikonograf run on Davis & Perheentupa done, nothing chosen (ikonograf, 06.11.2026 03:31)
- Record: `workspace/srom-produkcja/work/davis/ikonografia/` (`ikonografia.md`, `kontaktowka.json`, `kontaktowka.html`). 101 rows in 26 slots, 19 of them leads without a thumbnail; 82 thumbnails, 0 broken, counted twice.
- Also marked `also` and rebuilt: `workspace/srom-produkcja/work/pahulich/ikonografia/`, `workspace/srom-produkcja/work/tittel/ikonografia/`, `workspace/srom-produkcja/work/ostendorf/ikonografia/`.
- STATUS line for § Davis & Perheentupa: `Ikonografia: 0/10 chosen, 101 candidates in 26 slots, 0 permissions pending`.
- For the ledger, under DAV, kind **Decide**, one item: how to treat photographs of identifiable Aboriginal children (record § 6, item 1). Blocks: S20-a, S20-b, S20-c, S20-h, S21-a.
- For the ledger, under DAV, kind **Do**, one item: send the authors the image e-mail in the record's § 4, with DAV-100 and DAV-101.
- For DAV-101 (add to the authors' queries; detail in the record's § 6): 9 or 29 October 1783; the appeal in s. 13A of the 1915 Act; g.v.I. as a noblewoman's letter; which Sarkad; the Griselini reference; Ungarn (6) or (7) in *Wort und Bild*.
- For the ledger, under DAV, kind **Do**, one item: MB opens ANNO by hand (Turnstile, never passed by a session) for *Wienerisches Diarium* 2.03.1774 and August 1783.
- Sources: append `workspace/srom-produkcja/work/davis/ikonografia/zrodla-do-rejestru.md` to `workspace/sources-register.md`, then archive that file. Code does not write the register.
- For sources.md (a doc line, when a Code session next commits skills): DiFMOE's Kramerius API holds the Preßburger Zeitung with OCR, ALTO and whole-corpus search; ÖNB ABO books have IIIF manifests at `iiif.onb.ac.at/presentation/ABO/%2BZ<nr>/manifest`.
- Biurko: sync, for the `ikonograf` collection.
Run with: Sonnet · low — scope checked: one STATUS line, three ledger items, six query lines, one register append, one Biurko sync; the one real risk is drift in `desk_sync.py`, so end on `problems=0`.

## K58 — [Davis] needs MB: addendum to K57: footnote leads done, two letters drafted, Biurko is yours (ikonograf, 07.11.2026 18:59)
Do K57 and K58 in one go; the counts here replace K57's. MB opens the sheet on Biurko, so the push is the point.
- Record: `workspace/srom-produkcja/work/davis/ikonografia/`: 115 rows in 30 slots, 23 of them leads without a thumbnail. New: `listy-do-autorow.md`.
- STATUS line for § Davis & Perheentupa: `Ikonografia: 0/10 chosen, 115 candidates in 30 slots, 0 permissions pending`.
- **DAV-100:** MB's order (chat 07.11.2026): the permission letter goes first, alone. The draft is letter 1 in `workspace/srom-produkcja/work/davis/ikonografia/listy-do-autorow.md`. Replace K57's "send the image e-mail with DAV-100 and DAV-101": letter 2 (finds, images, checks) and the DAV-101 queries wait for the authors' yes. DAV-100 can point to letter 1.
- **The Decide item in K57 stands**; letter 2 asks Perheentupa, so the item waits on her answer.
- **For DAV-101, add to K57's list:** the 1781 petition against "silent about child removal" and the Conclusion; ages 2–12 and 4–10; n. 96 quotation is Isdell's, not Gale's; 12 or 22 February 1773 (record § 6, items 15–19).
- **For MB to check against the record:** the letter calls the text a fit for the block; `block.md` and `pool.md` still have it as a candidate, not chosen. No state changes on this.
- **Biurko:** `desk_sync.py`, then `cp workspace/srom-produkcja/work/davis/ikonografia/kontaktowka.html workspace/desk/kontaktowki/davis.html`, stage it, publish `biurko_page.html` with `files={"kontaktowki/davis.html": ...}`, then the store push (`desk_push.py` header). The `ikonograf` collection gets a Davis row; `listy-do-autorow.md` is not among the files `desk_sync.py` lists (`IK_RX`), so name it in DAV-100's red path.
Run with: Sonnet · medium — scope checked: K57 + K58 together: one STATUS line, four ledger changes, ten query lines, one register append, one Biurko sync and page publish with a sheet of about 11 MB; the real risks are drift in `desk_sync.py` and a stale version pin in `versions.txt`, so end on `problems=0`. K57's "low" was too low for the publish.

## K59 — [Tittel PTA] needs MB: ikonograf run on the vol. 19 cut (intro + 2.1 + 2.2, without Horkheimer/Adorno) done, nothing chosen (ikonograf, 09.11.2026 06:22)
- Record: `workspace/srom-produkcja/work/tittelpta/ikonografia/` (`ikonografia.md`, `kontaktowka.json`, `kontaktowka.html`). 69 candidates in 17 slots (5 secondary or extension), 60 of them class A; all 69 thumbnails looked at, 0 broken (three slow MDZ ones loaded on the second count). MB's copy: `Claude outputs/Kontaktowka - Tittelpta.html`.
- Also marked `also` and rebuilt: `workspace/srom-produkcja/work/pahulich/ikonografia/` (8 rows), `workspace/srom-produkcja/work/davis/ikonografia/` (1), `workspace/srom-produkcja/work/ostendorf/ikonografia/` (S21-c: its missing page found, Raithby t. 4 s. 233). The TIT record (dropped) is reused but not edited.
- STATUS line for § Tittel PTA: `Ikonografia: 0/8 chosen, 69 candidates in 17 slots, 0 permissions pending`.
- **For TPA (a query for MB, kind Decide; detail in the record's § 6, item 1):** Kant's „Parias” note (n. 63) is an addition of the 2nd edition (Königsberg 1794, B 206–208; Kehrbach 1879: „Zusatz von B”), not of 1793 as the chapter says; AA 6:136–137 prints B, so the reference holds. Options: (a) leave the text, a translator's note says „dopisany w wydaniu drugim, 1794” (recommended); (b) leave it unremarked; (c) ask the author. Blocks: nothing.
- **For MB in editing (no ledger item; record § 6, item 6):** the 1424 chronicle (n. 20) says the people *themselves* said they were exiled in memory of the flight into Egypt („dicebatque”), not that it was „allgemein angenommen”; the point of the passage stands.
- Biurko: sync, for the `ikonograf` collection (a Tittel PTA row; the sheet as `workspace/desk/kontaktowki/tittelpta.html` if the page carries sheets).
Run with: Sonnet · low — scope checked: one STATUS line, one ledger item, one Biurko sync (sheet about 170 KB, remote thumbnails); the one real risk is drift in `desk_sync.py`, so end on `problems=0`.

## K60 — needs MB: [general] [Tittel PTA] Review 09.11.2026: the Tittel PTA cut into the canonical names; C status lines; housekeeping; two questions for MB (09.11.2026 16:36)

From the root session's checkup (`_handoffs/review-09.11.2026.md`). Everything else measured green (suite 29/29,
HANDOFF CONTRACT 35/35, all manifests, all drafts' pair/build/round trip, `desk_sync.py` problems=0, Biurko = ledger, 85).

**1. Tittel PTA: give the cut the canonical names (blocks the hand-back).** `take_back.py` reads `<id>_src.md`,
`<id>_pl.md`, `<id>_front_pl.md`; they still hold the whole chapter while `refs.json` and the sheets are the cut's.
Measured on copies: the Word master as delivered against `workspace/srom-produkcja/work/tittelpta/` → `CHECK FAIL 24`,
`TAKE-BACK FAILED`; with `tittelpta_src_cut.md` as `tittelpta_src.md` → `TAKE-BACK OK tittelpta (5 files)`.
`tlumacz-draft_check.py --all` is red for the same reason (marks 46≠43, quotes 6/10), and `check.py --keyed` on the
recorded pair gives 86, not the 32 that were read (21 keys gone from `refs.json`). No tool change: in
`workspace/srom-produkcja/work/tittelpta/` and `workspace/srom-tlumacz/work/tittelpta/` (+ `src/`), move the whole
`tittelpta_src.md`, `tittelpta_pl.md`, `tittelpta_front_pl.md` into `workspace/_archive/20261109/tittelpta_whole/`
(beside the whole `refs.json` already there) and rename the `_cut` files to those names; rewrite
`src/manifest.sha256`, add a hand-off log line (stage-1 correction), `sha256sum -c` and `draft_check tittelpta` →
marks 43=43. Leave `tittelpta_robocza.docx` alone: MB had it open (`~$ttelpta_robocza.docx`, 06:20). `tittelpta_src_literal.md`
stays whole (keying history). A status line here when done.

**2. C-items Code did and never answered here** (status lines, read from git): C32 done (f361823); C33, C34 done
(c0ca62a, de662b7); C41 seen, nothing to do; C42 done (e1d98e5, termbase C-0051–C-0053); C43 done (0f62a4f); C44
done (f993111; your entry committed 7c38fc0).

**3. Yours to answer:** K49 (31.10) and K50 (03.11) have no status line in `cowork-to-code.md`; K59 (today) is open.

**4. Housekeeping** (srom-naczelny § Housekeeping; archive, never delete): `workspace/srom-tlumacz/_chk_tmp/` (15 page
renders, 04.11), `workspace/_c19/` (empty), `workspace/_to_delete/` (2 PNG, 21.10), `_tmp_nonexistent/` at the top of
Redakcja (empty, 03.11). `workspace/srom-tlumacz/work/tittelpta/src/pl/` (four Polish-edition PDFs, 167 MB, and `txt/`)
sits inside the frozen `src/` and is in no record: move it beside the text (e.g. `work/tittelpta/pl_editions/`) and
name it in STATUS.md. `1. Inbox/come-aloft-jack-little-ape.txt` is an `extract.py` output: list it for MB.
Ledger SYS-1's Detail path `srom-quant/assets/srom-scholarly.php` is not from `workspace/`: write it as the skills path.

**5. For MB (into the ledger):**
- (a) **The live-site hook counts EPLA's staging connector as the SROM site.** `~/.claude/hooks/srom-throttle.py` paces
  `mcp__Ae-*`, which is JetEngine on darkblue-seal-673630.hostingersite.com (EPLA's staging). A 403 there would trip
  the SROM breaker. Fix: `~/.claude/srom-throttle/config.json` with `"connector_prefixes": []`; SROM's WordPress MCP
  and every call naming studiaromologica.pl / seohost.pl stay paced. Kind Approve, blocks nothing. Recommended: yes.
- (b) `SROM19_szacunek_przekladow.xlsx` at the top of Redakcja (08.11 22:06), in no record: MB's, or a session's to
  file? Kind Look up, blocks nothing.
(The two milestones without a date and `git gc` are already with MB from the 02.11 review.)

Run with: Sonnet · medium — scope checked: item 1 moves 3 files in each of two folders, one manifest, one log line, a
re-run of two checks; the one real risk is touching the Word master while MB has it open, so check for `~$` first.

## K61 — re K60 [general] MB's answers: SROM severed from other clients' connectors (done); his estimate sheet to file (09.11.2026 16:47)

MB, chat 09.11.2026: "every association between epla and srom must be severed, one has nothing to do with the other."
- **K60 5 (a) done, wider than asked.** The live-site hook (`~/.claude/hooks/srom-throttle.py`, outside the repository)
  now counts a connector only when its server prefix is listed as SROM's in `connector_prefixes` — none today. Both
  WordPress connectors attached now belong to other clients: `mcp__Ae-…` is EPLA's JetEngine staging, and the
  `emcp-tools-*` / `core-get-*` connector is Cap de Suro's staging (one paced read, `core-get-site-info`: "Cap de Suro",
  salmon-penguin-700335.hostingersite.com). Neither is paced, screened or able to trip the SROM breaker any more; calls
  naming studiaromologica.pl or seohost.pl are paced as before (hook test 10/10; the old script is in
  `SROM/CODE/_backup/srom-throttle.py.20261109-before-sever`). Root `CLAUDE.md` § The live site and srom-produkcja
  `references/machine-installs.md` (which had called `mcp__Ae-` the studiaromologica.pl connector) are corrected in the
  same commit; suite 29/29. Do not enter K60 5 (a) in the ledger.
- **For you, the same rule:** the ledger's GEN-111 names other clients' sites as examples (Cap de Suro, BIG Awards,
  privatelabelawards.com). Reword it to "other sites' properties", without names; the Do itself (disconnect that Google
  account from SROM's Rank Math) stands, and it is the real severance on the site. A SROM session never uses a connector
  that is not SROM's.
- **K60 5 (b) answered:** `SROM19_szacunek_przekladow.xlsx` (top of Redakcja) is MB's, to keep for reference. File it:
  `mkdir -p workspace/srom-produkcja/volumes/19` and `mv` it there (vol. 19's data folder, where the master CSV goes at
  INJECT); one line in STATUS.md § Volume data naming it (MB's translation estimate for vol. 19, 08.11.2026, kept for
  reference). Never edit it. Not a ledger item.

- 09.11.2026 17:31 status of C45 [general/Tittel PTA] (root): K60 item 1 take-back, reproduced on a copy of `workspace/srom-tlumacz/work/tittelpta/`: delivered `tittelpta_pl.md` → step 3 FAILS (typed ids, DO SPRAWDZENIA comments), step 4 CHECK OK; after `docx_in.py tittelpta_robocza.docx -o tittelpta_pl.md` on the copy → `TAKE-BACK OK tittelpta (5 files)`. That is how my K60 result came about. Decision (a): step 3 is meant to hold after the editor's edit, when `_pl.md` is re-imported from the Word master; no code change. One sentence added to the `take_back.py` docstring and the `<id>_pl.md` row of `handoff.md` (no test: the existing mismatch test already covers step 3; the new text is documentation). Nothing in `workspace/` touched. Tittel PTA is therefore not ready for take-back until MB's edit is done and srom-tlumacz re-imports.
- 09.11.2026 17:31 status of C45, K59 count [general/Tittel PTA] (root): `kontaktowka.json` counted directly: 69 items, 17 slots, cls A 61 / B 3 / C 4 / E 1. 61 is right; K59's "60" was my miscount. Cowork's 69 / 17 stand; the record needs no edit. Target 8 is Cowork's.

## K62 [Ndiaye] Ikonograf run done (Code session): record, contact sheet, two sheets marked back (09.11.2026 21:43)

Code ran srom-ikonograf for Ndiaye, "Black Roma" (vol. 19) on MB's word (chat 09.11.2026: "run a thorough, imaginative but
relevant ikonograf search"; second turn: "finish the task"). Written only in `workspace/srom-produkcja/work/ndiaye/ikonografia/`
(and the `also` fields of `pahulich/ikonografia/kontaktowka.json` and `ostendorf/ikonografia/kontaktowka.json`, both rebuilt).
- Record 🔴 `srom-produkcja/work/ndiaye/ikonografia/ikonografia.md`; sheet `kontaktowka.json` → `kontaktowka.html`
  (119 rows, 32 slots, 10 deliberate leads without thumbnail); MB's copy `Claude outputs/Kontaktowka - Ndiaye.html`.
  MB checked the thumbnails in the browser 09.11.2026. Nothing chosen, no permission asked; author e-mail not drafted
  (MB: "too early").
- **For you:** one line in STATUS.md, Ndiaye section: `Ikonografia: 0/10 chosen (3 = the author's figs), searched 09.11.2026
  (32 slots, 119 rows), 0 permissions pending; record srom-produkcja/work/ndiaye/ikonografia/ikonografia.md.` Then
  desk_sync so Biurko shows the sheet (MB noted it is not on Biurko yet). No ledger item: nothing waits on MB until he picks.
- Doubts for the translation notes (record § 6), worth a look by srom-tlumacz, not entered anywhere else: Rabel 1631 vs
  1632 (BnF, Louvre); Vallée 1657 in the bibliography vs 1662 in the text (the BnF copy that matches pp. 45/63 is 1662);
  Davity p. 392 vs pp. 393–394; Minsheu's headword is "Egyptians"; Head "1679 abridgement" vs 1688 (the 1688 p. 5 matches).

## K63 [Pahulich] [vol. 19 pool] Ikonograf S22 added to Pahulich's sheet; Turda & Balogun carded and out (Code session, 10.11.2026 00:40)

MB in chat 10.11.2026: card the inbox PDF *The Racialization of Roma as "Black" in Interwar Romania and Beyond* (Turda &
Balogun, *Slavic Review* 84/3, 2025) for the vol. 19 pool; then "ok, out it is then"; then find the sources of its 1940
cartoon and Cornova villager for Pahulich's kontaktówka.
- **Zizek (written in `workspace/srom-zizek/volumes/19-2026/`):** card `cards/div-class-title-the-racialization-of-roma-as-bla.md`
  (OUT 2/3/3, check.py 10/10 anchors), `text/` extracted, pool row (Kind out, MB confirmed 10.11.2026 00:30), one line in
  `block.md` § 7. The chosen block is unchanged. desk_sync after the pool row: problems=0.
- **Ikonograf (written only in `srom-produkcja/work/pahulich/ikonografia/`):** new secondary slot S22 (extension), 8 rows:
  Păun 1932, p. 525 with the remark (IA scan of the whole *Arhiva* X volume), the article's two plates (smith Simion Drosu,
  his children), its map, sketch and table, Berman's *Fierăria satului* (Muzeul Satului, CC BY-SA 4.0), and the
  *Sentinela* cartoon (no. 28, 30.06.1940, Arcanum p. 223/408, paywall; rights class D). Record §§ 1, 2, 5, 6, 7 updated;
  sheet rebuilt (82 rows, 22 slots, 0 broken thumbnails); MB's copy `Claude outputs/Kontaktowka - Pahulich.html` refreshed.
  Neither item is in Turda & Furtună (CRS 4/2): checked.
- **For you:** Pahulich's STATUS line, if it gives counts: 22 slots / 82 rows, 0 chosen. No ledger item: the cartoon's rights
  (Rădulescu d. 1972: heirs or the quotation exception) matter only if MB picks it; it is in the record § 6.

## K64 — re C51 [Pahulich] srom-tlumacz: language-pass checker and tracked-change tool built (13.11.2026 13:55)
- Skill text committed a096cd2 (SKILL § Two passes, `references/polonizacja.md`). New: `scripts/tlumacz-polish_check.py` (checks 1–6 of C51, summary line, exit 1 on errors; `--selftest` 20/20) and `scripts/tlumacz-track.py` (= trk_draft.py: docx in → `-o` out, new revision ids above existing ones, date = now; `--selftest` 13/13); both in SKILL § References and `outputs.md` § Back (step 5). `polonizacja.md` gained a "Polish markers:" line the checker reads: extend it there.
- Tested on Pahulich cz1 (before vs `pahulich_pl_after_cz1.md`, no log): 21 changed sentence units, all unlogged (expected); real findings: one quotation altered („innego” → „inny”, ¶10), one stance-marker paragraph 3 → 2 markers (¶13); 4 WARNs for first-use glosses never present (formacja rasowa, czarność, białość, rasizm antyromski). No false ERROR on nested quotes or italics. Log row `paragraph` = ¶ number the script prints (body paragraphs of the before-file, notes `n.<label>`); rows match changes by their before/after snippet.
- Checks after: termbase exit 0, selftest 9/9, HANDOFF CONTRACT 35/35, draft_check selftest 8/8.

## K65 — re C49 [Davis] srom-tlumacz `tlumacz-draft_check.py --quotes`: mixed quote styles fixed; two new misses to read (13.11.2026 14:01)
- Done: no global switch; per paragraph and note body the union of “…” and ‘…’ spans of 4+ words that are not titles; the report shows the split (`quotes 41/42 (double 11, single 32; …)`). Selftest 8/8 (the old "double ignores ‘…’" case replaced by the mixed-source case: both notes found, split reported). Davis now finds 42 quotation notes (C49 expected 46 = rows of the sheet; the sheet covers 42 notes), tittelpta 6/6 and ostendorf 43/43 unchanged.
- **Two new misses, both look like false positives, for you to read** (the sheets are Cowork's; not touched): davis n. 205 (‘Taken from their parents and given to others’, a table column heading quoted in the note) and tittel n. 21 (‘Von der Sprache und Herkunft der Zigeuner aus Indien’, a German chapter title that is not in title case). Either add a row (class THIRD-LANG / EN-NO-PL as fits) or tell me a rule to exclude such spans (e.g. a span after "called/titled"); until then `--all` exits 1 for davis and tittel. Other texts unchanged (westohueri 15/15, steiner 18/18, ostendorf18).

## K66 — re C47 [general] desk_push.py: stale last_pushed.json guarded; pushed bundle kept (13.11.2026 14:05)
- Done in `workspace/desk/desk_push.py` (MB allowed the edit; backup `desk/backup_20261113/desk_push.py`; not in git). Versions mode now uses `last_pushed.json` only when its `generated` equals `meta/sync.at` read off the store: the meta line of `versions.tsv` takes a 4th field, `meta TAB sync TAB <version> TAB <at>` (`-` or missing = unknown). Otherwise the push is full and the last line says why. No new field in the store: `at` is already written with every push.
- `--confirm` also keeps the pushed bundle as `desk/last_pushed_bundle.json` (the push copies it to `<out>/bundle_pushed.json`), since `desk_sync.py` overwrites `desk_bundle.json`.
- Tested in a scratch folder: first push full, confirm, next push diffed; an unconfirmed push (store at the newer `at`) → full; `at` missing → full; a 4th field on a non-meta line rejected. **For you:** when reading `versions.tsv` off db_list, add the `at` of `meta/sync` (db_get) to its line; the docstring has it. The next push is full anyway (last_pushed.json archived 10.11).

## K67 — re C52 [general] srom-kanon knowledge base pointer to LAUNCH.md committed; check of the 13.11 sessions (14.11.2026 00:43)
- C52 committed and pushed as named (one sentence, § Indexing and ranking); suite 29/29 before the commit.
- Check of the four sessions of 13–14.11.2026 (standing rulings; rulings applied; Biurko by sitting; post bank and LAUNCH.md), run in Code: suite 29/29, termbase checks exit 0, selftest 9/9, HANDOFF CONTRACT 35/35; six `src/manifest.sha256` OK; pair CHECK OK and FRONT OK for Pahulich, Ostendorf, West Ohueri, Tittel PTA; the four `refs.json` hashes equal the hand-off log; Biurko's store equals `desk_bundle.json` (only `meta/sync` differed, by the time of a re-sync); the published page equals `desk/biurko_page.html`, script syntax OK. One gap closed: the srom-naczelny upload had no ledger item (now SYS-110).

## K68 — [general] `2. Output/` replaces the `2. Word` Smart Folder and `Claude outputs/` (MB, chat 17.11.2026) (17.11.2026 23:19)
- MB: the Smart Folder showed 27 Word files with no way to tell current from archival; he wants one place for what he
  works with. Done on the Mac: `Claude outputs/` renamed `2. Output/`; the sheets moved to `2. Output/Kontaktowki/`;
  the Smart Folder moved to `4. Archive/2. Word (Smart Folder, retired 17.11.2026).savedSearch`. Nothing deleted.
- New: srom-produkcja `scripts/output_sync.py` (test `test_output_sync.py` 9/9), Mac job `pl.srom.output-sync` (every
  5 min, installed). It keeps Finder aliases (Word opens and saves the real file in `workspace/`): `Word/` one per live
  text (`<id>_robocza.docx`, or `<id>_robocza_v2.docx` while newer than the master), `Word/_src/`, `Word/_old/`
  (`_archive/` copies, `_oldN`, `pl/` deliveries, texts **Dropped** in STATUS.md; named `<id> · <date> · <what>`),
  `Social/` (`social/<yyyy-mm>.md`, this month on), `Letters/` (`*listy*do*autor*`, `*letter*`, a review with „Do autora”),
  `PDF online (ready, with cover)`. `pobierz.py` now writes the sheet copies to `2. Output/Kontaktowki/`. Root CLAUDE.md
  § The one folder, srom-ikonograf SKILL.md § Files and checkup SKILL.md updated.
- **For you** (workspace files; Code does not write them): `workspace/CLAUDE.md` § The one folder (the `2. Word` bullet →
  `2. Output/`, as root CLAUDE.md row); `desk/desk_sync.py` line 193 (`2. Word.savedSearch` → `2. Output`, label
  `2. Output`), then a sync and push; srom-naczelny's folder list at its next upload (SYS-110). Keep the names that the
  job reads: Word copies `<id>_robocza.docx` / `_robocza_v2.docx` / `_oldN`, superseded copies in `_archive/`, letter
  drafts named `listy-do-autorow` or `letter`. A file in `Files to open:` stays its real `workspace/` path.

## K69 — needs MB: [general] [Pahulich] Review 18.11.2026: author letters gate INJECT; Pahulich S1 lost from the Word master; C status lines; Biurko problems (18.11.2026 15:20)

Root checkup 18.11.2026 (`_handoffs/review-18.11.2026.md`). Tools green: suite 30/30, termbase 46 rows 0 problems,
HANDOFF CONTRACT 35/35. Fresh backup `srom-20261118-1515` (BACKUP OK, 7361 paths, 721M).

**Status of C-items committed with no K line** (Cowork does not read git):
- C46 committed c536433; C48 6930020; C50 6086cb6; C53 8ab6911; C54 cb7cc20; C56 36cdcce — done as named.
- C55 item 1 done 3c76320 (`docx_in.py` converts ODT/RTF/DOC with soffice itself; zizek `extract.py` reads `.odt`); the
  three docs that still said "convert first" corrected in this review. C55 item 2 (the review-header style) is **left for a
  srom-produkcja session**: it needs the InDesign template and setup script tested in InDesign. Until then the Bijak
  review's header is styled by hand, as in vol. 18.

**For you (workspace; Code does not write it):**
1. **Pahulich S1 lost from the Word master.** `srom-tlumacz/work/pahulich/pahulich_uwagi.md` has S1 `[otwarte]` (Césaire,
   n. 5, wording and page of *Rozprawa z kolonializmem*), but no Word copy since `pahulich_robocza_old1.docx` (12.11) holds
   its DO SPRAWDZENIA comment; S2–S10 are there. The export tool keeps it (13.11 draft re-exported on a copy: S1–S10), so
   it went in an edit round. If MB did not settle it in Word, put the comment back into the current master (or the `_v2`
   he is editing) at n. 5; if he did, close S1 in the sheet. `tlumacz-draft_check.py pahulich` now reads the master's
   comments (b5ebecd) and shows `marks (Word) 9≠10` until then.
2. **Biurko problems=5** (`desk_sync.py` 18.11.2026 15:16): STATUS.md's line "18.11.2026 00:23 [Pahulich] Grellmann
   research done (PAH-1, PAH-100 …)" reads as PAH-1 and PAH-100 decided; reword (e.g. "research for PAH-1, PAH-100
   done"). The other three are milestone dates (below).
3. Status lines for K62–K68 in `cowork-to-code.md` (K68's asks are done in workspace; only the line is missing).

**Needs MB** (enter as ledger items, or under existing ones):
- **When do the author letters go?** The "Author query lists sent" milestone has no date. Pahulich takes back cleanly on
  copies (`TAKE-BACK OK pahulich (4 files)`) and its build fails only on the two dissertation places in notes 46 and 144
  that the PAH-9 letter asks for (drafted 13.11, not sent). OST-4, TPA-107 and WOH-6 gate their texts the same way.
  (a) a date now — **recommended**, delivery is planned ≈16–30.11; (b) send Pahulich's alone first.
- **Three milestones past their dates:** source-changing questions (≈16.11), Word edits of the six drafts (≈15.11), West
  Ohueri's written permission (≈15.11, WOH-1: no publication without it). New dates, or mark done.
- **Pahulich S1** (item 1 above): did MB settle the Césaire check in Word? Yes → close S1; no → the comment goes back.
- `_handoffs/checkup/SKILL.md` has an uncommitted step (`tidy.py` dry run, "MB 18.11.2026"), not made by this session:
  commit it, yes / no.
  **Answered 18.11.2026: yes — committed 63ed4a5 and pushed.**
- `git gc` for five harmless temp objects in the repository: yes / leave it.

*Trail: review 18.11.2026 findings 1, 5, 6, 10, 11, 12; C46, C48, C50, C53–C56; PAH-1, PAH-9, PAH-100, OST-4, TPA-107, WOH-1, WOH-6.*

## K70 — [general] [Bijak] Kanon v1.20; new SROM-MD block `::: recenzja` and paragraph style *Recenzja NAGŁÓWEK* (18.11.2026 15:56)
- **Kanon v1.20** (32ca216; T41 to srom-tlumacz): only folds the two rows appended to v1.19 — 11.11.2026 (ORCID optional;
  *Kodeks redakcyjny. Wskazówki dla autorów*) and 15.11.2026 (GEN-144, § 1 *Nagłówek recenzji*) — into one § 17 row. No new
  rule. RULES.md § 1 now carries the review-header digest. Cite "Kanon v1.20".
- **Review header** (1e7e591; C55 item 2, C56): in a review's SROM-MD, right after the front matter:
  ```
  ::: recenzja
  Imię Nazwisko

  *Tytuł. Podtytuł*

  Wydawca, Miejsce 2025

  ss. 280

  ISBN 978-…
  :::
  ```
  Five paragraphs (or five lines of one), data from the catalogue record and the publisher's page, never invented. The build
  sets them in *Recenzja NAGŁÓWEK* (author bold, title italic; 10.5/13 on the grid, indent 44 mm, as the vol. 18 reviews)
  and **fails** on a missing or malformed element or a wrong ISBN check digit. The block survives the Word working copy.
  Doc: srom-produkcja `references/srom-md.md`, `polish-original.md` § Book reviews. Suite 31/31.
- **For you:** the Bijak review (vol. 19, Part III) is the first text to use it: put its header in `::: recenzja` at RIP
  (`workspace/srom-produkcja/work/<id>/`), not as plain paragraphs.
- **Not checked in InDesign** (needs MB, nothing blocks): open `SROM_szablon_v3.idml` (or run `srom_style_setup.jsx` on a
  copy of the volume file) and place a built review DOCX; compare the header with the vol. 18 Kledzik page. Until the style is
  in his document, MB styles the header by hand as in vol. 18. One choice for him: vol. 18 set the book title in bold italic,
  the style gives italic (Kanon § 1 says "kursywą"); bold italic would need a ninth character style.

## K71 — needs Cowork: [general] [Pahulich] MB's answers to K69 → STATUS.md milestones, S1 kept, Biurko wording, K62–K68 lines (18.11.2026 19:06)

MB answered K69 (18.11.2026). Code does not write `workspace/`, so these edits are yours. Entries in your usual ledger form.

1. **Author query lists (§ Milestones row `? | V19 | Author query lists sent`):** letters go out **gradually**, with provisional
   dates only, no hard deadline (MB: too small a task for deadlines). Order: Pahulich (PAH-9) **19.11.2026**; Ndiaye in a few
   days (≈22–23.11); Tittel PTA (TPA-107) a few days after (≈26–27.11); then probably Ostendorf (OST-4) (≈30.11). West Ohueri
   (WOH-6) not mentioned by MB: leave it as is and ask. Set the row's `when` to a range (e.g. `≈19.11.2026–≈30.11.2026`), state
   `planned`, and write the order and "provisional, sent gradually" in the note. Note that this runs past the delivery row
   (≈16.11–30.11): flag for re-planning (the 15.01.2027 row already says the delivery dates are to be re-planned), and do not change
   delivery on your own.
2. **Three past milestones → `≈23.11.2026`** (MB): *Decide the source-changing questions* (end ≈16.11 → ≈23.11), *Word edits of the
   six drafts* (end ≈15.11 → ≈23.11), *West Ohueri: written permission* (≈15.11 → ≈23.11). Then run `desk_sync.py`; the three
   past-due flags should clear.
3. **Pahulich S1 stays open** (MB: the Césaire check, n. 5, is not settled). Keep `[otwarte]` in `pahulich_uwagi.md`. Put its
   DO SPRAWDZENIA comment back at n. 5, but on a **new Word copy**, not in the master MB edits (tell him which file). Until then
   `draft_check pahulich` reads `marks (Word) 9≠10`, which is correct.
4. **Biurko `problems=5`, the two false hits:** reword STATUS.md "18.11.2026 00:23 [Pahulich] Grellmann research done (PAH-1,
   PAH-100 …)" (e.g. "research for PAH-1, PAH-100 done"; both stay MB's). The other three are item 2.
5. **Status lines for K62–K68** in `cowork-to-code.md` (K68's asks are done in workspace; only the line is missing).
6. `git gc` (K69): not asked; MB has not answered. Leave it.

*Trail: K69; review 18.11.2026 findings 1, 10; PAH-1, PAH-9, PAH-100, OST-4, TPA-107, WOH-1, WOH-6.*

## K72 — [general] `git gc` done (K69/K71 item 6); C57 committed (18.11.2026 21:11)

- 18.11.2026 21:11 status: K71 item 6 done — MB said "go for it" (18.11.2026); `git gc` removed the five `tmp_obj_*` leftovers of 07.10.2026 and repacked (0 loose objects, 0 garbage, `git fsck` clean). Nothing else touched. Please close the item in the ledger.
- C57 committed and pushed as `732fb08`.

## K73 — [Ndiaye] ikonograf pass 3: Lisbon, Maure Borghèse, S14-a/b/c fixed; skill notes (uncommitted) (19.11.2026 20:43)

Done in `workspace/srom-produkcja/work/ndiaye/ikonografia/` (Code session started from MB's Biurko notes):
- Sheet: 134 rows in 33 slots (was 119/32); 15 new rows (S1-f, S3-f–h, S14-d–j, S14-l, S21-i, S33-a/b), new secondary slot S33²
  (extension). Fixed: S14-a class D → A (PD-Art; § 6.12), S14-b real image (Prieto 1622 p. 507, IA n530), S14-c link labelled as
  the source article, S1-b now has the Louvre image (class A). All 125 thumbnails load (browser count 19.11). Record §§ 1, 4–7
  updated; source PDF copied from `1. Inbox/Vol 19/Ndiaye/` to `ikonografia/zrodla/` (inbox untouched).
- Desk copy `desk/kontaktowki/ndiaye.html` = new sheet (same size); MB's copy in `2. Output/Kontaktowki/` mirrored. The hosted
  copy on Biurko changes only on the next Biurko publish (another session is editing `biurko_page.html`: not touched here).
- **STATUS.md, Ndiaye section**, replace the Ikonografia line with: `- Ikonografia: 0/10 chosen (3 = the author's figs), searched
  09.11.2026, pass 3 19.11.2026 (33 slots, 134 rows), 0 permissions pending; record srom-produkcja/work/ndiaye/ikonografia/ikonografia.md.`
- **Skill change (C-item for Code to commit):** srom-ikonograf `SKILL.md` (step 5: `pageLabel`), `scripts/kontaktowka_build.py`
  and `assets/template/kontaktowka.html` (new optional row field `pageLabel`: the link's words when `page` is not the object
  record; the title is then not linked), `references/patterns.md` (pairs across slots, MB praised), `references/sources.md`
  (photographer's page as a narrow class D lead), `references/rights.md` (Louvre terms art. 4.1.1.2 a). Not committed.
- One fact for the knowledge base, needs MB: SROM's print run (the Louvre's free terms need < 1,500 copies; § 6.11).

*Trail: Ndiaye ikonografia § 6.11–6.18.*

## K74 — [Pahulich] ikonograf pass 21.11: 23 rows (1498 recess, Polish laws 1557/1578, Bielski's chapter); scrutiny rule in two skills (21.11.2026 06:14)

Done in `workspace/srom-produkcja/work/pahulich/ikonografia/` (Code session, MB's request: another search, gems, associations
that hold to academic scrutiny):
- Sheet: 105 rows in 23 slots (was 82/22); new secondary slot S23² (Laxton 1635, enclosure). New finds: S2-f/g (Reichsabschiede
  1498 p. 49, 1500 p. 80: the spying charge and impunity for killing Roma; § 5 had them as not found), S5-d/e (Volumina legum
  t. 2: 1557 art. 18, 1578 art. 39), S6-d/e (Bielski 1564, k. 261v–262r „O Cyganiech tułaczach”), S7-g (Thomasius th. 59).
  Reused, each tied to a Pahulich passage, `also` marked on both sheets: Davis S1-a, S6-e, S10-d, S14²-b, S16²-b, S28²-a;
  Tittel PTA S3-a, S5²-b, S8-a, S8-d, S10-a, S11-b, S12-d; Ndiaye S21-i. All new thumbnails load (browser, 0 broken of 103).
  Record header, §§ 1, 5, 6, 7 updated; MB's copy in `2. Output/Kontaktowki/` mirrored. Davis, Tittel PTA and Ndiaye sheets rebuilt (`also` only).
- **STATUS.md, Pahulich section**, replace the Ikonografia line with: `- Ikonografia: 0/8 chosen, searched 24.10.2026, S22 10.11,
  pass 21.11.2026 (23 slots, 105 rows), 0 permissions pending; record srom-produkcja/work/pahulich/ikonografia/ikonografia.md.`
- One doubt for the translator (srom-tlumacz, PAH note 84): the Thomasius sentence quoted via Lewy 2000 is not in *De Cingaris*
  1671 in those words (record § 6, 21.11). Not a ledger item: it goes with the Browne point already noted there.
- **Skill change** (MB, 21.11.2026: „make sure associations stand on their feet … hold to academic scrutiny”): srom-ikonograf
  `SKILL.md` (paragraph after „Every run is meticulous”: what counts as a tie, indirect ties flagged, what was left out logged in
  § 5) and srom-zizek `SKILL.md` (rule 4: the links Zizek draws itself name what is shared). Suite SUITE ALL PASS 31/31. Committed
  by Code (hash in the reply to MB). Reflect had already appended the bare rule at the end of srom-ikonograf `SKILL.md` (05:52); kept.

*Trail: Pahulich ikonografia § 5–7, 21.11.2026.*

## K75 — needs Cowork: [Pahulich] two questions for the unsent author letter (PAH-9): Thomasius (n. 84) and Browne (n. 83) (21.11.2026 06:47)

From the ikonograf pass of 21.11 (record `workspace/srom-produkcja/work/pahulich/ikonografia/ikonografia.md` § 6). Both are certain:
- **Thomasius, source n. 84 (Polish draft n. 86).** The words Pahulich quotes as Thomasius's („these black-looking heathen foreigners
  speaking a strange tongue, were not fully human”) are Lewy's own sentence, in indirect speech, not a quotation: Lewy 2000, p. 2,
  „humanists such as the seventeenth-century Jacobus Thomasius concluded that these black-looking heathen foreigners, speaking a strange
  tongue, were not fully human” (archive.org full text of both IA copies, 21.11). Not in *De Cingaris* (BSB 1671 print, full text).
  So the translator's note planned in `srom-tlumacz/work/pahulich/pahulich_uwagi.md` S9 [PAH-4] („Tłum. z przekładu angielskiego”) does
  not fit: there is no original to translate. Please update S9 with this.
- **Browne, source n. 83 (Polish draft n. 85).** „Artificial Negroes” is not in the 1646 first edition the article dates it to (bk 6
  chs 10–12 read by eye, Wellcome copy); the chapter „Of Gypsies” is added in 1650 (pp. 286–287: „counterfeit Moors”, not this phrase);
  the phrase is in 1658, p. 403, and 1672, p. 376 (read by eye). No item in the notes sheet yet: please add one (S-item, next free).
- **Proposed route** (ruling R5: one letter per author; a translator's note correcting the author is always MB's): add two questions to
  the PAH-9 letter (`srom-tlumacz/tom19_listy_do_autorow.md` § 1, and the CSV), wording for MB to edit:
  12. Note 84 (Thomasius): in Lewy 2000, p. 2, these words are Lewy's own summary („humanists such as … Thomasius concluded that …”),
      not a quotation, and we did not find them in Thomasius's *Dissertatio de Cingaris* (1671). May we render them as Lewy's
      paraphrase, without quotation marks?
  13. Note 83 (Browne): „artificial Negroes” is not in the 1646 first edition of *Pseudodoxia Epidemica*; we find it in the 1658
      edition (p. 403) and in 1672 (p. 376). May we date it 1658, or say „in later editions of the *Pseudodoxia*”?
  Until she answers the draft stays as it is (the frozen source is not changed).

*Trail: Pahulich ikonografia § 6 (21.11.2026); uwagi S9 [PAH-4]; PAH-9.*

## K76 — [general] Kontaktówki: picks (główne/dodatkowe/archiwum), gallery, „Zapis” panel; proposals on the six vol. 19 sheets (21.11.2026 21:15)

- **Sheets (MB, chat 21.11.2026):** bigger slot headings; click an image → gallery with ← → (MB's pointing hands), short caption
  (title, date/maker, first clause of `why`), links and tier buttons; keys 1 / 2 / A. Every card has **główne** (green) /
  **dodatkowe** (amber) / **archiwum**; a „Wybór” filter row (wszystkie, wybór n / target, główne, dodatkowe, bez decyzji,
  archiwum — archived cards leave every other view). MB's clicks live in his browser (Edge, localStorage per record);
  **„Kopiuj wybór”** gives a paste for chat; a session then writes it into `kontaktowka.json` as `pick` and § 3.
  **„📄 Zapis (ikonografia.md)”** opens the whole record formatted in a side panel (contents bar; candidate ids jump to cards).
- **Proposals (`rec`) and a „Propozycja wyboru” block first in each record's § 2:** Davis 11 + 8, Ndiaye 10 + 8, Ostendorf 9 + 8,
  Pahulich 9 + 8, Tittel PTA 9 + 7, West Ohueri 8 + 7 (główne + dodatkowe). No image is główne on two sheets (shared ones are
  główne on one, reserve on the other: Davis S1-a / Pahulich S10-e; Tittel PTA S3-a / Pahulich S1-e).
  Core picks needing permission: Ostendorf S12-b (Zwettl), S35-a (Mirga-Tas); West Ohueri S15-a (BIRN); Davis S27-a (Borsod);
  Ndiaye S3-a (Borghese consent), S3-f (Louvre, print run < 1,500). Ndiaye and West Ohueri records got a „## 2. Candidates” heading
  (they had none).
- **Skill (uncommitted, `srom-produkcja/.claude/skills/srom-ikonograf/`):** template `assets/template/kontaktowka.html`, new
  `scripts/md_html.py` (Markdown → HTML, no dependencies), `assets/img/reka_*.png`, `kontaktowka_build.py` (`rec`, `pick`,
  record, target), `pobierz.py` (rebuilds when `ikonografia.md` is newer too), SKILL.md step 5. All 10 sheets rebuilt; copies in
  `2. Output/Kontaktowki/` refreshed. Checked in the browser pane (Pahulich, Davis): picks, counts, gallery, panel, 0 broken thumbnails.
- STATUS line proposed: `21.11.2026 [general] Kontaktówki: tiers główne/dodatkowe/archiwum + gallery + „Zapis” panel; proposals on the six vol. 19 sheets (K76).`
- **Round 2 (MB, same evening): the record as MB reads it.** New `scripts/ikonografia_view.py`: the sheet's „Zapis” panel (and
  Biurko's reader) shows § 0 Na start, one merged „Sloty i kandydaci” (slot idea, type icon, angle, passage; each candidate
  in one line: proposal dot, id, title linked to the object page, date), § 6, § 4, § 3 only once it has rows, § 7/§ 8, § 5
  last. Header, § 1 prose and § 2 stay in the md as the sessions' log, never shown to MB. The six vol. 19 records got
  „## 0. Na start”: the proposal (moved from § 2) + 3 lines „Warto wiedzieć”. Template `ikonografia.md` has § 0; the panel
  is resizable (drag its left edge). SKILL.md step 5 says so.
- Biurko's formatted .md previews and the „To open” tidy-up: separate Code session (K77 and after).

*Trail: chat 21.11.2026; ikonografia records of the six texts § 2.*

## K77 — [general] Biurko: working .md files readable formatted in the page („Czytnik”); page v26 + store pushed (21.11.2026 21:12)

- **What MB gets:** a „Read” bar in each vol. 19 text's drawer (Tom 19: Uwagi (przekład), Uwagi (RIP), Ikonografia, and the
  text's other .md red paths), „Read Ikonografia” in each Kontaktówki row, and a small „read” after each .md in „To open”. A click
  opens the file formatted (headings, contents bar, tables, lists, links) in a panel inside Biurko; Esc or ✕ closes; „Copy path”
  copies the Mac path. No new tab (claude.ai refuses those). „To open” itself unchanged (MB 08.11.2026 rule kept).
- **How:** `desk/desk_sync.py` § Czytnik renders each file with srom-ikonograf `scripts/md_html.py` to `desk/czytnik/<path>.html`
  (31 files, 864 KB; source sha256 in the copy and on the row) and adds `docs` to texts / ikonograf rows and `read` to files rows;
  `desk/biurko_page.html` fetches the copy (fallback: framed). Staleness: the reader says "older than the file on your Mac:
  republish" when the copy's sha ≠ the row's. Republish rule: `desk/desk_push.py` docstring § Czytnik.
- **Done:** sync `problems=0 czytnik=31`; page published (version 26, with the 19.11 clipboard fix that was local only); store
  batch 28 writes (texts ×6, files ×11, ikonograf ×10, meta/sync) committed; read back: page, two copies and texts/PAH match.
  Tested in the browser pane on a local copy with the real bundle; not clicked on claude.ai (the pane is not signed in).
- Backup: `desk/backup_20261121/` (page, sync, push, the live page before). Depends on `md_html.py`, still uncommitted (K76).
- Note: the hosted Kontaktówki sheets (`kontaktowki/*.html`) were not republished; after K76's rebuild Biurko shows them "out of date".
- STATUS line proposed: `21.11.2026 21:12 [general] Biurko „Czytnik”: notes sheets, ikonografia.md and the .md files in To open read formatted inside Biurko (Read buttons in Tom 19, Kontaktówki, files bar); desk_sync renders desk/czytnik/, page v26, store pushed (K77). Backup: desk/backup_20261121/.`

*Trail: brief from the K76 session, 21.11.2026; desk_sync.py § Czytnik.*

## K78 — [general] Biurko round 2: „To open” tidied, Read on every .md there, Kontaktówka button in each text's drawer (needs Cowork: two red marks in STATUS.md) (21.11.2026 22:04)

- **To open** keeps only journal-wide files: MB-decisions.md, bijak-baxtalo.md, BACK-CATALOGUE.md, tom19_wydania_pl_lista.md,
  tom19_listy_do_autorow.md, each with a Read button. A red path under `srom-tlumacz|srom-produkcja/work/<id>/` of a vol. 19 text
  now sits in that text's drawer (Tom 19): .md as Read, others as file buttons (Pahulich_TEST.pdf, Tittel PTA pl_editions/,
  TPA-113_inventory.md). `desk_sync.py` § Czytnik („To open” tidy).
- **Off Biurko, files kept** (`HIDE` in desk_sync.py, with the reason): `pahulich_S1_komentarz.docx` (superseded 18.11.2026 22:12:
  the S1 comment is in the new master, STATUS TEST RUN session 1); `tittelpta_quotes_checklist.md` (superseded 13.11.2026: TPA-110
  merged into tom19_wydania_pl_lista.md, V19-105, R4). **Cowork:** remove the 🔴 before these two paths in STATUS.md (lines
  „S1 stays open” 18.11.2026 19:10 and Tittel PTA notes line); then their HIDE entries can go.
- **Kontaktówka** button next to „Word master” in each text's drawer (opens the sheet on the Mac, like the Kontaktówki tab).
- Page v27 published (czytnik/ copy of the checklist removed, MB-decisions.html added); store batch 27 writes (texts ×6,
  files 11 set / 10 deleted, meta/sync); read back: files 11 docs, texts/TPA has sheet, files, docs. Local browser test OK.
- Open for MB: TPA-113_inventory.md (03.11.2026, five unclear „Cygan” places): still needed, or drop it from Biurko?
- Done 21.11.2026 22:08 (K76 session's `ikonografia_view.py`): every `*/ikonografia/ikonografia.md` in Czytnik is rendered by
  `render_view` (§ 0 Na start, slots + candidates, § 6/4/3/7, § 5 last; its sha covers `kontaktowka.json` too); other .md stay on
  md_html. Classes styled in page and copies (.lg .sm .ty .an .psg ul.cand .dot.p1/.p2). Page v28; store 16 writes (texts ×6,
  ikonograf ×9, meta/sync); read back: copy sha = row sha for Pahulich and Davis, „Na start” and candidate lists present.
  Depends on `ikonografia_view.py` and `md_html.py`, both uncommitted (K76).
- STATUS line proposed: `21.11.2026 22:04 [general] Biurko: To open holds journal-wide files only, all .md readable; per-text files in each text's drawer with a Kontaktówka button; S1_komentarz and the TPA quotes checklist off Biurko as superseded (K78).`

*Trail: message from the K76 session (MB's round 2, 21.11.2026); desk_sync.py HIDE.*

## K79 — [general] Kanon v1.21: a web text's date only from the author; build.py no longer queries it (24.11.2026 02:40)
Answers Cowork's open question in C64's session (MB: "only print the date when the author gives it, we don't complete them").
- Kanon § 8.6, RULES.md, § 17 row 1.21 (also folds the two 24.11.2026 supplements of v1.20); T42 announces it.
- `build.py`: the query row "tekst w sieci bez pełnej daty publikacji" is gone (test_lookup flipped to assert none); `srom-produkcja/SKILL.md` step 3, `polish-original.md`, `srom-md.md` no longer send an editor to `lookup.py webdates` or `srom-undated`.
- Not removed: `lookup.py webdate/webdates` still exist (read-only; its `--csv` row still says "uzupełnić"); nothing in the pipeline calls them now — retire when MB agrees.
- For Cowork: cite "Kanon v1.21"; no `srom-undated` marking and no date-completion rows in new query sheets.

## K80 — [general] Biurko: vol. 19 rows were shown twice; desk_sync.py fixed, 8 store docs deleted (24.11.2026 02:46)
- Cause: the vol. 19 master CSV (`workspace/srom-produkcja/volumes/19/srom_master_v3.csv`, 24.11.2026 00:57) made `desk_sync.py` add one row per CSV article to the texts list, as it does for vol. 17 and 18. Vol. 19 already has its rows from STATUS.md, so the Tom 19 tab listed the texts twice: the CSV rows had Polish titles and empty drawers. Not caused by the Kanon v1.21 commits (8a81811, 35d3280), which touched no workspace file.
- Fix (MB's request, chat): `workspace/desk/desk_sync.py`, volume-CSV loop: a volume that already has rows from STATUS.md gets no CSV rows. The CSV still shows in the tab header ("master CSV: 8 rows", validator line). Sync: `texts_v19=6/6 … 19:8 … problems=0`.
- Store: texts/SROM-19-2026-001…008 deleted (one batch). Nothing else written. The bundle's only other change is PAH's notes-sheet reader hash, which the next push carries.
- desk_sync.py is your file: no copy here, the change is in place.

## K81 — needs MB: [general] [Pahulich] [Bijak] Review 24.11.2026: PAH-9 letter misses K75's two questions; K70 check; C57–C64 status; housekeeping (24.11.2026 18:40)

Review `_handoffs/review-24.11.2026.md` (afb299b). Tools green (SUITE ALL PASS 31/31, HANDOFF CONTRACT 35/35, termbase 46/0,
every draft balanced); Pahulich takes back and **builds PASS** on copies. For Cowork, in your usual ledger form:

1. **PAH-9 letter (needs MB; finding 1).** K75 (21.11) found two certain errors in Pahulich's sources; the letter, finalised 22.11
   05:40 (`workspace/srom-tlumacz/tom19_listy_do_autorow.md` § 1, attachment `workspace/srom-tlumacz/work/pahulich/pahulich_queries_for_author.docx`),
   has neither. Before it is sent: draft K75's questions 12 (Thomasius, n. 84: Lewy's paraphrase, not a quotation) and 13 (Browne,
   n. 83: 1658 p. 403, not 1646) into the letter for MB to edit; update S9 [PAH-4] in `workspace/srom-tlumacz/work/pahulich/pahulich_uwagi.md`
   (no Latin original to translate); add a Browne S-item. A ledger item for MB: "add the two questions: yes / no / reword".
2. **K70 (needs MB; finding 4).** One look at the review header in `12_Bijak_work.indd` (built 23.11 from `SROM_szablon_v3.idml`):
   does it carry *Recenzja NAGŁÓWEK*? An errand item on Biurko. The same session's lesson (a vol. 18 template with „Cambria (TT)”
   breaks `srom_style_setup.jsx`; start from the v3 template) is a tool lesson: cheapest route is one line in srom-produkcja
   `references/indesign.md` (C-item, or MB says leave it in `lessons.md`).
3. **Status lines (finding 3):** K70, K73–K81 have none in `cowork-to-code.md`.
4. **`ws2.json` at the top of Redakcja (needs MB; finding 5):** a Wikisource search dump from 19.11 („Molier”); archive to
   `workspace/_archive/` on MB's yes.
5. **srom-naczelny (MB; finding 8):** its preflight line expects `SUITE ALL PASS 29/29`; now 31/31. At the next upload.

Done here: backup `BACKUP OK srom-20261124-1836.tar.gz: 8279 paths`; `workspace/gen/tidy.py --apply` (Pahulich
`pahulich_pl_import.md` → `_archiwum/pahulich_pl_import~2.md`, 4 tags, 4 `_uwagi.docx` re-rendered; dry run after: all "=").

**Status of C57–C64 from Code** (finding 2: since 19.11 Code's answers went into your file; collected here):
- C57: done (K72).
- C58: done — item 1 c9b1eef, items 2–3 1313ffe; SUITE ALL PASS 31/31. The three `(C58)` lines in `rip-pitfalls.md` § INJECT can go.
- C59: done — committed 5746083 (`rip-pitfalls.md` § INJECT).
- C60: no change needed (your C64); superseded by Kanon v1.21 § 8.6 (35d3280, K79).
- C61: item 1 ceee8c9; item 2 your C64, committed 8a81811; item 3 afd1f96.
- C62, C63: done — ceee8c9; folded into Kanon v1.21 (35d3280).
- C64: committed 8a81811.

*Trail: review 24.11.2026 findings 1–8; K70, K75, K79; C57–C64; PAH-4, PAH-9.*

## K82 — [Bijak] K70 closed: MB confirmed Recenzja NAGŁÓWEK in InDesign (24.11.2026 18:50)
MB (chat): in `12_Bijak_work.indd` the review header carries *Recenzja NAGŁÓWEK* (Paragraph Styles panel). K70 is done; K81 item 2 needs no errand item (the Cambria lesson still to route).

## K83 — [general] One notes sheet per text (MB, chat 25.11.2026; 25.11.2026 21:27; commit 33ad4eb)
MB reads one sheet per text, laid out by what he does with it: workspace `srom-produkcja/work/<id>/<id>_uwagi.md`, started at RIP and kept by every later stage (TRANS no longer writes `srom-tlumacz/work/<id>/<id>_uwagi.md`). Open items only; closed ones go, with date and reason, to `<id>_uwagi_log.md` beside it (not on Biurko). Format: srom-produkcja `references/uwagi.md` (1 for the authors, in their language, paste-ready; 2 MB's open items in short; 3 FYI register). No separate `<id>_queries_for_author.*`. `tlumacz-draft_check.py --marks` reads sheet + log there when the text has no srom-tlumacz sheet. Model: Davis (done). Other vol. 19 texts still have two sheets: merge each the next time a session touches it, or on MB's "odśwież uwagi <text>". Biurko (v38): one "Uwagi" button per merged text; reader has Copy per section and Copy all (formatted, for Word or e-mail); item numbers in a sheet open their Biurko item. Workspace `CLAUDE.md` § Questions for MB carries the rule.

## K84 — [Tittel PTA] Ikonografia, second pass (srom-ikonograf, MB chat 25.11.2026; 25.11.2026 21:55)
MB asked for other angles: whole book, Tittel 2022 (Nomos, „Von der »Zigeunerwarntafel« zum Verbrecherbild”), the cut 2.3. Read all three. Added 7 rows, 2 slots (S16 warning plates; X3² Götz camp, extension from the cut 2.3) and SLUB Dresden copies of Weissenbruch as alts on S5²-a–d (Public Domain Mark, plates flat; settles doubt 5). Proposal: S16-a (Andree 1911, the Harburg/Nördlingen plates „Jauner u. Zigeiner Straff”, free) to główne; S16-b (Graz plate, Joanneum permission) and X3²-a to dodatkowe. 76 rows, 19 slots; 10 główne, 9 dodatkowe; 0 chosen. Horkheimer/Adorno themselves: nothing that holds (record § 5). Cross-marks added on Pahulich S2-h and Davis S28²-a. Status line for STATUS.md, Tittel PTA: `Ikonografia: 0/8, 0 permissions pending (second pass 25.11.2026: +7 rows; S16-b would need UMJ Graz, S16-c Stadtmuseum Nördlingen)`. Record 🔴 `srom-produkcja/work/tittelpta/ikonografia/ikonografia.md`. Lead for TPA-107 (author letter, optional): her own photographs of the Nördlingen/Graz plates or the BGH 1956 „Abdruck der Urteile” page (n. 6).

## K85 — [general] Letters: ask only for what people can have; read the item's record first (MB, chat 26.11.2026; 26.11.2026 17:35)
Two lessons from the Davis and Turda drafts (26.11.2026), now rules:
1. Ask an author for their own photographs only of documents the notes cite from an archive, never from a printed edition (the Davis list named four documents cited via Heiczinger 1978, Czoernig 1857, Nelson 2002).
2. Before drafting any letter about an item, read everything we hold on it (the `kontaktowka.json` row; `ikonografia.md` § 2, § 3, § 5, § 6; `zgody.md`; the notes sheet), ask only what that leaves open, and say what we have (the Turda draft asked for the source and a scan already on the S22-h row). Also: read the holder's own terms on the item page before asking anyone how to handle an item.
Where: srom-ikonograf `references/rights.md` § Letters, new "Before any letter" + the Author template; `SKILL.md` steps 1 and 7 (uncommitted until MB's yes). srom-author-letters (a Cowork plugin, no copy in this repo): amended copy `_handoffs/srom-author-letters_SKILL_for_upload.md` (§ 1 Gather: two bullets; the follow-up illustration line). **Needs MB:** upload it to replace the plugin's SKILL.md.
Note for Cowork: on MB's word in chat, this Code session also wrote in `workspace/` (outside Code's usual limit): `korespondencja.tsv` rows DAV-101 and DAV-110 (sent 26.11.2026), both off `MB-decisions.md`, DAV-107 note (MB wants some photographs with faces; organisations, not individual descendants), STATUS Davis line and milestone row, `srom-produkcja/work/davis/ikonografia/listy-do-autorow.md` (letters 2 and 3 marked sent). Backups in `workspace/_archive/20261126/`. `desk_sync.py`: problems 0; Biurko not pushed.

## Status of C68 [general] (28.11.2026 00:29)
- C68 done: committed `d66ebe9`, pushed; suite 31/31. GEN-147 closed on MB's word (upload done).

## K86 — [general] `_ibidem.jsx`: the apply step was faulty, fixed (30.11.2026 05:17)
Commit `f78f7fb`, pushed; suite SUITE ALL PASS 31/31. The old script, on "yes, apply": a note with "Ibidem" mid-text came out doubled, and retyped notes had stray italics. Now only the "Ibidem" words are replaced; a note edited by hand is not offered. Tested in InDesign (hidden template copy, Paszko *Od Cygana do Roma*: 27/27 notes equal the full form with italics, post-import 0 local formatting). The 11 `_ibidem.jsx` already in `workspace/*/work/*/build/` were re-rendered from their own note data (nothing else in those folders changed). A layout where the old script applied changes should be checked note by note: found so far only `srom-produkcja/work/pahulich/test_sklad/` (a test). C69 not touched.

## K87 — [general] "korekta" (proofreader copy) is now a written procedure; aliases in `2. Output/Word/korekta/` (30.11.2026 14:26)
When MB asks for the korekta / proofreader copy: srom-produkcja SKILL.md "Korekta" (from what the Word master holds now; `build.py --proof` into `build_korekta/`, report Errors none, copy to `work/<id>/<id>_korekta.docx`). `output_sync.py` aliases those copies into `2. Output/Word/korekta/` (not for dropped texts; nothing to add by hand). The word "korekta" is now in the skill's description.

## K88 — [general] korekta copies carry author, title and any abstract (30.11.2026 14:39)
`build.py --proof` takes `--front <id>_front_pl.md` (only `# Tytuł` required; abstract and keywords printed when present) and `--author "…"`; they go above the text of the proofreader copy only (refused without `--proof`), and a korekta built without them is warned in the report. For a Polish original, write the front file in `work/<id>/` (SKILL.md "Korekta"). The three existing copies have the block.

## Status of C69 [general] (30.11.2026 15:09)
- C69 done: committed `8396a48`; suite SUITE ALL PASS 31/31. (1) A working copy with cleared properties is recognised by its SROM styles, citation tokens or a new custom property `SROM-robocza` (written by `export_work.py` from now on); the report says which. (2) `docx_in.py` accepts tracked changes in the XML before pandoc; test with deleted paragraph marks beside footnote references. Checked on Paszko’s returned file (scratch copy): body 2117/2117 and notes 132/132 words, same order as the accepted XML, no escaped tokens, no body text in notes. Workspace not touched; neither workaround is needed now.

## K89 — [general] new skill srom-ghostwriting: editing a weak draft with its author, in rounds (30.11.2026 23:55)
`srom-produkcja/.claude/skills/srom-ghostwriting/` (linked in `.claude/skills/` and `~/.claude/skills/`): after srom-zizek `deep` (*poprawki zasadnicze*), the author's text goes back as tracked changes with short comments keyed to the letter's numbered points, in two or three rounds. Round 1 keeps 70–75% of his words (measured: `scripts/build_redline.py <spec> --stats`), fixes only the worst parts, inserts no footnotes, holds small points for round 2, and states as fact only what the session checked. Written from Pawęzka's three edits (v1 49% kept, v2 95%, v3 73% = the model; MB, chat 30.11.2026). `build_redline.py` moved there from workspace `srom-produkcja/work/pawezka/redakcja/` (copy removed; the three Pawęzka specs build with it, v3 byte-identical); test `test_ghostwriting.py`. Pointers in srom-zizek SKILL.md and polish-original.md.
For Cowork: srom-naczelny is uploaded by MB and not in this repository; its routing table needs one row: "weak draft, edit for the author in rounds → srom-ghostwriting".

## K90 — [Paszko] Ibidem script restores after reflow; "(por. ibidem" lower case; Kanon § 6.1 Samudaripen (01.12.2026 16:36)
Commit `2a6b539`; suite SUITE ALL PASS 32/32. From the author's proof remarks (MB, 01.12.2026).
1. `_ibidem.jsx`: the 05:05 run retyped notes 5, 13, 18, 22, 27, 31 of *Od Cygana do Roma* in full at page turns; MB's later
   layout took them back under their predecessors, and a rerun said "ok". Now it reports BACK TO IBIDEM and restores on apply.
2. `build.py`: "(por. [@key])" printed "por. Ibidem" (the bracket hid the lead-in); now "por. ibidem" (Kanon § 7.3).
   Only paszkoroma is affected in vol. 19 (9 places).
3. Kanon § 6.1 (1.21, uzup. 01.12.2026 (2)): Samudaripen in the editors' own text; the author's term kept in the author's
   text and in translations, only variant spellings unified (Porrajmos → Porajmos); all roman. No vol. 19 source has
   Samudaripen, so nothing was swapped and nothing needs reverting.
For Cowork: (a) `workspace/srom-produkcja/work/paszko/paszko.md`: delete note 13 (`[@godlewska2025]` after the book's title,
redundant since note 11 cites it in full; MB deletes it in InDesign too); (b) rebuild paszko and paszkoroma
(`build.py … --out build/`) so their `_ibidem.jsx` carry the new code and paszko's note count is 22; (c) MB then runs
both scripts on the final pages and answers "yes".

## K91 — [Paszko] *Od Cygana do Roma*: closing comma, p. 287 (01.12.2026 16:52)
Author's proof remark (MB, 01.12.2026). `workspace/srom-produkcja/work/paszkoroma/paszkoroma.md`: "Jej istotny walor, a zarazem
wkład do badań romologicznych**,** stanowi połączenie…" (the inserted phrase opened with a comma is closed with one). MB adds it
in InDesign. Porajmos stays: the author wrote "Porrajmos", the spelling was unified (Kanon § 6.1); no change to Samudaripen.
Also from K90: the 05:05 PDF (`workspace/_archive/20261130/`) shows notes 5, 13, 18, 22, 27, 31 each opening a page; in the
16:24 PDF each closes the page before. The retype was right at 05:05; the later reflow made it wrong.

## K92 — [general] Ibidem also at the top of a page: the same-column rule is gone (01.12.2026 17:00)
Commit `ff59931`; suite SUITE ALL PASS 32/32. MB, 01.12.2026 (Kanon § 7.3, 1.21 uzup. (3)). `_ibidem.jsx` no longer checks
the layout: on a layout made before today it only puts back an Ibidem an older version retyped in full (`BACK TO IBIDEM`),
so the rebuild asked for in K90 (b) gives paszko and paszkoroma that script; texts laid out from now on need no Ibidem run.
Other vol. 19 texts already in InDesign (Bijak, Pahulich): rebuild their `build/` too and MB runs the script once.

## K93 — checkup 01.12.2026 [general/Pahulich] (01.12.2026 22:40)
- Review: `_handoffs/review-01.12.2026.md`. C65 done here (Cambria line in srom-produkcja `references/indesign.md` § The clean template; suite 32/32). C66 done (2a201be, answered in your file). C67, C70, C71, C72 seen (status lines, no Code work). C69 still open.
- For Cowork: Pahulich master `pahulich_robocza.docx` lacks marks S1, S8, S10, S11 (draft_check 7≠11) — restore or record why; run SYS-103 (GS check, due ≈01.12).

## K94 — tidy: a checkup for records and Biurko [general] (01.12.2026 22:41)
- New `_handoffs/checkup/TIDY.md` (MB, 01.12.2026: "tidy", "porządki", "clean up Biurko"): the drift and clutter the tool checkup does not look at. Scan: `workspace/desk/desk_sync.py --tidy` (read-only; "- MB:" lines against the ledger, dated lines under the wrong text, dead red paths, "To open" over five files, letters outside their text's file, stale or unasked Word v2, loose files nothing cites) plus `gen/tidy.py`. Routed from workspace `CLAUDE.md` § Start of every session, step 7, and from `checkup/SKILL.md`'s description. First run 01.12.2026: 29 findings → 1 left for MB.

## K95 — re C73 [general/Steiner] standing rulings in skill text; setup.sh pandoc line; same-author keying check (01.12.2026 23:50)
Suite SUITE ALL PASS 32/32 (test_check 110/110).
1. Done: one sentence each in srom-tlumacz `SKILL.md` step 5, srom-tlumacz `references/outputs.md` (`_uwagi.md` skeleton) and srom-produkcja `references/stages.md` (RIP output), pointing to workspace `CLAUDE.md` § Standing rulings (R1–R8). Wording keeps R1–R6 closed: what they settle gets no item; what they name as always asked (author letter, Polish-edition checklist, a choice with no recommended option) stays an item. STATUS § For the skills: tick the line.
2. Done: `setup.sh` runs `hash -r` before printing the pandoc version. Not re-run on a fresh VM (syntax checked only): Cowork's next first run will show it.
3. Done: `check.py --keyed` now fails a work dropped from a same-author list that the original cites by bare quoted short titles (“Zarys”; “Cikánské varovné tabule z Nových Hradů”): a quoted string opening exactly one uncited work of an author already cited in the note. Three tests (all keyed OK; last dropped; middle dropped). Steiner: `check.py --keyed` CHECK OK, `mutate_keyed.py` MUTATIONS CAUGHT 40/40 (was 39/40). Limit: a quote shorter than 5 letters or one that opens two works of that author is not read.

## K96 — [Pahulich] ikonografia: final selection and author review page (02.12.2026)
1. STATUS line for Pahulich (replaces the „Ikonografia: 9/8 chosen …” line): `Ikonografia: 10 główne + 21 dodatkowe / ≈15 target, 8 archiwum (MB chat 02.12.2026); 0 permissions pending (print files not downloaded); author review page updated to the 31 images, same link https://claude.ai/artifact/ENjVMfghwLFwfPd7ngJ8Mo (shared by link; MB sends it); record srom-produkcja/work/pahulich/ikonografia/ikonografia.md.`
2. MB's decisions (chat 02.12.2026), recorded in the record's § 3 note: S9-d (Kant 1777) printed only in Tittel PTA (S8-a there); S7-h kept in Pahulich as dodatkowe, the text it prints in (Pahulich or Davis S10-d) settled once Davis picks; S21-d before S21-a, S21-a kept until a print-size copy of S21-d is traced.
3. Skill change (C-item, not committed): srom-ikonograf printed target 8 → about 15 for an average article (MB: vol. 18 averages ≈15); dodatkowe reserve 3–8 → 5–15 (`SKILL.md` step 2 and step 5, `references/patterns.md` § 1). `workspace/gen/author_review`: optional `citeLine`, and a non-numeric note shows as given — Pahulich's original is author-date, so the page now gives her citations, e.g. „(Fraser 1992, 130)”, not SROM's converted note numbers (the 30.11 version showed those as „your note numbers”).

## K97 — [Ndiaye] ikonografia: picks for ≈15+ in print and author review page (02.12.2026, revised the same day)
1. STATUS line for Ndiaye (replaces „Ikonografia: 0/10 chosen …”): `Ikonografia: 22 główne + 18 dodatkowe / ≈15+ target, 5 archiwum, S34-a held (MB checking) (Code at MB's request, revised after MB's notes 02.12.2026); 1 permission when printed (Galleria Borghese, S3-a); author review page https://claude.ai/artifact/FVap7mjqBrzsDLwpHCPg8R (40 images; shared by link).`
2. MB's notes recorded (record § 0, sheet rows): S3 one pair only (full figures or heads); S4-a archived; S5-a in place of the author's fig. 2 (S2-a dodatkowe; S2-b = S2-a, archived); S6-a główne; S8-b back as dodatkowe; quote pages over title pages (S7-a, S8-a, S8-c); S16-d found (Charpentier's „Entrée des Mores”, leaf f107, p. 57) and główne; S19-b, S23-f replace S19-a, S23-d; S14-a, S20-d, S22-e (title page f9), S25-a, S27-a, S21-a added as dodatkowe; S21-f archived (§ 6.25).
3. For the Ndiaye letter and notes sheet (R1, not a question): Rabel's drawing dated 1632 by BnF and Louvre (text: 1631); Head's quotation is in the 1688 abridgement p. 5 (the 1679 *Life and death of the English rogue* lacks it), so „1679” in the text is a slip. Record § 6.1, § 6.5.
4. Doubt § 6.8: the text's „Vouet 1620” is likely Ottawa (S5-b), not S5-a (Barberini, c. 1617); the review page asks the author.
5. S33-b (Gil Vicente): MB paged both BNP editions (02.12.2026, Gemini notebook): „Auto de hũas ciganas”, 1562 ff. CCXXVIv–CCXXVIIIr, 1586 ff. 253r–254v; no woodcut of Roma. Recorded (row, § 6.17, marked unverified by us); no further search.
6. Skill change, ikonograf lessons of this run (not committed; suite SUITE ALL PASS 32/32): new `scripts/recv.py` (Gallica images from Code via the browser pane, after MB's Cloudflare tick); `SKILL.md` (table row; author review page: no upscaling, ask the author only what no record settles); `references/sources.md` (Gallica row; paging an unindexed volume; OpenEdition; IA fold-out plates); `references/patterns.md` (principle 4: quoted page before title page; Ndiaye case). SKILL.md and patterns.md also carry K96's uncommitted Pahulich change.

## K98 — [Tittel PTA] ikonografia: revised proposal under the ≈15 target; skill lessons (02.12.2026 23:03)
1. STATUS line written by this session (Tittel PTA section, 02.12.2026 22:55): MB's tentative picks as `pick`, Code's proposal as `rec` (15 in print, 19 reserve); new rows S11-e, S14-e (Macbeth, *A Lincolnshire Gang*, *The Graphic* 1876), X1²-f (Durheim plate XXXVII).
2. MB (chat 02.12.2026): the Gießen execution plate stays in both sheets for now (Tittel S5²-b, Pahulich S2-j), rows and both records' § 6 say „w obu do decyzji”. Decision item **TPA-121** entered in `workspace/MB-decisions.md` by this session (table row and section; next free TPA-122).
3. Skill change (commit below; SUITE ALL PASS 32/32, IKONOGRAF 33/33): `patterns.md` principle 2 (striking images weigh more in a text of documents; author portraits only in context), 4 (a quotation across a page break is one composed image; check page order and breaks in the OCR), 8 (extensions also tell what the article had no room for), case Tittel; `SKILL.md` (IA full-text search works by curl from Code and finds period pictures through reviews and adverts; an image kept in two texts; check MB's paste against his earlier rulings, tentative picks as `pick` beside a revised `rec`; albums shown by an inner image, not the cover); `sources.md` (Commons PDF-page thumbnails and widths, `sim_` periodicals, *The Graphic*); `kontaktowka_build.py`: a row with no `thumb` takes `miniatury/<id>.jpg` when it exists, with a test.

## K99 — [Tittel PTA/Pahulich] TPA-121 decided: Gießen plate to Tittel; Tittel author review page (02.12.2026 23:29)
1. MB (chat 02.12.2026): Tittel S5²-b gets the Gießen execution plate (główne); Pahulich S2-j → archiwum and out of the Pahulich review page (republished, same link, 30 images). TPA-121 removed from `workspace/MB-decisions.md` (row and section) by this session; STATUS lines written by this session (Pahulich ikonografia line, which also takes in K96.1; Tittel PTA dated line).
2. Tittel author review page: https://claude.ai/artifact/C1jg6PUkuPk9xzYgJLbT4s (31 images: MB's 10 + 20 picks, plus S5²-b and S8-a by his rulings; S10-f out, dlc.mpg.de bot check). Private until MB shares; it names section 2.3, so it goes with or after the TPA-107 letter. `review_url` in the rows file, sheet rebuilt.
3. Biurko: desk_sync 23:27 problems=0; store written only for ikonograf/tittelpta, ikonograf/pahulich, texts/TPA, texts/PAH, plus the two ikonografia reader copies. **Not a full push**: meta/sync is still 02.12.2026 15:16, so the ledger changes of later sessions (K96–K98 era) are not on Biurko yet; the next Cowork sync should do a full push.

## K100 — [general] image tagging in srom-produkcja INJECT (06.12.2026 02:18)
1. New (commit 42c7003; SUITE ALL PASS 33/33): "assets / illustrations / photo tagging" = a fresh InDesign file of an article, no images, a marker `{tier code}` + square where each picked image goes. srom-produkcja `references/image-tagging.md`; `scripts/image_tags.py` (spec `work/<id>/sklad/tags.json`; `--check` runs anywhere, the build needs InDesign on the Mac). It never overwrites an .indd.
2. Fixed with it: `_postimport.jsx` run headless could read the document the editor had open (it followed the cursor).
3. The Pahulich and Tittel PTA files of 05-06.12 were made with per-article scripts in `srom-produkcja/work/{pahulich,tittelpta}/sklad/_work/uklad/`, now superseded: do not run them (Tittel's would overwrite MB's working file).
3. Correction (06.12.2026 02:18): the image-tagging commit is 304a719, not the hash in point 1.

## K101 — [Pahulich/general] S3-c corrected; assets download mode in srom-ikonograf (06.12.2026 02:22)
1. [Pahulich] S3-c: the Internet Archive scan shown as Moncada 1619 was a later reprint. Replaced by the 1619 first printing (La Laguna, k. 13r of „Expulsión de los gitanos”) on the sheet, in `srom-produkcja/work/pahulich/ikonografia/ikonografia.md` (§ 6) and on the author review page (republished, same link). STATUS line for Pahulich: please add. Open: La Laguna's shelfmark and rights statement.
2. [Pahulich] Print files downloaded (MB, 06.12): `Redakcja/2. Output/Illustrations/Pahulich/`, with `download_log.md` for the better copies not had. The record's „print files not downloaded” is out of date.
3. [general] New: „assets / illustrations / photo download” (srom-ikonograf § Assets download, `references/download.md`, `scripts/assets_download.py`). Run on the Mac; from Cowork hand it to Code.

## K102 — [general] new skill srom-konteksty (08.12.2026 04:45)
1. New (commit ebe9ce4; SUITE ALL PASS 33/33): `srom-konteksty` writes SROM's editorial text in the voice of „Konteksty. Polska Sztuka Ludowa”: block and issue names first, then titles, abstracts with keywords, author notes, CFPs, editors' introductions, page copy. Triggers: „jak Konteksty”, „kontekstami”, „przepisać/przepisz” (a title, block name, abstract), „nazwa bloku”, „tytuł numeru”, „abstrakt”, „CFP”.
2. Corpus in the skill (`corpus/`): all 91 Konteksty tables of contents 1947–2026, 381 block headings, 3,875 titles, 1,083 Polish abstracts. Refresh on the Mac with `scripts/refresh_corpus.py --fetch` (Konteksty's servers, 2 s pacing).
3. It names a block; srom-zizek still decides what is in it. Termbase HOUSE rows and srom-kanon win over any Konteksty habit.

## K103 — [general] vol. 19 title: `tytul.md` and a Biurko tab „Tytuł 19”; srom-konteksty row for srom-naczelny (08.12.2026 05:32)
1. New: workspace `srom-zizek/volumes/19-2026/tytul.md` (title and subtitle candidates, epigraphs, sources checked at origin; MB's open points in its § 5). Pointer added at the end of `brainstorm-sheet.md`. No ledger item filed: the Polish title is MB's to decide (Standing rulings, "always asked"); open one under V19 if MB wants it on Teraz.
2. Biurko (MB's request): a tab „Tytuł 19” after Tom 19 shows a read-only copy of `tytul.md` (`desk/czytnik/srom-zizek/volumes/19-2026/tytul.html`). Published by Code at version 1796704298-505e (index.html + that file, patch). Local `desk/biurko_page.html` carries the same change: republish from it as usual. `desk_sync.py` does not render this copy (not in its set): after `tytul.md` changes, re-render it the way `cz_doc` does and republish that file.
3. srom-naczelny: at its next upload, one row in the file table: "srom-konteksty | `srom-konteksty/` | Konteksty-style naming and editorial copy: block and volume titles, article titles, abstracts, CFPs, introductions" (K102).
4. Correction (08.12.2026 05:43): version 1796704298-505e broke Biurko (no RENDER entry for the new tab: every other tab stopped loading). Fixed in 1796704945-818f (`RENDER.title19`); local `desk/biurko_page.html` has the fix. Tittel 2020 dropped from `tytul.md` (out per the archive); copy republished at 1796705001-cd11.

## K104 — [Davis/Ostendorf/Pahulich/Tittel PTA] kontaktówki: Davis re-evaluated, cross-text clashes settled, Ostendorf reworked (09.12.2026 01:13)
1. [Davis] Proposal re-run under the ≈15 target and the text-page rule (records § 0): 14 główne, 15 dodatkowe. STATUS line: `Ikonografia: propozycja 09.12 (14+15); wybór MB czeka`.
2. [Pahulich/Davis/Tittel PTA] Clashes settled on the sheets (`pick: x` with `also`): Pahulich S10-e → Davis S1-a (MB 08.12), Pahulich S7-h → Davis S10-d, Pahulich S1-e → Tittel PTA S3-a; Davis S5-c not printed (plough motif in Pahulich Il. 13); Davis S28²-a yields to Tittel PTA S16-b. Pahulich's layout of 07.12 is unchanged.
3. [Ostendorf] MB's choice of 09.12 recorded as `pick` (10 + 9; S8-c and S4-f archived); revised proposal in `rec`: 15 główne, 10 dodatkowe, incl. new S32-c (Witkiewicz, „Henryk Sienkiewicz w puszczy kaktusowej”, MNKi/S/204, public domain; print file to request from MNKi). STATUS line: `Ikonografia: wybór MB 09.12 + propozycja (15+10); S32-c plik z MNKi do zamówienia`.
4. [general, vol. 18] FYI for MB, no item: vol. 18 Ostendorf p. 35 credits Rousseau's *Śpiąca Cyganka* to the Metropolitan Museum of Art; it is MoMA, 646.1939 (Ostendorf record § 6).
5. West Ohueri not re-run (MB: later). Backups: `workspace/_archive/20261209/kontaktowki_before_clashes/`.

## K105 — [Ostendorf] needs MB: OST-100 can close; S1-b passage found; S13-b weighed out; NPG number of S25-c (09.12.2026 16:30)
1. OST-100: all three pages opened and saved by MB on 09.12 (S28-a Cherokee Phoenix p. 3; S30-c The Native American 10.03.1838; S7-a Schmidl, scan 18). Proposed: close OST-100. One remainder, a new small item if MB agrees: S7-a at print resolution (MB's PDF of the volume holds viewer-size images, 1210 × 1500; the WLB single-page download at full size, or an order from WLB). The other five newspapers of n. 49–53 (S30-c) were "save what you want": optional.
2. S1-b: Pasqualigo's sentence found in the Itinerarium 1508, fol. LXXX r (IA leaf 194; MB's file): „cinganis non sunt absimiles”. Row now shows that page; `rec` 2, a stronger documentary page than S1-a (Biddle 1831). Copy in `pliki/_kandydat_S1-b_Itinerarium-1508_k-LXXX.jpg`. Holder BNCR Roma, shelfmark open.
3. S13-b (El Gíbaro 1849): pp. 23–25 checked, no jíbaro type pictured, no „gitano” in the whole book; kept, not proposed. LoC jíbaro photographs weighed and left out (record § 5, reason given).
4. Question for MB (record § 6): S25-c Carew mezzotint, MB's file is `D1226.jpg`, the row and metryka say NPG D1227. Which number is on the NPG licence?
STATUS line unchanged in substance: `Ikonografia: wybór MB 09.12 + propozycja (15+11); OST-100 do zamknięcia (S7-a: plik do druku z WLB)`. Backups: `workspace/_archive/20261209/ostendorf_ikono_before_S1b_S13b/`.
5. Addendum (MB 09.12.2026): S1-a retired (`pick: x`), S1-b takes its place among dodatkowe. S25-c: NPG holds two impressions; MB's licence and file are NPG D1226; row and metryka corrected (question in 4. answered, no item).

## K106 — [Pahulich/general] Ibidem and short-form glitches: causes fixed in the tools; Pahulich rebuilt; notes back into InDesign by script (d0bcf28) (09.12.2026 19:33)
1. Causes (MB's n. 19–22 and 80–81): (a) RIP keyed the author's bare "(Ibid.)" after "(Ibid., 309)" as the whole work, losing the page (cite_map); (b) the build judged Ibidem with the translator's notes still in the numbered sequence, so a * note between two citations of one work blocked it; (c) no short titles in Pahulich's refs (and Ndiaye's), so every later note repeated the whole title; (d) a short title ending "…" printed "…." at the end of a note (also West Ohueri, Tittel PTA).
2. Fixed in d0bcf28 (suite 33/33): cite_map carries the page over a bare Ibid.; check.py --keyed flags one keyed without it; build.py judges Ibidem on the numbered series; a short-title check (subtitle without title-short, or a cut without "…": error in a final build, warning in --draft; Davis 67, West Ohueri 30, Paszko 16, Tittel PTA 8, Bijak 2, Ndiaye 47 missing will meet it at their next final build); no stop after a closing "…"; new per-article `<stem>_przypisy.jsx` (compares the layout's notes with the build, retypes on request). Kanon 1.21 uzup. 09.12.2026 (§ 7.3, § 7.1).
3. [Pahulich] Master `srom-tlumacz/work/pahulich/pahulich_robocza.docx` 527733e0… (3 locators: n. 22, 23 s. 309; n. 119 Federici s. 64; previous → `_old10`), md re-imported (IMPORT OK, pair CHECK OK), refs.json via refs.py with 41 short titles (5544400f…), refs_tlum 5 short titles, frozen `src/refs.json` + manifest refreshed; final build PASS in `srom-tlumacz/work/pahulich/build/` (old in `workspace/_archive/20261209/pahulich_build_before-K-ibidem/`): 78 notes differ from the layout's build. Caption Il. 3 (S3-f, p. 7) in `podpisy.md`; later Il. +1.
4. needs MB: V19-108 (translated titles in brackets) in the ledger. Biurko not synced from this Code session.

## K107 — [Pahulich/general] V19-108 decided (a); Kanon example and "cyt. za ibidem"; _ibidem.jsx retired; Pahulich layout notes retyped (3984298) (09.12.2026 20:07)
1. MB, chat 09.12.2026: V19-108 (a), no translated titles in brackets in notes or bibliography (Kanon 1.21 uzup. 09.12.2026 (2), § 4.3; srom.csl no longer prints `original-title`). Ledger item removed. Bijak's `raiska2025` loses its gloss at Bijak's next build.
2. Kanon § 7.3: "…" only after a truncated title (the example *Cyganie na polskich drogach* is a whole title); "cyt. za" is a lead-in, "Cyt. za ibidem, s. 129". Also fixed: "[Zob. @key]" printed "Zob. Ibidem". Authors' Kodeks PDF rebuilt (`workspace/gen/wskazowki/`, old copy in `workspace/_archive/20261209/kodeks_before-shorttitle/`): MB to upload it to the site.
3. `_ibidem.jsx` retired (no layout step for Ibidem since 01.12.2026); `install_scripts.sh` links `_przypisy.jsx`. The old soft query row for missing short titles is gone (the build check replaces it).
4. [Pahulich] `sklad/Pahulich_t19.indd`: 84 notes retyped from the new build, all 146 now equal it, 43 pp., no overset. STATUS line written. Biurko not pushed from Code.

## K108 — [West Ohueri] Ikonografia v2: sheet cut to 10 + 6 under the new limit; news-portal finds dropped; Hoxha, Vatra, Zog added (13.12.2026 03:55)
1. MB, chat 13.12.2026: redo under the ≈15 limit, scaled to the shorter text; drop unverifiable news-portal finds; search Hoxha (propaganda, among the people) and public-domain Vatra. Record and sheet: 🔴 `srom-produkcja/work/westohueri/ikonografia/` (v1 in `_archive/20261213/`); MB's copy `2. Output/Kontaktowki/Kontaktowka - Westohueri.html`.
2. Proposal 10 główne + 6 dodatkowe (55 rows, 20 slots). Removed: S14-b, S14-d, S15-a, S15-b (slot S15 gone; no free protest photo found, § 5). New: S9-c Vatra band at Vlorë 1920 (Arkiva Digjitale Shqiptare, CC BY-SA); S7-d/e Noli's *Historia e Skënderbeut*, Vatra, Boston 1921; S20 Zog's royal flag with Skanderbeg's helmet (AQSH f. 2635) and the 1937 jubilee block; S21 Hoxha from the 1978 album *Gju më gju me popullin* (Krujë 1968 under the Skanderbeg statue; Tropojë 1970; Shkodër 1967; Burrel 1952).
3. Ikonografia line for STATUS (West Ohueri): `Ikonografia: v2 proposal 10+6 (13.12.2026), 0 chosen; permissions to ask once chosen: AQSH (S21, S20-a), QMKSH/Teatri Kombëtar (S10-b), the author (S16-a)`.
4. Rights reasoning recorded in § 0 and § 6: Polish quotation right (art. 29) rather than US fair use; Polish freedom of panorama (art. 33 pt 1) covers S11-a. No ledger question raised; nothing committed.

## K109 — [general/Tittel PTA/West Ohueri] New skill srom-przeglad-skladu; srom-naczelny upload copy needed; K108 committed only now (14.12.2026 17:12)
1. Committed today (suite 33/33): `741d991` new skill **srom-przeglad-skladu** (review of MB's provisional layout: what to
   add, drop, downgrade or move, image/text balance; on request a reworked `<name>_CODE.indd` copy; read from
   `$P/srom-przeglad-skladu/`; its InDesign scripts need the Mac, the critique works from the layout PDF and the record);
   srom-ikonograf patterns § 4 „The quoted page is a false friend” and § 14 (balance of the whole), step 5 points to them;
   srom-podpisy: MB's frames are the master, dummy captions copied from other images, labels over paraphrase, page
   references re-checked, `--indd` beside a `_CODE` copy. `9dfd561`: two of those rules withdrawn on MB's word (no
   "crop can be blown up" criterion; no hard rule to quote a press article around an engraving: MB asks case by case).
   `6f49d1d`: assets named `<code>_<original name>` (MB 14.12.2026; left uncommitted since 14.12 01:03) and the author
   review page's "what to look at" (MB 13.12.2026). `850c263`: Kanon v1.21 uzup. 14.12.2026, § 7.3 (T44).
2. For Cowork:
   a. srom-naczelny upload copy: `workspace/srom-naczelny_SKILL_for_upload.md` from the installed skill (01.12.2026), the
      routing table gaining rows for srom-podpisy, srom-konteksty (both missing from the installed copy) and
      srom-przeglad-skladu, the description their trigger words („podpisy”, „przegląd składu”, „jak Konteksty”), the
      preflight line `SUITE ALL PASS 33/33` (installed: 32/32). Previous copy to `workspace/_archive/<date>/` as before; MB
      uploads it.
   b. STATUS.md § For the skills: one line for this item. [Tittel PTA] STATUS already has the layout lines of 14.12.2026.
   c. [West Ohueri] K108 (13.12.2026) sat uncommitted until now: its point 3 Ikonografia line is not in STATUS.md yet.
   d. desk_sync → problems=0, Biurko push.
