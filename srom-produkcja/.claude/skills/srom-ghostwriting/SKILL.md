---
name: srom-ghostwriting
description: Developmental editing of a weak manuscript for Studia Romologica (SROM), done in rounds the way a human editor works with an author. The editor fixes the worst parts, then points the author to what is missing and asks for the rest. Output per round: the author's own text in Word with the edit as tracked changes and short comments keyed to the numbered points of the editor's letter, plus a list of doubts and a list of points held for the next round. Use when MB wants to "give the author a hand" with a draft that needs real work before peer review, or asks for "ghostwriting", "redakcja dla autora", "pierwsza runda", "druga runda", "edit with tracked changes for the author", "show him how it's done", or a redline with comments for an author. Not for the referee-grade assessment itself (srom-zizek deep), house rules (srom-kanon), the proofreading-level edit of an accepted text (srom-produkcja polish-original.md) or translation (srom-tlumacz).
---

# srom-ghostwriting — editing a weak draft in rounds

A submitted text is weak but worth publishing. srom-zizek's `deep` review has named what is wrong (Pass 5 *Do autora*,
verdict *poprawki zasadnicze*) and the notes sheet has the numbered points for the letter. This skill turns that into
what an editor actually sends: the author's text with an edit and margin comments, round by round, so that the
author does the work and learns from it, and the text reaches the quality the journal needs.

It simulates a normal back-and-forth (two or three rounds), compressed: we edit a little before the author's first
revision so things move, but we never hand back a finished article.

**Place:** srom-zizek `deep` (verdict, *Do autora*) → **this skill, round 1** → author revises → round 2 (and 3) →
peer review → RIP for a Polish original (srom-produkcja `references/polish-original.md`). The letter, the numbered
points and the notes sheet follow R5 (one letter per author) and the notes-sheet rules of the workspace.

## The rule of the round: how much we do

Measure it, don't guess: `scripts/build_redline.py <spec> --stats` prints the share of the author's words kept and
the comment counts.

| | Round 1 (before his first revision) | Round 2 (his revision back) | Round 3 (if needed) |
|---|---|---|---|
| Author's words kept | **70–75%** | 80–90% of his new text | 90%+ |
| We rewrite | the worst parts only (below) | line edit of what he wrote; parked points | polish, consistency |
| Comments | 25–35, avg ~20 words, max ~55 | the parked points, his answers checked | last queries |
| Editor's footnotes | none: suggest in comments | model the format on one or two, if he did not | none |

**Round 1 fixes, in this order (big things first):**
1. Claims beyond the evidence: the thesis, the abstract's conclusion, the conclusions. Reword them to what the
   material shows ("projekt zakładał…", "deklarowany przyrost wiedzy") and say in a comment what would restore the
   stronger claim.
2. Data the author misreports against his own cited source: correct it to the source (checked this session) and
   say so.
3. Factual errors a record confirms (e.g. a date or an event misdescribed): reword; ask him for the footnote.
4. Ethics: ask about consent. Anonymising private persons only after MB has checked what the project's method allowed
   (Pawęzka, 05.12.2026: a friendly local project may have used names with consent).
5. The worst sentences: unreadable, ungrammatical, 100-word chains, machine-sounding padding. Not every sentence.
6. House style (dashes, unnumbered headings, keywords, bibliography form, R1 corrections): silent, as a tracked
   change, one line in the first comment.

**Round 1 leaves to the author** (as short comments): the missing analysis (e.g. interview findings, content
analysis), the footnotes and literature, his role in the project, the ethics statement, sample sizes and question
wordings, the abstract's length, the rewritten conclusions if the evidence changes. A comment may suggest a wording
or name sources he can use; it never writes the section for him.

**Hold for the next round** (list them in the notes sheet, § *Na drugą rundę*): small facts and queries that do not
change the argument (a link, a page range, exact dates, a count that "looks odd"), table-versus-prose suggestions,
anything we must first consult (a Romani term, a group name).

## Comments: short, human, keyed to the letter

- One point per comment, as a busy editor types it: "Cztery czy siedem? W części o metodzie jest siedem." Not a
  paragraph. Avg about 20 words; the big ones (the thesis, the missing analysis) may take 40–55.
- Each refers to the letter's numbered point where there is one ("Uwaga 3:"); the letter carries the full reasoning,
  the comment does not repeat it.
- The first comment says in three sentences what this file is and what to do with it.
- MB's example of the register: not "W rękopisie były cztery formy: gadzie, gadżo, gadzi, gajo. Prosimy o jedną,
  w odmianie romani używanej w Mielcu, z objaśnieniem", but "Są różne formy: gadzie, gadżo itd. Prosimy o
  ujednolicenie – jeśli to forma lokalna, z objaśnieniem."

