# Checkup 01.12.2026 (root, 01.12.2026 22:40) [general]

## Conclusions
1. Tools green: suite 32/32 at d01bc08/fb6d508, termbase 0 problems, selftest 9/9, handoff contract 35/35, Biurko problems=0.
2. One text regression: Pahulich's Word master (after PAH-107, 30.11) lacks translator's-note marks S1, S8, S10, S11 (7≠11; was 10=10 on 24.11).
3. Milestones are crowded: six V19 rows end ≈03.12 while author letters (Tittel PTA, Ostendorf, West Ohueri) are still unsent and OMEGA proofing starts ≈01.12; GS check (SYS-103) due today; OpenAlex/Wikidata ≈03.12. The re-plan against 15.01.2027 (K71) is still not done.
4. Channel: C65, C67, C70 have no Code answer; C66 answered inside Cowork's file (recurring). C65's Cambria line applied here.
5. Hygiene: clean, pushed, all skill links resolve, top level clean (ws2.json gone). Backup refreshed; tidy applied.

## Verdict lines as printed
- SUITE ALL PASS 32/32
- tlumacz-check_tb exit 0; selftest: 9/9 negative controls caught; HANDOFF CONTRACT 35/35
- DRAFT pahulich: leftover 0, marks (Word) 7≠11 — only in notes sheet: S1, S10, S11, S8
- DRAFT steiner 10=10, tittel 12=12, tittelpta 44=44, westohueri 7=7
- desk_sync: decisions=72 milestones=23 problems=0
- BACKUP OK srom-20261201-2239.tar.gz: 13191 paths, sha256 verified, 897M

## Findings
| # | finding | evidence | severity | who |
|---|---|---|---|---|
| 1 | Pahulich master has no Word comment for S1, S8, S10, S11 (review comments, not translator's notes; S1/S8/S10 removed as settled 30.11, S11 never had one: uwagi l. 55) — notes sheet behind | draft_check pahulich | cosmetic (corrected after MB's answer) | Cowork (restore from _v2/notes sheet), MB if dropped on purpose |
| 2 | V19 milestones end ≈03.12 with three letters unsent; OMEGA overlaps; delivery row not re-planned vs 15.01.2027 | STATUS.md § Milestones l. 32–37 | will bite | MB (re-plan), Cowork |
| 3 | GS check (SYS-103, ≈01.12) due, not run | STATUS l. 30 | cosmetic | Cowork |
| 4 | C65, C67, C70 unanswered by Code; C66 answered in Cowork's file | grep on code-to-cowork.md | cosmetic | root (K93) |
| 5 | Cambria lesson (C65) missing in indesign.md | grep → none | cosmetic | done here |
| 6 | tidy: 2 to archive, 7 tags | dry run | cosmetic | done here (--apply) |
| 7 | Backup 7 days old over Paszko/Pahulich steps; paths 8279 → 13191 (+59%) | verify_backup | will bite | done here; MB: is the growth expected? |
| 8 | ~~srom-naczelny preflight line 29/29~~ withdrawn: the installed skill already says 32/32 and has the ghostwriting row | loaded skill text | — | — |
| 9 | Old K18–K48 lack Cowork status lines | grep | cosmetic | historical, left |

## Last review's findings
1 PAH-9 letter: handled (K81, Decide item). 2 answers in Cowork's file: recurs (C66). 3 K70/K73–80 statuses: fixed (C65). 4 K70: closed (K82). 5 ws2.json: gone. 6 tidy: re-applied. 7 backup: refreshed again. 8 naczelny 29/29: open. 9 typed times: noted.

## For srom-produkcja
Nothing (Cambria line applied, suite 32/32).

## For srom-tlumacz
Nothing.

## For MB
1. Re-plan V19 dates against 15.01.2027 (letters, Word edits, delivery, OMEGA).
2. Pahulich S1/S8/S10/S11: dropped on purpose in v2, or restore?
3. Install the updated srom-naczelny (32/32, ghostwriting row).

## Follow-up (MB, chat 01.12.2026)
Backup growth: 51 Biurko sync scratch folders in `workspace/desk/` (7801 files, 36M) archived; future syncs should use a scratch folder outside `workspace/`.
