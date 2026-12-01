---
name: swipeforge
description: "Builds Instagram carousels in 4:5 (1080x1350, the only format for now) from the user's text or topic, in the style of a reference image or JSON (or the built-in default style). Works in English and Russian. Output: HTML and one PNG per slide, caption and alt text. Also edits a finished carousel (carousel.html): change, add or remove a slide, its text or picture. Uses the user's images and screenshots first, then the app's built-in image generator, then SVG drawn in code. Not for videos, regular documents or PPTX."
---

# Swipeforge (router)

This file only routes the work. Each step lives in its own file in `references/`: read a step file when you reach that step, and do not read the others. Scripts in `scripts/` print one line per slide: read their output, not the HTML (it holds base64 fonts and images, ~100 KB+).

## 0. Parse the request (no file reading yet)
Decide five things and write them as one line at the start:
- **Reference:** image / JSON / both / none (none → the default style in `assets/`).
- **Text:** the user's ready text / topic only.
- **Images:** the user's own images or screenshots / none; does this app have a built-in image generator.
- **Slide count:** given / not given (count follows the material). The format is always 4:5, 1080×1350; if the user asks for another one, say that only 4:5 is supported for now.
- **Language:** the language of the user's text, unless the user asks for another. Slides, caption and alt text are all in the same language, even if the user only said "slides in English" and writes to you in another language. Only an explicit request ("caption in Russian") gives the caption or alt text its own language. Scripts understand English and Russian; for other languages the number-word checks are skipped.

## Route
| Step | When | Read |
|---|---|---|
| 1. Style | always | `references/style.md` |
| 2. Material type, plan, hooks, text | always: `plan.md` first, then slides | `references/text.md` |
| 3. Images | if slides will have pictures | `references/images.md` |
| 4. Build | always | `references/build.md` |
| 5. QA | always, after the build | `references/qa.md` |
| Edits to a finished carousel | when asked to change a slide or element: this route instead of steps 1–5 | `references/edit.md` |
| Instagram facts, pitfalls | only when a step points to it | `references/facts.md` |

If `references/` or `scripts/` is missing, tell the user and do not rewrite them without permission.

## Questions
At most one question, and only when the result would clearly be wrong without the answer (for example, which picture goes where). If the user said "no questions", decide yourself and say what you chose.

## Reply to the user (short)
Material type and why (one line); what was made and where the files are (slides, carousel.html, caption.md, alt.md); "N slides: one per point of your text"; which of the 3 hooks was chosen and its score; what the scripts checked; what was NOT checked; where the images come from (user's, generator, code, web with license); which slide is weakest compared to the reference. Mention that music can be added when publishing. Do not write "everything is perfect".