## The letter and the numbered points: typed by a busy person

MB, 05.12.2026 (Pawęzka): our letter and points read like half an afternoon's work, which no editor has. Models:
`srom-produkcja/work/pawezka/pawezka_listy-do-autorow.md` and `do_autora/pawezka_uwagi_redakcji.md` (05.12.2026).
- The letter: one short paragraph on what is wrong, one on the attachments, one on the deadline. No blurb on why
  the text fits the volume; at most one clause that the topic is interesting, with one concrete detail.
- Never spell out the article's or the project's full title: the author knows what he sent.
- No section cross-references ("§ 3.2 i § 3.4", "w § 5.1") in anything sent: "w części o metodzie", "w dwóch
  miejscach", or quote his words. Comments keep "Uwaga 3:" (a number the letter gives).
- No apparatus a person would not type: no "(N = 52, dobór celowy)", no "z około 15% do około 90%" (write
  "z 15% do 90%"). Abbreviations are fine ("b. niskich", "społ.").
- No opener label on a point ("Teza a materiał: współtworzenie."): start with the substance.
- No bold anywhere in anything sent to a person. Lists "a)", "b)", never "(a)". Commas, not semicolons.
- Imperfect is fine: a hyphen for a dash, "zrezygnować/przeformułować". Fix only real errors (agreement, typos).
- No peer review (recenzja, recenzenci) in anything to the author until MB says the text goes to review: our work
  is "redakcja".
- Check before sending: `grep -n ';\|§\|(a)\|\*\*\|recenz\|N = '` on the letter and the points prints nothing.

## Only what we know

- A comment or a numbered point states as fact only what this session checked (the author's cited report, a
  catalogue, the project page). Otherwise it asks ("skąd ta informacja?"), or the point waits for MB.
- Anything we are not sure of (Romani grammar and forms, group names, historical detail beyond the record) goes to
  MB in the notes sheet, § *Do sprawdzenia przed wysłaniem*, and is left out of the round until he decides.
- Round 1 is no place for minute fact-checks of the author's side remarks (MB, 30.11.2026).

## Steps of a round

1. Read the deep review (Pass 5), the notes sheet's numbered points and the letter draft; check the facts the edit
   will rest on against their sources (one request each; pacing rules for any live site).
2. Write the spec `srom-produkcja/work/<id>/redakcja/<id>_redakcja_r<n>_spec.py` (format: `references/spec.md`).
3. Build: `python3 scripts/build_redline.py <spec> srom-produkcja/work/<id>/do_autora/<id>_redakcja_r<n>_sledzone-zmiany.docx --date <UTC now>`;
   then `--stats`, and adjust until the round's targets hold.
4. Check (gates): rejecting all changes gives the author's text and accepting all gives the edit, paragraph for
   paragraph (`--texts <dir>` against the document's XML); every XML part parses; a LibreOffice PDF of two pages
   looks like a normal redline.
5. Make the letter and the numbered points match this round: the letter's paragraph on the edit says what kind of
   edit it is; a point that this round fixed, softened or parked is changed in the points file, not only in the edit.
6. Record: STATUS line (round, kept %, comment count, checks, sha256), notes sheet § *Do sprawdzenia* and
   § *Na drugą rundę*, the text's "send the letter" ledger item.

## Round 2 and after

When the author's revision comes back: build the next spec from **his** file as `orig` (srom-produkcja `docx_in.py`
reads tracked changes), check each numbered point (answered / partly / not, as in polish-original.md § Verification),
send the parked points that still matter, and line-edit what he wrote. If he did little, say so plainly in the letter
and repeat only the big points; do not fill the gaps for him.

## What went wrong before (Pawęzka, vol. 19, 30.11.2026)

- **v1, too much:** a "model edit" rewrote the article (49% of his words kept, 14 footnotes with [BRAK], findings
  sections written from his project's reports). MB: nearly a new text, served on a plate.
- **v2, too little:** style only (95% kept) and 59 long comments. Correct but passive, and no person types that much.
- **v3, right:** 73% kept, 32 comments averaging 22 words, no editor's footnotes; the worst parts fixed (thesis,
  abstract conclusion, evaluation against his report, 1964, theory paragraphs; anonymisation since held, MB 05.12.2026). Files:
  `workspace/srom-produkcja/work/pawezka/redakcja/pawezka_redakcja_v3_spec.py` is the worked example.
- Two of our own points were overstated: a Romani term's forms (MB doubts they are variants of one word) and
  "percentages not in the published reports" (survey 1's were). Hence § Only what we know.
