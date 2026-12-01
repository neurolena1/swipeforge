# Step 4. Build

## Format
4:5, 1080×1350 px: the only format for now. Side margins ≥80 px.

## Background and tilt (from the card)
- Reproduce the card's `background` as the reference does it, slide by slide: if the reference's slides have different backgrounds (another color, texture, photo, pattern, or none), each slide type gets its own, and slides of the same type get the same one. Do not make all slides alike if the reference's are not. Draw it as close to the reference as you can see: CSS gradients, an SVG pattern or noise (`feTurbulence`), a small tiled PNG, shapes or lines, embedded in the HTML (data: URI, no external links), at the strength seen in the reference. A plain color where the reference has any texture, pattern or decoration is a style miss.
- If the card has a `tilt`, plates, frames and stickers are rotated by that angle (usually 1–3°, alternate the direction), text inside stays readable. Text blocks without a plate stay straight.

## Order
1. `python3 scripts/fonts.py fonts.css Name:weights …`: fonts (latin + cyrillic) are embedded into the CSS. Read only the script's final line.
2. One `carousel.html`: `<section class="slide" id="sN">`, colors and sizes in `:root`, h2 for headings, p for text, plates in `.box` (text inset ≥28 px), the handle `<p class="nick">@handle</p>` on every slide if the user gave one, CTA in `.cta`, `<html lang="en">` or `lang="ru"`.
3. **Flow layout:** a slide is `display:flex; flex-direction:column`, spacing via padding, a picture in a `flex:1` block (fills the height). Only the handle and small decoration (`.stk`/`.deco`) are positioned absolutely. This way nothing overlaps and there is no empty band at the bottom.
4. **Guides:** headings on slides of the same type sit at the same height and the same edge, so text does not jump while swiping (`accept.py` checks).
5. Highlighting a word in a heading: heading line-height ≥1.08, `box-decoration-break:clone` on the span.
6. `python3 scripts/export.py <folder>` → `slide-NN.png`.
7. Put every working file (`plan.md`, `card.json`, `source.txt`, `fonts.css`, templates, zips) in `_work/`, so the user's folder holds only the result.

## Don't
Slide counters or numbers, progress dots, "swipe" arrows (Instagram shows dots itself; replace labels like "SLIDE 01" from a reference with meaningful ones: "Prompt 1", "Step 2"). A different handle look on different slides: the handle is identical everywhere. System fonts (Arial, Georgia, Segoe…) and external fonts or links: embed every font you use with fonts.py, so the file looks the same everywhere and opens offline, `overflow:hidden` to hide overflow, text inside images.
