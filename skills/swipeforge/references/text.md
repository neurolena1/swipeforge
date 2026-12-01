# Step 2. Material type, plan and slide text

The carousel must be useful on its own: someone saved it and never opened the article, and they can still do or apply something. A retelling or a teaser of the article does not count.

## 2.1 Material type and payload (a separate step, before writing)
Read the source in full (cut nothing) and decide its type. If it is mixed, pick the main type and, if needed, a secondary one.

| Type | Payload on the slides |
|---|---|
| Instruction, guide | steps: what to do, where to click, what you get |
| Prompts, templates | the prompt or template itself (its core) |
| Tool roundup | name, what it is for, main limitation or price |
| Rules, checklist | rule + "do / don't" example |
| Mistakes | mistake → how to fix it |
| Comparison | criteria and the verdict "what fits what" |
| Case, personal experience | before → what was done (steps) → after, as a number → what to take away |
| News, update | what changed → what it gives you → what to do now |
| Opinion, reflection | thesis → argument → what follows for the reader |

**Long source (more than ~1,500 words, e.g. a full guide):** one carousel cannot hold all of it. Pick the most useful self-contained part (one section, or the steps plus the prompts) **plus what the reader needs before starting it**: tools or programs to install, accounts, requirements, cost. Without them the steps cannot be done, so they get their own slide. Write these parts to `source.txt` word for word and name them in `plan.md` as "Focus:". The rest of the article gets a link in the caption.

**Slides in another language than the source:** translate the parts you use into the slides' language as faithfully as you can, keeping every number and hedge, and save that translation as `source.txt`. The checks then compare the slides with it. Say in the reply that `source.txt` is your translation.

Write `plan.md` (outside the output folder). It is the only working file of this step:
```
Focus: section "How to start" (the article is a long guide)
Type: prompts + instruction
Why: the text has 5 ready prompts and 6 "how to start" steps
Main idea: <one sentence: what the reader will be able to do and where>
Payload:
- slide 2: "how to start" steps in Google AI Studio
- slide 3: the solar system model prompt
Hooks:
A. <variant> — 1/1/1/1 = 4 ← chosen
B. <variant> — 0/0/1/1 = 2
C. <variant> — 1/1/1/0 = 3
Quotes:
3 | <slide line with a number> | "exact quote from the text"
```
"Quotes" are needed only for slide lines with numbers and facts (a list marker "1. …" does not count). If a line's numbers come from different places in the text, join the quote fragments with " … ". Name the type and "Why" in the reply to the user.

## 2.2 Structure
- Slide 1 is the hook (2.4). Slide 2 is context or the first step, understandable without slide 1.
- Then one slide per payload item (merge close ones). The slide count follows from the payload (max 20); a number the user gives wins.
- The last slide is the takeaway + exactly one CTA in a `.cta` block: save, follow, go to a channel; a comment keyword only if the user said there is a lead magnet with an auto-reply (e.g. ManyChat).
- The hook or slide 2 promises what comes at the end (result, bonus from the text), and the last slide delivers it.
- A "who I am and why trust me" line only if it is in the user's text (desirable for cases and personal experience).
- After 1–2 dense slides (prompt, list) put a light one (a big phrase, number, picture) if the payload allows.
- No slide is text only: each has at least one visual anchor from the reference's slide types (a big number or word on a plate, a handwritten note, a frame with a picture, a sticker). Use the free space for that anchor or a larger font, not for empty bands.

## 2.3 Text (few rules, but strict)
- **Facts and numbers only from the text.** Keep hedges ("sometimes", "about", "up to", "or even"). Wording may be simplified. Do not fact-check the user's text. You write only the hook (from their words) and the CTA.
- **Clear without the article:** the heading names the point in plain words (the result, not a term), with one short "what it gives you" sentence under it. No term without an explanation.
- **Payload faithful to the source:** a prompt, template or step comes from the text. Shorten a long prompt to its core (what to do, what should come out, the main condition) using the original prompt's words, adding no new requirements. Put the full version in the caption or link to it.
- **Length:** heading ≤8 words; slide 1 ≤12 words total; slide 2 ≤20; regular slide text ≤25; a payload block `.prompt` (prompt, template, command) up to 45 words, font ≥34 px. A warning ("check against NASA data") as one line only if the result breaks without it; other caveats go to the caption.
- **Numbers as digits:** "6 steps", "at second 12", "1 time", item headings "1. …". In Russian too: «6 шагов», «на 12-й секунде».

## 2.4 Hooks (slide 1)
Write 3 variants and score one point per "yes": concrete (number, result, deadline)? pain or benefit? intrigue? clear in 2 seconds? Take a score ≥3. Variants with scores go into `plan.md`, section "Hooks". A hook is not a title ("How I…", "Introduction") and not a retelling of the caption.

## 2.5 Caption and alt text
- `caption.md`: the first ~125 characters are the hook; 3–5 keywords people would search for this topic on Instagram, woven in naturally; key facts and full versions of shortened prompts or steps (or a link to the article); caveats that did not fit on slides; the same CTA at the end.
- `alt.md`: 1–2 sentences per slide about what is on it, no emoji.
