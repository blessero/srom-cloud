# Image tagging (assets / illustrations / photos), stage INJECT

MB asks for a fresh InDesign file of an article with its images **marked, not placed** (also: "asset tagging",
"photo tagging", "znaczniki ilustracji"). He places the images himself.

**Input**
- the article's DOCX built from the **current** Word master, with its `_postimport.jsx` (check first: `docx_in.py` of
  the master equals the delivered `_pl.md`; if not, take back and build);
- srom-ikonograf's sheet `work/<id>/ikonografia/kontaktowka.json`: `pick` 1 = główne, 2 = dodatkowe (the set of the
  author's "Proposed illustrations" page), `cls` = rights tier;
- title-block data from the volume's master CSV (an open question on any of them is said, not guessed).

**Judgment (Claude).** Read the whole text and the sheet (the passages are on the author review page's data,
`ikonografia/author_review/review.json`). Each picked image goes **after the paragraph** it belongs to or best fits.
All tags of one anchor go into one line (since 09.12.2026), so the `lines` grouping in the spec no longer changes the
output: put the ids of one anchor in one list. Order them as the text mentions them, a pair (two pages or details of
one document, an original beside its copy) side by side. An image with a caption already in the text goes after the
paragraph before that caption. A sentence the author's caption splits: after the block quote that finishes it.

**Spec:** `srom-produkcja/work/<id>/sklad/tags.json` (relative paths count from its folder; `sheet` and `postimport`
default to `../ikonografia/kontaktowka.json` and the DOCX's own script):

```json
{"name": "Pahulich_t19",
 "docx": "../../../../srom-tlumacz/work/pahulich/build/pahulich_pl.docx",
 "author": "Lesia Pahulich", "affiliation": "University of Vienna",
 "title": "…", "running_head": "Lesia Pahulich – Jak z Romów uczyniono rasę", "page_start": 1,
 "markers": [{"after": "a fragment of the paragraph, found once in the text",
              "lines": [["S2-f", "S2-g", "S2-a"]]}]}
```

**Run** (venv Python): `image_tags.py <tags.json> --check` → `TAGS CHECK OK` (every pick tagged once, every anchor
found once), then without `--check` on the Mac → `TAGS OK n markers …`. The build runs InDesign hidden, leaves open
documents alone, and fails on an unclean post-import check, overset text, a footnote count other than the DOCX's, any
image, a missing font, or tags in the exported PDF that differ from the sheet. It never overwrites an `.indd`.

**The marker:** `{S1-a} ■ A` (since 09.12.2026; before: `{A S1-a} ■`): bold; a Zapf Dingbats square, green = główne, yellow = dodatkowe;
then the tier letter in the contact sheet's tier colour (A green, B blue, C ochre, D rust, E purple); all tags of an anchor in one line after its paragraph, one space
between tags, no empty lines (a line may wrap in the layout). Marker lines are paragraph style **ZNACZNIK ilustracji**, so they can be found and removed in one go.
These styles exist only in this working file, never in the template.

**Output:** `<name>.indd` and `.idml` beside the spec. Report: the groupings and any placement that was a judgement;
images that need a permission or have a doubt (sheet and `ikonografia.md` § 6); what is left for after the images
(asterisk notes are already seated; re-seat them with `gwiazdki.sh` → `srom_final_pass.jsx`, bookmarks, DOI links). One STATUS
line for the text.
