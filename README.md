# Swipeforge

**English** · [Русский](README.ru.md)

An Agent Skill that turns your text or an article into a ready Instagram carousel in the style of any reference. Format: 4:5 (1080×1350), the only one for now. You get one PNG per slide, a caption and alt text. It works in English and Russian.

![Example carousel](docs/example-en.jpg)

You give the agent your text (or a link to an article) and, if you like, a reference image. The agent:

1. Takes the colors, fonts and layouts from the reference. Without a reference it uses the built-in doodle style.
2. Works out what kind of material it is (a guide, prompts, mistakes, a case…) and plans **useful** slides: steps, ready prompts, rules. Not just a retelling.
3. Writes 3 hooks, scores them and picks the best one.
4. Builds the slides in HTML and exports a PNG for each.
5. Runs scripts that check: facts and numbers come only from your text, words per slide, font sizes, contrast, overlaps, margins and the CTA. Then it looks at every slide itself.

## Works with

| App | How to add the skill |
|---|---|
| Claude (claude.ai, Claude Desktop) | upload the ZIP in Settings |
| Claude Code | copy the folder to `.claude/skills/` |
| OpenAI Codex | copy the folder to `.agents/skills/` |
| Google Antigravity | copy the folder to `.agents/skills/` in the workspace |

The skill is one folder, `skills/swipeforge/`, in the open Agent Skills format.

## Requirements

- Python 3.9 or newer
- `pip install -r requirements.txt`, then `python -m playwright install chromium`
- Node.js (npm), so the agent can embed fonts

Check everything with `python skills/swipeforge/scripts/check_env.py`. You can also just ask the agent to check the requirements and install what is missing.

## Install the skill (no terminal needed)

**Claude (claude.ai and Claude Desktop).** Download `swipeforge.zip` from [Releases](../../releases), open Settings → Capabilities → Skills and upload it. Your plan must include skills, and code execution must be on. You can also build the ZIP yourself: `python tools/make_zip.py` (it goes to `dist/`).

**Claude Code.** Copy `skills/swipeforge/` to `.claude/skills/` in your project or in your home folder.

**OpenAI Codex.** Copy `skills/swipeforge/` to `.agents/skills/` in your project or home folder, or ask Codex to run `$skill-installer` with the folder's GitHub URL. Restart Codex if the skill does not show up.

**Google Antigravity.** Copy `skills/swipeforge/` to `.agents/skills/` in your workspace and start a new session.

## Use it in the chat

Codex: `$swipeforge`, Antigravity: `/swipeforge`, Claude: just ask, or name the skill.

```
$swipeforge Make an Instagram carousel from this article: https://hub.neurolena.one/blog/ai-video-editing-agent/
Style: the attached image. Handle: @myhandle
```

- **Style:** attach a reference image (a screenshot of a carousel you like) or a JSON with colors and fonts. Without one, the default style is used: [`assets/default-style.jpg`](skills/swipeforge/assets/default-style.jpg).
- **Text:** paste your text or give a link. For a long article the agent picks the most useful section and links to the rest in the caption.
- **Language:** slides come out in the language of your text. Ask if you want another one.
- **Images:** your own images and screenshots come first. Otherwise the agent uses the app's built-in image generator (for example, `$imagegen` in Codex), which spends your usage limits. If there is no generator, it draws simple SVG doodles in code.
- **Edits:** `$swipeforge On slide 3 make the heading shorter`. The agent changes only that slide, without rereading the whole carousel. It can also add or remove a slide. In a new chat, name the skill so the agent uses its edit route; in the chat where the carousel was built, plain words are enough.

## Examples

All three carousels were made by **OpenAI Codex** with this skill. Codex made the illustrations with its built-in image generator. Where the skill's checks flagged weak spots, Codex fixed only those slides through the edit route.

- [examples/en](examples/en): from the article [How to edit video with an AI agent](https://hub.neurolena.one/blog/ai-video-editing-agent/) (in Russian), in the default style with no reference attached. The checks flagged empty space on 3 slides, and Codex fixed only those.
- [examples/en-red](examples/en-red): the same article, in the style of an attached reference. Built in one go, without edits.
- [examples/en-custom-style](examples/en-custom-style): from the article [How to bring AI into a business](https://hub.neurolena.one/blog/kak-vnedrit-ii-v-biznes/) (in Russian), in the style of another reference.

![Red style example](docs/example-red.jpg)

![Custom style example](docs/example-en-custom.jpg)

## Saving tokens

- The scripts print one short line per slide, so the agent never needs to read the heavy HTML. That file is several hundred KB because fonts and images are embedded in it.
- An edit goes through `slide.py`: the agent reads one slide (about 2 KB) instead of the whole file.
- Image generation spends your app's usage limits. Code-drawn pictures do not.

## Limitations

- The scripts check text, layout and readability. They cannot tell whether a picture makes sense or is drawn neatly. The agent looks at the slides for that, but give them a look yourself too.
- Only one format for now: 4:5 (1080×1350).
- The text checks (numbers written as words, hedges, hook) know only English and Russian.
- The agent does not fact-check your text. Facts and numbers are taken from it as they are.
- In claude.ai the sandbox may have no access to npm or to downloading Chromium, depending on your plan and settings.
- Instagram rules (up to 20 slides, the 3:4 grid preview) change over time. `references/facts.md` asks the agent to re-check them.

## Disclaimer

An independent project. It is not affiliated with or endorsed by Instagram, Meta, LinkedIn, OpenAI, Anthropic or Google.

## License and credits

MIT © 2026 NeuroLena. The fonts used in the examples keep their own licenses; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## About

Made by **NeuroLena**: [neurolena.one](https://neurolena.one) · Telegram [@neurolena1](https://t.me/neurolena1) · Instagram [@neurolena1](https://instagram.com/neurolena1)

Also by NeuroLena: [video-effects-pack](https://github.com/neurolena1/video-effects-pack), 47 video effects for vertical videos.
