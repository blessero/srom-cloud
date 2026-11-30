# The redline spec (input of `scripts/build_redline.py`)

A spec is a Python file that defines two names:

- `BLOCKS`: the document in order. Each block is `(style, orig, new)`:
  - `style`: `title`, `subtitle`, `label`, `h1`, `h2`, `h3`, `p`, `li`, `caption`, `source`, `bib`;
  - `orig`: the author's text of that paragraph (line breaks and hyphenation removed, italics kept as `*…*`);
  - `new`: our version. `new = None` deletes the paragraph; `orig = None` inserts one.
  - A table is `("table", rows)`, each row a list of cells `(orig, new)`; `new = None` keeps the cell.
- `COMMENTS`: `{id: text}`; a line break in the text starts a new paragraph of the comment.
- Optional `TITLE` (the document's title property; otherwise the first block + " – redakcja").

Markup inside `new`:

| | |
|---|---|
| `*kursywa*` | italics (a change of italics shows as a format change) |
| `⟪c3⟫…⟪/c3⟫` | the range comment 3 is anchored to |
| `⟦text⟧` | an inserted footnote (round 1: don't) |
| `⟦*:text⟧` | a footnote with an asterisk mark (title note) |

The builder diffs sentence by sentence: a lightly edited sentence shows word-level changes, a rewritten one is
replaced whole, so the author can follow it. Rejecting all changes in Word gives `orig`, accepting all gives `new`.

## Writing it by operations (recommended)

Keep the author's text and apply named operations per paragraph, so every change is deliberate and checked. The
Pawęzka round-1 spec shows the pattern (`workspace/srom-produkcja/work/pawezka/redakcja/pawezka_redakcja_v3_spec.py`):

- `mech()` applies the silent house-style changes (dashes, number ranges, Porajmos, unnumbered headings);
- `OPS = {"<unique words of the paragraph>": [ops…]}`, where an op is
  `("rep", old, new)` (must be found), `("set", text)` (rewrite the paragraph), or
  `("c", phrase, comment)` (anchor a comment on the phrase; ids are numbered in order);
- every key must match exactly one paragraph, every key must be used, every `rep` and anchor must be found
  (asserts), so a typo in the author's text (his "zespółu") stops the build instead of passing silently;
- paragraphs we add go in after a named paragraph (`ADDED_AFTER`), with `orig = None`.

## Checks

```
python3 build_redline.py <spec> <out.docx> --date 2026-11-30T22:50:00Z
python3 build_redline.py <spec> --stats
python3 build_redline.py <spec> --texts <tmpdir>     # orig.txt / new.txt for the reject/accept comparison
```
