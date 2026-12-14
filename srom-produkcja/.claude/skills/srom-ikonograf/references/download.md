# Assets download („assets”, „illustrations download”, „photo download”; MB 06.12.2026)

MB asks for the image files of an article, or of any group of images: the print-resolution copies, in one folder he can
open. It is not marking images in InDesign (srom-produkcja, image tagging) and not sourcing (SKILL.md steps 1–5).

## What MB gets
- Folder `Redakcja/2. Output/Illustrations/<Name>/`, one per request: `<Name>` is the text (`Pahulich`, `Ostendorf18`,
  `Zapytanie slavery19c`); for a group tied to no record, a short plain name that says what it is.
- Files named by the contact-sheet code, then the original file name as the source gives it (MB 14.12.2026):
  `S4-b_<original>.tif`; a better copy `S4-b_LK_<original>.jpg`, a second one `S4-b_LK2_<original>.jpg`. A file MB or a
  session already has is renamed the same way (its download address: `mdls -name kMDItemWhereFroms`). The
  format stays as served. No record: a short slug per image.
- `download_log.md` in the same folder whenever something could not be had, for any reason: code, address, why, when.

## Which images
What MB names. „The selected ones”, „the Proposed illustrations”: the author review page's set (`--set review`, the
default when the page exists). Otherwise the rows picked główne or dodatkowe (`--set picks`). Better copies where
available, always: the row's `alt`, and any found on the way.

## Run (on the Mac; `S` = this skill's scripts)
1. `python3 "$S/assets_download.py" <record dir> --dry-run`: read the addresses it will use.
2. The same without `--dry-run`. It paces itself, never overwrites, and writes the log.
3. Work through the log by hand: find the file (recipes below), put the lines `name<TAB>url` in a list in the
   scratchpad, run `… <record dir> --list <list.tsv>`. A file made by hand (a page taken from a PDF) goes into the folder
   as `<code>_<original name>`; the next run drops its line. What no script tried (a copy you could not open in the browser):
   `--note <code> <url> "<reason>"`.
4. **Look at every file** (a montage): the right page, the right object, the edition the row says, no error image or
   cover. Anything that does not square is a doubt (`ikonografia.md` § 6) and the first thing MB hears.
5. Report: how many, where, what is missing and why, files too small for print (long side under about 1500 px).

## Finding the largest file (tested 06.12.2026, Pahulich: 30 images, 11 better copies)
| source | how |
|---|---|
| MDZ, Bodleian, Commons, IA page | done by the script from the object page |
| culturalia.ro | the script asks its API; the master is under `resource.culturalia.ro/public/`, not `/public/minified/` |
| Internet Archive, Google-scanned book | `page/nK.jpg` can be under 800 px; the item's PDF holds the 600 dpi page: `pdfimages -list`, then take that page's image |
| Polona books on Commons (one file a page) | list with `list=allimages&aiprefix=<title>`; sort by the number in brackets; step to the chapter by the printed folio numbers |
| DjVu on Commons | `thumb.wikimedia.org/…/page<n>-1920px-<file>.djvu.jpg` (standard widths only); `n` = printed page + a fixed offset, checked by eye |
| DSpace (BCU Cluj) | the item page links `/bitstream/…jpg` |
| Pandora viewers (La Laguna) | one PDF a page: `pdf.raw/<name>.pdf?query=id:%22<id>%22&page=<n>`; `pdfimages -j` gives the original JPEG |
| cimec (clasate.cimec.ro) | `medium/imagini32/<hash>.jpg` on the record page |
| Cambridge Core, open-access article | the figure's `static.cambridge.org/binary/…_fig<n>.png` link; the rights class does not change with the copy |

## Never
- Work round a bot check or a refusal (403, 429, CAPTCHA, a proof-of-work page, a login): log it, give MB the link.
- Take a copy's date or edition from its upload's title: open its title page or front matter (S3-c: an Internet Archive
  item dated 1619 was a later reprint, and had reached the author review page).
- Enlarge a small file, or pass a working copy (`author_review/src/`, `miniatury/`) off as the holder's file: if only
  that exists, copy it and say so in the log (`--note`).
