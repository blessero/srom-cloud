---
name: srom-kanon
description: House style enforcement for Studia Romologica, the Polish-language Romani studies annual. Use when checking, correcting, copyediting or typesetting any article for this journal, or when asked about SRom citation format, footnotes, bibliography, dates, Cyrillic transcription/transliteration, archival citation, interview coding, captions, or Romani-name capitalisation. Also use when preparing SRom bibliography data for the master CSV or Crossref deposit, and when an article arrives in the wrong style and needs normalising. Triggers on "Studia Romologica", "SRom", "kanon edytorski", or a Polish humanities article that must follow the journal's footnote system. Not for running the conversion and build tools (srom-produkcja), translating (srom-tlumacz) or metadata, DOI and website work (srom-quant): those skills apply these rules.
---

# Studia Romologica — house style (Kanon v1.21)

Polish-language journal. Footnotes + full end bibliography; **never author-date.** English appears only in metadata (title, abstract, keywords).

- **Normative text:** `references/kanon-redakcyjny.md` — *Kanon edytorski*, Polish, § 0–17. Read the relevant § before ruling on anything not settled below; quote it by its §.
- **Digest:** `RULES.md` — the same rules in English, same § numbers; load this first.
- **Journal facts** (ISSN, publisher, indexing …): `references/SROM_knowledge_base.md`, the one fact file of the skills; not repeated elsewhere.
- **Checks:** `scripts/lint_srom.py`. New rules: Kanon first (with a § 17 entry), then RULES.md; ask the editor before changing either.
- The author guidelines (*Wskazówki dla autorów*) are a separate human text outside this skill, derived from the Kanon.

## Workflow

Production articles (import → DOCX for InDesign) go through the **srom-produkcja** skill: its build runs this linter on the rendered text and fails on any ERROR. For a spot check of a text outside that pipeline:

1. **Run the linter** on the plain text (extract DOCX with `pandoc -t plain` first):
   ```
   python3 scripts/lint_srom.py article.txt
   python3 scripts/lint_srom.py article.txt --json
   ```
   Use `--lang en` only for the English online version of an article (bilingual model).
2. **Fix** ERROR → WARN. WARN items can be legitimate (French/Romanian `â`, a place-year in prose) — judge each.
3. **Judgment checks**, RULES.md §J.
4. **Report** changes and open questions.

## STOP rule

Missing year, page or publisher, or an illegible/ambiguous element → **do not reconstruct it.** List the gap for the author; leave the record flagged.

## Highest-frequency corrections

1. `op. cit.`, `dz. cyt.`, `idem`, `tenże`, `tamże` → short title: `Ficowski, *Cyganie na polskich drogach*, s. 51.` (`…` only after a truncated title: `Mróz, *Dzieje Cyganów-Romów…*`) `*Ibidem*` whenever the preceding note cites the same work, also at the top of a page; never in a non-author note (§ 7.3).
2. Journal: comma after title, commas throughout, page last — `„Dzieje Najnowsze”, 1947, t. 1, z. 2, s. 310.`
3. `w:` not `[w:]`; `tłum.` not `przeł.`; arabic `wyd. 3`, `t. 2`.
4. Apparatus dates `dd.mm.rrrr`, no `r.` after them: `04.03.1937`, `[dostęp: 18.03.2025]`. Legal acts keep official wording (`Ustawa z dnia 6 stycznia 2005 r.`). Body text: words (`12 marca 1943 roku`).
5. Imprint place as on the title page, never Polonised: `London`, `Moskva`.
6. Cyrillic: body → Polish transcription (PWN; KSNG for places). Apparatus → ALA-LC, no tie-bars. `Biessonow` in text, `Bessonov` in notes.
7. Notes: every person by initial (`J. Ficowski`, `red. A. Kowalski`). Bibliography: `Ficowski Jerzy, *Tytuł*`, no comma after the surname, a comma after the author field, editors and translators in full (small caps by typesetting; **never capitals in the CSV**), all authors, no colon after place.
8. Title translation `[in square brackets]` right after the title; physical-form note `(maszynopis…)` at the very end.
9. Proper names never italic, including Romani group names in any spelling — in the text (main text, notes, captions, bibliography), not in display elements (running head, speaker and affiliation in a talk, table of contents), where italic stays a typographic device (§ 3.4, 29.09.2026). Exception (§ 3.4): foreign exonyms not assimilated in Polish (*Ciganos*, *Gitanos*, *Bohémiens*, *Zigeuner*) are italic, every time; the kartoteka's `italic_house` column decides.
10. Labels always Polish, even for foreign works: `red.`, never `Hrsg.`/`ed.`.
11. Spelling of 2026 (§ 12.3): `przekład molierowski`, `ujęcie kantowskie` (lowercase -owski from personal names); `nieznane`, `niebędący` (nie + participle joined); `Tarnowianin`. Quotations and titles keep the source's spelling.
12. Book review header (§ 1): author · *title: subtitle* · publisher, place year · `ss.` pages · ISBN, one per line, from the catalogue record, not the cover. ORCID in the front matter only if the author has one.

## Do not do silently

- Enrich or de-anonymise interview metryczki.
- Normalise an author's spelling of a group name (flag for the authority file).
- Change typographic layout on machine-readability grounds — the deposit comes from the CSV.
- Translate a Cyrillic-script institution name in body text — transcribe it.

## Captions

Dry, no evaluative adjectives; keep only what resonates with the article's axis. Calibration sample in RULES.md § 10. Unknown article → ask first. Writing a laid-out text's captions: srom-podpisy.

A caption is the editor's **opis** plus the **metryka** (date, maker with role, source, rights), built by one formula for every image whatever its origin: Kanon § 10.3 (digest in RULES.md § 10). The holder, never an aggregator; nothing printed about rights unless the terms require it; images from other sources are outside the article licence, their metryka gives the terms (§ 13.2). Gathering the data and writing the metryka for a text's images: srom-ikonograf.

## Open — do not invent

Replacement of vol. 18's printed copyright-transfer clause; whether ALA-LC has a Romani table (RULES.md § 9.6 — unconfirmed).
