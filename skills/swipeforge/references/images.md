# Step 3. Images

## Source order
1. **The user's images and screenshots** first. Work on a copy, do not change their meaning, do not crop faces. If a slide needs a screenshot, offer to take one in a single question; blur personal data (names, email, balances, tokens, chat lists). Put the screenshot's domain and date in "Sources".
2. **The app's built-in image generator**, if it exists and works without the user's keys (for example Codex `$imagegen`, Antigravity with Nano Banana). This is the default for illustrations and photos. Warn in the reply that generation spends usage limits.
3. **Code (SVG)** if there is no generator, it failed, or the limit ran out (say so), and also for diagrams, arrows and frames.
4. **The web under a free license**, only if the user asks: record the URL and license.

## Rules
- **One illustration style per carousel**, the one in the card (`illustration_style`). Do not mix photo cut-outs with line icons and flat drawings. If the generator stops halfway, finish in the same spirit or redo everything in code.
- An illustration shows the slide's meaning with a concrete object or action, not an abstract "boxes and bars" diagram.
- **No realistic people** unless the user gave their own photos: a generated person will be taken for the author. Hands, a silhouette from behind, objects are fine.
- No text, digits, logos or watermarks inside images. All text is in HTML.
- Generator prompt: object + style from the card (for example "b/w photo cut-out with white outline, grain, no background") + "no text". Use the same style part of the prompt for every image in one carousel.
- Embed images as data: URIs at a sensible size (long side ≤1200 px).

## No generator: draw in code (SVG), but make it decent
- **One object per slide**, large, centered, recognizable at first glance: a planet with an orbit, a map with a pin, a toy car, a brush and canvas. No "windows with bars" instead of meaning.
- **Simple shapes, one style for the whole carousel:** one stroke width, card colors only, 2–3 fills per object, no tiny details.
- **8% margin inside the frame:** no part touches the edge or gets cut (`accept.py` checks clipping).
- **No skew:** avoid skew and fake 3D unless you can verify the result; straight simple shapes look neater. A small rotation (up to the card's `tilt`) of a whole frame or plate is allowed when the reference does it.
- If a slide has no good simple object, skip the picture: make it a text slide of a type from the reference (big number, list, quote block). An empty diagram is worse than no picture.
- Look at every picture up close before handing over (see `qa.md`).
