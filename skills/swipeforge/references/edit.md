# Edits to a finished carousel

An edit is not a new build. Do not reread the whole skill and do not open `carousel.html` in full: it holds base64 fonts and images, tens of thousands of tokens.

## Order
1. `python3 scripts/slide.py list <folder>` — find the slide (if the user described it in words instead of a number).
2. `python3 scripts/slide.py get <folder> N > sN.html` — markup of this slide only, images replaced with `[[IMG1]]` labels.
3. Edit `sN.html`: text, size, color, block order. Leave `[[IMGk]]` labels alone unless you replace the picture.
   - New picture: generate or draw it as in `images.md`, put its data: URI in place of the label.
   - **New slide:** take a neighboring slide of the right type as a template (`get` it), write the new text, keep or replace its `[[IMGk]]` labels, then `slide.py add <folder> N new.html M` (N = position of the new slide, M = the template slide whose images the labels refer to). A slide that is no longer needed: `slide.py del <folder> N`. After add/del re-export all slides (numbers shift) and update `plan.md`, `caption.md`, `alt.md`.
   - A change for all slides (color, font, spacing): `slide.py css <folder>`, change the variable or rule in `<style>`, not each slide.
4. `python3 scripts/slide.py put <folder> N sN.html`.
5. `python3 scripts/export.py <folder> N` — re-export only the changed slides (all of them if shared styles changed).
6. Usual checks: `accept.py` and, if text changed, `check_text.py` (add to "Quotes" in `plan.md` if new numbers appeared). Look only at the changed slides by eye.
7. If the edit changes slide text, update that line in `caption.md` and `alt.md`.

## Rules
- Change only what the user asked for; leave other slides alone.
- Text edits follow the same rules as the build: facts and numbers from the user's text, word limits.
- In the reply: which slides changed and what was rechecked.
