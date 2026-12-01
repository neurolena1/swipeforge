# Step 5. QA (in order, cheap first)

Working files live in `_work/`, outside the output folder: `plan.md` (type, payload, hooks, quotes), `card.json`, `source.txt` (the user's text as is; in the "topic" branch, your plan with facts).

## 1. Text: `check_text.py`
`python3 scripts/check_text.py <folder> --source source.txt --plan plan.md`
Catches: missing plan.md sections; a payload item not on its slide; a line with a number without a quote; a quote not found in the text; a number not from the text; a lost hedge; no `.cta` on the last slide or more than one; numbers written as words; too many words on slides 1–2; a title-like hook; a paragraph of the text that made it neither to the slides nor to the caption (put what did not fit into `caption.md`). Language (English/Russian) is detected from the source.

## 2. Design and readability: `accept.py`
`python3 scripts/accept.py <folder> --card card.json [--nick @handle]`
Catches: words in headings and text, font sizes, fonts that are not embedded, margins, overlaps (text over other blocks, block over block, decoration), overflow, fonts not loaded, external links, the handle, palette vs card, inconsistent headings, mixed photos and drawings, parts of an SVG picture outside its frame, a picture that is too small, gaps between blocks, empty bands inside a slide (from pixels); then `readable.py`: all text ≥34 px (handle ≥24, sources ≥30), contrast from real pixels, text on a busy background (pattern, lines), clashing colors, an empty band at the bottom.
Fix until both scripts say "ok".
**Fixes are targeted:** by the slide numbers in the remarks (`sN …`). If you build with your own script, fix the script and rebuild; if you edit the HTML, use `slide.py get/put` (see `edit.md`). Re-export only those slides (`export.py <folder> N`), then run the checks again. Never open the whole `carousel.html`.

## 3. By eye
Scripts do not see crookedness or meaning inside pictures, so this step is mandatory.
- First `contact.png`. Then **every slide with a picture up close** (full size or 2 slides side by side), checking: nothing cut off, nothing crooked or skewed, nothing overlapping by accident, pictures in one style. If in doubt, fix it.
Questions:
- Is the hook readable in 2 seconds on a small preview?
- Saved it and never opened the article — can I apply it? Is the payload from `plan.md` on the slides, not a retelling?
- Is the text clear to someone who never saw the source (see "Text" in `text.md`)?
- Are pictures in one style and do they show the slide's meaning? No people, text or artifacts in generated images?
- Does it feel like the reference (colors, texture, slide types)? Put the reference and a slide side by side and compare the background up close: does each slide have the texture, pattern or decoration that the matching slide of the reference has (they may differ from slide to slide, as in the reference), and are plates and frames tilted as in the reference? A plain background where the reference has anything on it is a miss: fix it or name it in the reply.
- Does any slide hold text only, with no visual anchor?
- Does a word highlight cover letters of the neighboring line?
Name anything you did not fix in the reply.
