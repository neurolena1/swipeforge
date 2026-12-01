# Step 1. Style → card `card.json`

One reference = one card = one carousel. Do not mix styles.

## There is a reference
- **JSON:** use it as is, do not invent anything.
- **Image:** build `card.json`: background, accents, text color, corners, outlines, 2–3 slide types, decoration, fonts (must support the slides' language, e.g. Cyrillic for Russian), illustration style (photo cut-outs / flat drawings / line icons / doodles), the background and what is on it, and the tilt of plates and frames (in degrees). Look at the reference up close and describe the background exactly as you see it, in your own words: any texture, grain, pattern, gradient, photo, shapes, lines or a plain color. Do not pick from a fixed list and do not skip a detail because it looks like noise: what repeats on the reference's slides is part of the style. Take colors with a PIPETTE from the file (PIL, most frequent exact pixels), not by eye. If the user is around, show the card in one line.
- **Both:** numbers from the JSON, character and composition from the image.

## No reference
1. If the user described a style in words, build the card from the description.
2. Otherwise use the default style: `assets/default-card.json` (ready card, no pipette needed) and, if you want to see it, `assets/default-style.jpg`. Say in the reply that the default style was used.

## Required in the card
- `colors`: every color that will appear on slides (used by the palette check). Do not use colors outside the card.
- `illustration_style`: one value for the whole carousel.
- `background`: a free description of what the reference's background looks like (colors, texture, pattern, shapes, anything that repeats) and how to draw it; `tilt`: how many degrees plates and frames are rotated (0 if straight). Both are applied on every slide in step 4 and checked by eye in step 5. If you are unsure, crop a part of the reference's background, enlarge it and look again.
- `slide_types`: 2–3 layout types that repeat.
- One heading look for the whole carousel: case, alignment, with or without a plate.

Save `card.json` in `_work/` (a subfolder next to the output folder, not in the output folder) and pass it to `accept.py --card`.
