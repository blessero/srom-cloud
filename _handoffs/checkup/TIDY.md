# SROM tidy — records and Biurko, not the tools

For MB's "tidy", "porządki", "clean up Biurko" or "sort out the clutter" (MB, 01.12.2026). The checkup (`SKILL.md`) reviews the
tools and `COWORK.md` checks the texts' integrity; neither catches the drift that builds up between sessions: Biurko linking one
file while the ledger asks for another, a text's "- MB:" line naming items long closed, a dated line filed under the wrong
text, red paths to archived files, a crowded "To open", letters in a volume-wide file, a stale Word v2, loose files. Run it
every week or two, or when Biurko feels cluttered. One session, any place that sees `workspace/` (Code on the Mac or Cowork).
Under an hour; Sonnet · medium is enough unless a finding needs editorial judgement.

Scope: the records (`STATUS.md`, `MB-decisions.md`, the notes sheets, the letter files), Biurko and the loose files. Never a
text's content, a frozen `src/` or `pl/` copy, a Word master's text, a skill, or a decision MB has not taken.

## 1. Scan (read-only)
1. `cd workspace/desk && python3 desk_sync.py --tidy` → `problems=0` and a `TIDY n finding(s)` list (what each kind means:
   the comment above the scan in `desk_sync.py`).
2. `python3 workspace/gen/tidy.py` (dry run): intermediates to archive, Finder tags, notes-sheet copies, per text.
3. By eye, five minutes on Biurko (or the bundle): each Part I row's Word link is the file MB should open now (the ledger
   item for that text names the same file); the Parts II–III box holds every Part II–III text; "To open" holds only files MB
   must act on now and no file is shown in two places; each open "send the letter" item opens a letter that already carries
   every author-facing point of that text's notes sheet § 1.
4. `ls -t "1. Inbox"`: anything a session took and STATUS.md does not say (say it); anything older than a month (ask MB).

## 2. Fix what needs no decision, in this session
- A "- MB:" line of a text out of step with the ledger: rewrite it from the ledger (sent letters may stay named, marked sent).
- A dated line under the wrong text: move it under its text (a `[general]` line to the end of the file); the words stay.
- A red mark on a historical line whose file is archived or superseded: drop the 🔴, keep the path. A red path in a **ledger
  item** that is dead: point it to the current file (the ledger holds only what is pending).
- "To open" over five files: take the 🔴 off the journal-wide paths that an open ledger item already links, or that MB does
  not need to hand; a text's files belong in its row.
- Letters outside `srom-produkcja/work/<id>/<id>_listy-do-autorow.md`: move each letter into its text's file and repoint the
  ledger item and the notes sheet (workspace `CLAUDE.md` § Questions for MB, letter drafts).
- A stale `_robocza_v2.docx` (older than the master): archive it to the text's `_archiwum/`, after a word-level check that its
  text is in the master. A newer v2 that no item asks MB to open: find out from STATUS.md which it is, and say so to MB.
- `tidy.py --apply` for what its dry run listed.
- Loose files: move only when nothing cites the path (the scan already skips files the records or frozen copies cite); else
  leave them. Archive by srom-naczelny § Housekeeping; never delete.

## 3. Ask MB, in one short list at the end
Anything that changes a state (done, dropped, sent, decided), anything whose purpose you cannot name, and any finding that
needs a choice. One line each, with what the record says and what you would do. Never "do you want me to tidy X": do the
section 2 items and ask only these.

## 4. Close
Before-copies of `STATUS.md` and `MB-decisions.md` in `_archive/<date>/`; one `[general]` STATUS line saying what was tidied
(counts, not narrative); `desk_sync.py` → `problems=0` and `--tidy` → only the items left for MB; push Biurko and republish the
page with the changed reader copies (srom-naczelny § Biurko). Report: what was fixed (one line per kind), what is left for MB.
A finding that keeps coming back is a lesson: route it (workspace `CLAUDE.md` § Close of every session, step 4), so the scan
or a rule stops it at the source.
