# facts.md: facts and pitfalls (read only when a step points here)

## Instagram facts (re-check, they change)
Up to 20 slides, minimum 2; all slides are cropped to the first slide's aspect ratio; the profile grid shows a centered 3:4 preview: for 4:5 about 34 px are lost on each side (arithmetic: (1080 − 1350·3/4)/2). Sources disagree on when the limit went from 10 to 20 slides (2024 or 2025): name both, do not pick from memory.

## Default style
`assets/default-card.json` is the ready card for `assets/default-style.jpg` (colors taken with a pipette from the lossless original, so do not re-pick them from the JPG). Doodle style: cream paper, thick black wobbly frame, pink accents, beige pill plates, rounded bold headings with a pink underline, black line doodles with pink fills. Fonts: Nunito (latin + cyrillic).

## Fonts
Loading check: the `document.fonts` list with status `loaded` (accept.py does it). `document.fonts.check()` is useless (true for non-existent fonts). License: OFL for fontsource fonts.

## Chat-only mode (no files)
An HTML artifact with "Download all PNG as ZIP" and "Download PNG" buttons, progress "Processing slide X of Y...". Re-check library versions (at the time of checking: html2canvas 1.4.1, jsPDF 4.2.1; alternatives SnapDOM, modern-screenshot, html-to-image); test how they render fonts and SVG.

## Manual acceptance (if accept.py cannot run)
Words per slide; text sizes; margins by element box; overlaps (except nested); `scrollHeight` vs `clientHeight` with a 0.25-font tolerance; WCAG contrast on real colors (≥4.5, from 48 px ≥3); loaded fonts; grep for external URLs (except xmlns); handle everywhere.

## Pitfalls visible only by eye
- A word highlight in a heading (`background` on a span) covers the bottom of the line above if the heading line-height is below ~1.3: use line-height ≥1.3 on such headings. The script does not see this.
- Decoration (stickers) is checked by the script, but "meaning and beauty" (sticker centered on its oval, caption not detached from the heading) is visible only on contact.png.

## What is known about carousels (re-check; numbers from blogs and an old study, not strict rules)
- Instagram may show a carousel again, starting from slide 2, to people who did not swipe (Adam Mosseri, 2024; he also suggested music to get into video surfaces).
- Socialinsider (22 million posts, 2017–2020): average carousel engagement 1.92%; above 2% at 10 slides; mixing photo and video 2.33%; a "swipe" call 1.83% → 2%. Old data; do not apply to today without a caveat.
- No arrows or slide counters: little evidence they help, and Instagram shows dots itself.

## Optional technique: seamless panorama
One picture split across neighboring slides to nudge swiping. Not by default: harder to build and check (the seam must match to the pixel, no text on the seam).
