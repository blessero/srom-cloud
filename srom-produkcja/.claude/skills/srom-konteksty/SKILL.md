---
name: srom-konteksty
description: Writes and rewrites Studia Romologica (SROM) editorial text in the style of the Polish quarterly "Konteksty. Polska Sztuka Ludowa" (IS PAN) — above all names of thematic blocks and issues, then titles of essays and articles, abstracts with keywords, author notes, calls for papers, editors' introductions and the journal's own page copy (home, O czasopiśmie), in Polish with idiomatic English where needed. Backed by a corpus of all 91 Konteksty tables of contents (1947–2026, 381 block headings, 3,875 titles), 1,083 Polish abstracts and a lexicon. Use whenever MB asks to write or rewrite "like Konteksty": "jak Konteksty", "jak w Kontekstach", "w stylu Kontekstów", "kontekstami", "napisać jak konteksty", "napisać jak kontekstami", "przepisać", "przepisz" (a title, block name, abstract, CFP, blurb or intro), "po kontekstowemu", "Konteksty style"; also for "nazwa bloku", "nazwij blok", "tytuł bloku", "tytuł numeru", "tytuł tomu", "tytuł eseju/artykułu", "abstrakt", "streszczenie", "słowa kluczowe", "nota o autorze", "CFP", "call for papers", "wstęp do numeru/bloku", "tekst na stronę". Not for translating an article or its source abstract (srom-tlumacz), the language pass of an article body (srom-tlumacz polonizacja), editing a weak manuscript with its author (srom-ghostwriting), deciding what goes into a block (srom-zizek) or typography and house rules (srom-kanon).
---

# srom-konteksty — the Konteksty voice for SROM's editorial text

*Konteksty* (IS PAN, since 1947) names its thematic blocks better than any Polish humanities journal: *Aby Warburg:
sejsmograf nowoczesności*, *Ameryka Łacińska: archiwa utopii, praktyki oporu*, *Zwrot dekolonialny. Epistemologie
Południa*, *Miasto – przerwy w zabudowie*, *Wojna, sztuka, dekolonizacja i pisząca podmiotka*. This skill gives SROM
that craft, read from the whole Konteksty record, not from memory. SROM already speaks it once: *Romski Atlantyk*
(vol. 18) answers Konteksty's *Czarny Atlantyk* (2012).

Work talk with MB in English, short. Everything written for the journal in Polish, in the elevated editorial
register; English only when the volume needs it.

## Files

| what | where |
|---|---|
| block and issue names: formulas F1–F10, rules of form, procedure, grep recipes — **the main one** | `references/bloki.md` |
| essay and article titles: image + frame, T1–T14, translated titles | `references/tytuly.md` |
| abstracts (two registers, five openings, moves), keywords, author notes | `references/abstrakty.md` |
| CFP, editor's introduction, house copy, English versions | `references/gatunki.md` |
| lexicon by function, with corpus counts; SROM house terms; what never to write | `references/leksykon.md` |
| all tables of contents, block headings as `###` | `corpus/spisy-tresci.md` |
| block headings PL + Konteksty's EN (year, issue) | `corpus/bloki.tsv` |
| every title with author, block, EN where aligned | `corpus/tytuly.tsv` |
| 1,083 Polish abstracts 2015–2026 (+ keywords for 2023–) — **grep it**, too big to read | `corpus/abstrakty-pl.tsv` |
| 274 online articles 2023–2026: PL/EN titles, abstracts, keywords | `corpus/ojs-pl-en.tsv` |
| O nas, Dla autorek i autorów with the CFPs, Wytyczne | `corpus/strony.md` |
| rebuild/refresh the corpus | `scripts/refresh_corpus.py` |

## Workflow

1. **Name the genre**: block name, series of block names / issue title, essay title, translated title, abstract
   (new or rewrite), keywords, author note, CFP, introduction, page copy. Read its reference and `leksykon.md`.
2. **Get the substance, never invent it.** A block: its texts or the srom-zizek volume files
   (workspace `srom-zizek/volumes/<vol>/concept.md`, `block.md`). A title or abstract: the text itself (read it;
   for a long one, its introduction, conclusion and headings). Page copy and CFP facts: srom-quant, the srom-kanon
   knowledge base, MB. If the substance is missing, ask for it in one line; do not write around the gap.
3. **Find the analogues** in the corpus (grep recipes in `bloki.md` § 5): the same formula, the same theme, the same
   kind of object. Check collisions with existing Konteksty headings and titles, and with SROM's own
   (workspace `srom-zizek/context/srom-archive.md`).
4. **Draft wide, then cut.**
   - Names and titles: 10–15 candidates across at least five formulas → **3 proposals**, best first, each with
     its formula and one line on what it does and what it risks. For a series of blocks, show the suite as a table of
     contents.
   - Abstract: **one version** of 700–1,100 characters in register B + keywords; for a rewrite, a three-line list of
     what changed and why.
   - CFP, introduction, page copy: one version, following the moves in `gatunki.md`.
5. **Check** before giving it (§ Checks).
6. **English**, only when asked or when the volume needs it: idiomatic, per `gatunki.md` § 4.

## Checks

- Every claim, name, date and quotation is in the source text; every quotation verified.
- One theory word + one concrete image at most per heading; no academese (`leksykon.md` § I).
- Rhythm read aloud; no triple genitive; heading 1–7 words unless a quotation.
- Terms: srom-tlumacz termbase HOUSE rows win (`grep -i '<term>' ~/.claude/skills/srom-tlumacz/references/tlumacz-tb.tsv`).
  Ethnonyms, capitals, quotation marks, dashes, italics: srom-kanon wins over any Konteksty habit.
- No Romani cliché in our own voice; a deliberately borrowed Konteksty heading or a famous phrase (Osiecka's line
  behind *Dziś prawdziwych […] już nie ma*) is named to MB as an echo, with its risk.
- Gendered forms (*autorka, badaczka, podmiotka*; *badacz niezależny / badaczka niezależna*).

## Boundaries with the other SROM skills

- **srom-zizek** decides what a block is (concept, papers); this skill names it. A naming question that reopens the
  concept goes back to Zizek's `concept.md`.
- **srom-tlumacz** translates titles and abstracts of translated articles; this skill only helps with the Polish
  rendering choices (`tytuly.md` § 5, `abstrakty.md` § 9), and always shows the literal version next to the proposal.
- **srom-kanon** owns typography and naming rules; **srom-quant** owns the metadata, the EN front matter format and
  the website facts.
- Anything written goes where MB uses it (the volume files, the desk, the Word copy); this skill writes no files of
  its own beyond drafts in the session.

## Corpus: scope and refresh

Built 08.12.2026 from konteksty.pl (all 91 issue pages, PL and EN, 1947–2026/2) and czasopisma.ispan.pl (OAI-PMH, 274
records, 2023–2026/3). Blocks exist from 2002; Polish abstracts on the site from 2015; the online edition from 2023.
Gaps: 1947–2001 mostly lack blocks and abstracts; no full texts beyond eight editorial introductions read for
`gatunki.md` (not stored). Refresh about once a year, or when MB wants the newest issues:

```bash
python3 -I ~/.claude/skills/srom-konteksty/scripts/refresh_corpus.py --cache <scratchpad>/kt --fetch
```

It downloads only what is missing (plus the issue list, the two newest issues, the OAI feed and the house pages),
2 s between requests, about 200 requests on a first run, a handful later. Konteksty's servers, not SROM's: the SROM
site throttle does not apply, but keep the pacing.
