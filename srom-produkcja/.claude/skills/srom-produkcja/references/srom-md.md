# SROM-MD and refs.json

SROM-MD is Pandoc Markdown restricted to what the journal prints. Read with
`markdown-smart-superscript-subscript-strikeout-raw_html-raw_tex-tex_math_dollars-implicit_figures-fancy_lists-example_lists-task_lists-auto_identifiers`
(the constant `FROM` in `build.py`). Typography is already final in the file: „ ” » « ‘ ’, en dashes,
… — the reader does no "smart" conversion. Non-breaking spaces are **not** typed; the template's GREP
style sets them (kanon §3.3), and `normalize.py` turns stray nbsp into plain spaces.

## Text

| element | write | becomes (config key → style) |
|---|---|---|
| level-1 heading | `# 1. ROMANIPEN JAKO KATEGORIA` | h1 |
| level-2 heading | `## 1.2. Ujęcia normatywne` | h2 — level 3 fails the build |
| paragraph | one line per paragraph | body_first after a heading or at start, else body (after a block quote: body, kanon §2) |
| block quote | `> …` | quote |
| list | `- człon;` | list; the build types the dash ("–" + tab), as the number of a numbered list — one style for both |
| numbered list | `1. człon;` | list_numbered; the number is typed ("1." + tab), the style sets the indents |
| italics | `*…*`; a title inside an italic title: `*Tytuł _wewnętrzny_ tomu*` → inner run roman + warning | character style italic |
| small caps | `[Ficowski]{.smallcaps}` | character style smallcaps |
| bold, underline | not used (kanon §3.4) — removed with a warning | — |
| special paragraph | `::: podpis` … `:::` (also `tabela-tytul`, `tabela-zrodlo`, `nota`, `bez-wciecia`, `przypis-tytulowy`) | caption / table_title / table_source / author_note / body_first / asterisk_note (the title note: first note of the asterisk series, see Notes) |
| motto (opening quotation) | `::: motto` … `:::`; optional source line in `::: motto-zrodlo` | Motto (italic; titles inside turn roman) / Motto ŹRÓDŁO; the next paragraph starts unindented |
| dialogue inside an article (interview, hearing) | `::: dialog` with one turn per paragraph: `Przewodniczący Coe: Na jakim statku…`; a turn without "Name:" continues the previous speaker; stage directions typed in capitals: `[POPRZEDNIA DECYZJA PODTRZYMANA]` | Cytat (dialog); "Name:" gets the character style Pogrubienie automatically |
| transcript (conference, discussion) | `::: mowca` with the name on line 1 and the affiliation on line 2 (no blank line between), then the speech as ordinary paragraphs | Mówca / Afiliacja; the speech starts unindented |
| book-review header (Kanon § 1) | `::: recenzja` right after the front matter, five paragraphs (or five lines of one): author · `*Tytuł. Podtytuł*` · `Wydawca, Miejsce 2025` · `ss. 280` · `ISBN 978-…`; data from the catalogue record, never invented | Recenzja NAGŁÓWEK, all five lines; the author gets Pogrubienie automatically; a missing or malformed element, or a wrong ISBN check digit, fails the build; the next paragraph starts unindented |
| verse quotation | `> wers pierwszy\` newline `> wers drugi` (backslash = forced line break), or a line block (lines starting with a vertical bar) | quote_verse, line breaks kept; elsewhere a forced break becomes a space (warned) |
| table | pipe table; title as `Table: Tab. 1. …` under it or a `::: tabela-tytul` div above; source in `::: tabela-zrodlo` below (kanon §10) | table_title, table_cell, table_source — rules and widths from the template's table style |
| interlinear example (§5.3) | `::: przyklad` with a fenced block: line 1 form, line 2 gloss, line 3 translation, columns aligned with 2+ spaces | example_form / example_gloss / example_trans, columns as real tabs |
| editor comment | `<!-- … -->` (e.g. PRZYWRÓCIĆ, DO SPRAWDZENIA) | removed before building and listed as a warning in `_report.md`; **never blocks** (`handoff.md`); a Word comment in the working copy |

## Front matter

SROM-MD has no header: title, author, affiliation, abstract and keywords are set in InDesign from the master CSV
(Kanon § 13.3). The only front-matter field the toolchain reads is `tlumaczenie` (translated articles, Kanon
§ 12.2.3), a string or a YAML list; not printed, reported for the CSV, kept through the Word working copy:

```
---
tlumaczenie: "Imię Nazwisko"
---
```

## Notes

- Marker: `[^n]` **before** . , ; : and after a closing quote or parenthesis; after an abbreviation
  period it stays after the period (`XV w.[^3]`) — normalize.py applies this.
- Definition: `[^n]: …` directly under the paragraph that contains the marker (keeps chunks
  self-contained for translation). Continuation paragraphs indented by 4 spaces (warned: rare in SROM).
- Labels just need to be unique; pandoc numbers notes by order of appearance.
- Non-author notes (kanon § 7.1): translator's `[^t1]` … ending `– przyp. tłum.`, editorial `[^r1]` … ending
  `– przyp. red.` (a note ending with the formula counts even with another label; `[^t…]`/`[^r…]` without it is
  an error). With the title note (`::: przypis-tytulowy`) they are one asterisk series, not Word footnotes:
  the build puts a `*` in character style asterisk_ref at the marker and the note, opening `* `, in
  asterisk_note at the end of the DOCX (title note first). `scripts/gwiazdki.sh` seats them above the numbered
  notes of their page, with the asterisks per page. No Ibidem in them; the numbered note after one gets its Ibidem from the previous numbered note (the build's numbered-series pass, 09.12.2026).
  A citation the translator adds to an author's note is declared (see `handoff.md`).
- The title note may cite works (`[@key, s. N]`): the build passes it through citeproc as the first note (a first
  citation there, short forms after it, never Ibidem next to it) and then moves it into the asterisk series; the
  numbered notes are not shifted. `check.py --keyed` compares it as "title note".

## Citations inside notes

| need | write | prints (first / later) |
|---|---|---|
| one work, page | `[@ficowski1985, s. 15]` | J. Ficowski, *Cyganie…*, Wydawnictwo Literackie, Kraków 1985, s. 15. / Ficowski, *Cyganie na polskich drogach*, s. 15. / *Ibidem*, s. 15. |
| several works | `[@a, s. 1; @b, s. 2]` or `[@a, s. 1]; zob. też [@b]` | joined with "; " |
| see / compare | `[Zob. @a, s. 5]` or `Zob. [@a]` | prefix kept; without a page = whole work |
| page range, "and following" | `[@a, s. 215–220]`, `[@a, s. 215 i n.]` | |
| non-page locator | `{tabl. 14}`, `{k. 34v}`, `{rys. 2}`; `rozdz. 3` is recognised | printed as written |
| no page | `[@a]` | allowed everywhere, nothing printed in place of the page; listed in the query sheet (quotation source → ask the author) |

Forbidden: `@key` without brackets and `[-@key]` — pandoc would print the first citation without its
author. Write the name in prose and cite normally. A citation after prose inside a note ("Szerzej
pisze [@mroz2011]") is fine: if it would come out as *Ibidem*, the build prints the short form.

**Keying short-form notes** (English and French journals: "Hornback, 35–69.", "Ndiaye, 2022, 214–31.", "Brome, 4.1.883."):
- A bare number after the author (and the year, where the author has several works) is the page:
  `Hornback, 35–69.` → `[@hornback2018, s. 35–69].` `check.py --keyed` reads these unlabelled pages and fails if one
  is lost, exactly as with `s.`/`p.`; the year is dropped by the short form, which is normal.
- Abbreviated ranges are keyed in full: `214–31` → `s. 214–231` (the check counts them as equal).
- Other locators in braces, as written or with the Polish label: act.scene.line `{4.1.883}`, signatures `{S2ʳ}`,
  lines `{w. 93–96}`; "n.p." = no page → `[@key]`, but a book/chapter given with it is the locator:
  "n.p. (book 11, chapter 2)" → `{ks. 11, rozdz. 2}`. Forms without a Kanon rule (act.scene.line, signatures) are
  queries for the editor.
- The same work named in another form in one note (`M.W., 60` where the list and the other notes have
  `M. W., M. A.`) is keyed to the same work; the check accepts the name without spaces and a literal author's
  first part. List the variant in the report: the printed short form comes from refs.json and is uniform.
- Lead-ins: see → zob., see also → zob. też, cf. → por., quoted in / cited in → cyt. za (Kanon § 7.2; handoff.md).

**Keying full citations** (German and other continental notes: "Achim Landwehr, Norm … In: Minderheiten …, hg. von
M. Häberlein/M. Zürn. St. Katharinen 2001, S.41-74, hier S.56, Anm. 52."; later "Landwehr, Norm (wie Anmerkung 1), S.57."):
- the whole citation → `[@landwehr2001, {s. 56, przyp. 52}]`; the chapter's own range (before "hier") goes to
  `page` in refs.json, not into the note (Kanon § 7.2) — `check.py --keyed` accepts it there; `(wie Anmerkung n)` goes
  with the short form. Column `Sp.` → `{szp. N}`, note `Anm.` → `przyp.`; "Zitiert nach" → "Cyt. za".
- `²1990` (edition) → `edition`; `Bd.` → `volume`; a series in parentheses → `collection-title`/`collection-number`
  (not printed yet: no Kanon rule). `note` must not open with "word:" (pandoc reads it as a field; the build stops).

**Keying Chicago full citations** (English books and book chapters, e.g. Cambridge UP: "Kate Flint, *The Transatlantic
Indian* (Princeton University Press, 2009), 12."; "Tabili, “Race Is a Relationship,” *JSH* 37, no. 1 (2003): 125–130"):
- the page after the publication parenthesis or after a short title → `s.`; a volume before it (`5:365`, `I:183 … and
  II:452`, `1: iv, 358`) → `{t. 1, s. 183 i t. 2, s. 452}` (no `;` inside braces: it splits the citation), or the work's
  `volume` when that volume is the work cited; `103n24` → `{s. 103, przyp. 24}`; an article cited whole with its range →
  `[@key]`, the range to `page`. `check.py --keyed` counts these pages and fails if one is lost; DOIs, URLs and an article's
  own range are expected to leave the note (bibliography only).
- "…, 65–115, here: 102–103" → `s. 102–103` (the range to `page`); a standard-edition page after the page ("420/AA VII
  324–325", Kant's Akademie-Ausgabe) stays in the locator, `{s. 420 / AA VII 324–325}`, "(FN)" → `przyp.`; a siglum the
  author introduces ("hereafter abbreviated as MEW 23"): the later notes ("MEW 23, 746") are keyed to that work and print
  the short form (`check.py --keyed` reads the siglum as its name); several volumes of one title (statutes): the volume as
  a locator in the short forms, `{t. 3, s. 89}` (`check.py --keyed` fails a "Vol. IV" keyed to another volume). An author's
  remark in brackets after a citation stays outside the token: `[@key, s. 63] (my translation).`
- British Chicago (Manchester UP: "*Medical Anthropology*, 40:3 (2021), 241–53", "2nd ed.", "*Reporter.al*, 26 May 2020"):
  `40:3` before the year is volume:issue, not volume:page; editions and dates are not pages (`check.py --keyed` knows
  all three). Both ways: every work the original cites by surname and title — full, or the author's own short form
  ("Galaty, *Memory*", "West Ohueri, ‘Zor’") — must be cited in the keyed note (a work dropped from a note citing
  several, or a key swapped for another's, fails); a work only named in prose is not a citation.
- "Anonymous" → no author (title first, `srom-as-written`); "trans. and ed." by the same people → `editor` + `translator`
  (printed once, `tłum. i red.`); "PhD diss." → `thesis`, university as `publisher`, `note: "praca doktorska"`.
- **Editors never stand in the author's place** (Kanon § 7.2, 02.10.2026). Key `author` only for real authors; an
  edited volume, an anonymous source edition, an edited journal text have `editor` (and `translator`) and no
  `author` — the style prints the title first and `red.` after it. A journal article stays `article-journal`.

Stay **literal** (plain text in the note, kanon §8): archival units (§8.1), fieldwork codes (§8.2),
single press issues, legal acts cited once, statistics tables without a stable record.

## Bibliography block

```
::: {#bibliografia}
# Bibliografia

## Źródła archiwalne

Archiwum Narodowe w Krakowie (ANK), zespół 29/456: Starostwo Powiatowe w Tarnowie, sygn. 1–48.

## Źródła terenowe

W12 – mężczyzna, ur. 1951, Polska Roma, Tarnów, wywiad 14.06.2019; nagranie: Archiwum MET, sygn. AT/W/12.
:::
```

Section headings are the kanon names — Wykaz skrótów, Źródła archiwalne, Źródła terenowe, Źródła drukowane,
Opracowania, Źródła internetowe — without numerals (an unknown name stops the build).
Write literal sections only (archives, fieldwork, legal acts); sections filled from refs.json are
generated: every cited key goes to its `srom-section` (I–VI = the six sections in that order; default VI,
a webpage without DOI → V). A section may not have both literal and generated entries. Only the sections
an article uses are printed, in kanon order; a single section gets no subheading. Surnames in literal
entries: `[Mróz]{.smallcaps}, Lech.`

## refs.json (CSL-JSON) — conventions

Typed by Claude from the author's bibliography and notes, then verified: `cite_map.py audit --bib`
(against the original bibliography) and `check.py --keyed` (against the original notes).

| field | rule |
|---|---|
| `id` | `surnameYEAR`, ASCII, lower case; suffix for collisions (`nowak2010b`) |
| `type` | book, chapter, article-journal, article-newspaper, entry-encyclopedia, thesis, report, webpage, motion_picture, paper-conference |
| `author` / `editor` / `translator` / `director` | `{"family": "Mróz", "given": "Lech"}` — normal case, never capitals; particles per Kanon § 9.5 (the name's own language, LC NAF heading): a preposition particle is `dropping-particle` (`{"family": "Fuente", "given": "Alejandro", "dropping-particle": "de la"}` → note "A. de la Fuente", short form "Fuente", bibliography "Fuente, Alejandro de la", sorted under F); an article or fused particle (`La Fontaine`, American `Van Buren`) stays in `family`; Portuguese compound surnames sort under the last element — not expressible in CSL-JSON: keep the full surname in `family` and list the case when the person is a first author; institution `{"literal": "GUS"}` |
| `title` | as published; Cyrillic transliterated per kanon §9.6; an omission marked in the author's list (". . ." in a long early-modern title) → `[…]` (§ 3.5, § 4.1), the words stay |
| `title-short` | the short title for later citations, **with** `…` if truncated (`Dzieje Cyganów-Romów…`), the full title if short enough (`Cyganie na polskich drogach`); every work cited twice whose title has a subtitle needs one (the final build stops without it) |
| `original-title` | not printed (Kanon § 4.3, 09.12.2026: no translated titles in the apparatus); leave it out |
| `container-title` | journal / volume / encyclopedia / website |
| `volume`, `volume-title` | `t. 2: *Tytuł tomu*` |
| `issue` | numeric → "nr 5"; anything else verbatim (`"z. 2"`) |
| `edition` | verbatim after "wyd." (`"3"`) |
| `page` | article/chapter range, hyphen or en dash |
| `issued` | `{"date-parts": [[1985]]}`; press with day: `[[1928, 5, 3]]`; unknown year → leave out (prints `[BRAK ROKU]`) |
| `original-date` | first edition year for reprints (author-date "1985/2002") |
| `publisher`, `publisher-place` | never guessed; missing → `[BRAK WYDAWCY]`/`[BRAK MIEJSCA]` |
| `ISBN` | monographs after 1970 (kanon §9.1) — build warns if missing |
| `DOI` | bare `10.xxxx/…` |
| `URL`, `accessed` | web sources |
| `note` | physical-form remark, printed in ( ) at the end (`maszynopis pracy doktorskiej…`) |
| `citation-label` | the author-date label when a/b suffixes exist (`"Nowak 2010b"`) — used by cite_map |
| `srom-section` | `I`–`VI` override of the bibliography section |
| `srom-candidate` | set by `lookup.py missing` on a proposed entry for a work missing from the author's list; such an entry goes into refs.json only after the author confirms it (then the field is removed) |
| `srom-as-written` | the author's form of a field changed in refs.json — an approved correction (`{"editor": "Van Lannep", "publisher-place": "Droit"}`) or a form the Kanon prescribes (ALA-LC for the author's romanization, § 9.6: `{"author": "Byelikov", "title": "Istoriya Tsygan"}`); `author`/`editor` hold family names only, several in order separated by `;` (`"Kirey; Serdyuk"`); the audit, `cite_map scan` (the text's "Byelikov 2003") and `check.py --keyed` accept it, the build report lists it |
