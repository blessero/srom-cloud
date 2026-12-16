# Working on a copy of the layout in InDesign (hands-on pass)

What the Tittel PTA pass of 14.12.2026 taught. It applies to any script that writes to an SROM .indd.

## Running scripts
- Run them through `osascript … do script … language javascript`, always inside `with timeout of N seconds`. The default
  AppleEvent timeout is 120 s, and a long step then reports "timed out" while InDesign carries on working. A second
  call sent in that state queues behind the first. Before sending anything else, check with
  `ps -o etime,%cpu -p <InDesign pid>`: ~100 % CPU means it is still working.
- **One small step per call, each ending in `doc.save()`**: moves; new frames; edits to existing frames; tags; parked
  images; the check and PDF export. If a step hangs and MB force-quits, InDesign reopens the copy with the unsaved part
  recovered. Read its state first (open document, `modified`, which frames exist). Then `doc.revert()` to the last save
  and redo only the lost step.
- A read-only script opens the file with `app.open(f, false)` and closes it with `SaveOptions.NO` in a `finally`. If the
  file is already open (MB is working in it), use that document and never close it.
- Item ids are stable across saves. Address frames by id (`doc.pageItems.itemByID(n).getElements()[0]`):
  `pageItems` returns generic objects until you resolve them.
- Reading a text attribute of a whole frame (`texts[0].fillColor`) throws "multiple values" when the run is mixed.
  Read `characters[0]` instead, and wrap every attribute read in try.

## What hung or broke
- **Text wrap + auto-height on a new caption frame below an image.** InDesign hung at 100 % CPU and MB had to
  force-quit it. The loop: auto-size changes the frame, the wrap moves the body text, the body text moves the frame.
  The fix: auto-sizing OFF, fixed bounds, fill the text, then a single `fit(FitOptions.FRAME_TO_CONTENT)`.
- **Placing a 12 000 px JPEG** (X1²-f, 36 MB uncompressed) is slow enough to trip a timeout. Place a `sips -Z 3000` copy
  from `sklad/links/`, which is enough for a pasteboard alternative. The full file goes in only when MB chooses the
  image.
- **A duplicated caption frame kept a stray tail.** The frame was duplicated from the Kraus caption. After `contents`
  was replaced, it still ended with the last words of the Kraus caption. After filling, compare
  `parentStory.contents` with the text you set (`fillText` in `indd_head.jsx` warns).
- **The pasteboard has limits.** Bounds far to the left of a left-hand page fail with "would leave the pasteboard".
  Park items to the right of the spread (x ≈ 345–470 mm), where MB parks his.
- A failed call can still leave something behind (an empty rectangle). Look for strays after any error.

## Moving an image to another page
- `item.move(page)` puts it on the target spread at an arbitrary position. Then shift it back with
  `item.move(undefined, [dx, dy])`. Setting `geometricBounds` instead would move the frame without its picture.
- Left page ↔ right page: the bleed and the gutter swap sides.
  - **Shift** (x + 170 mm on this 165 mm page) when the caption names positions such as „Po prawej”. The edict page kept
    its photo on the right this way.
  - **Mirror** (new x1 = 330 − x2) when items bleed off the outer edge (S12's two crops).
  - The dark band behind the images always spans the whole page: −4 → 165 on the left, 165 → 334 on the right.
- A move changes the text flow: pages that lose text push it on, pages that gain it pull it back. Find the anchor pages
  again after every move (`layout_map.py --anchors`).

- Last step of a pass that moved text or images: re-seat the asterisk notes, `sh ../srom-produkcja/scripts/gwiazdki.sh
  <backup dir> <file_CODE.indd>` (from this skill's folder; the file closed in InDesign), and read its `>> BY HAND` lines.

## Captions in frames
- MB's caption style is „Podpis LINIA”: Paper on the dark bands, Black on white, with an override per frame. Duplicate a
  caption frame of the right colour (on a band: one without wrap; on white: one with a bounding-box wrap and a 6 mm
  bottom offset, like the Doerstling caption), then set its bounds and text.
- Italics through the character style „Kursywa”. Write the text with `*…*`, as `podpisy.md` does, and convert it into
  ranges.
- Change MB's own frames with find/change inside that frame's story only: a fact, a typo, a page reference. Never
  re-set his text wholesale.

## Tags
- A GREP over the main story removes the decided tags: ` ?\{[A-E] (code|code…)\}` → "". The open ones are listed and
  kept.
- A tag that stood alone leaves an empty paragraph in the style „ZNACZNIK ilustracji”. Delete those paragraphs, and
  only those: the empty „Tekst” paragraphs are MB's spacing.
