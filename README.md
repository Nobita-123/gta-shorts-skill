# GTA Shorts Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Claude](https://img.shields.io/badge/Claude-Skill-blue.svg)](#install)
[![Muse](https://img.shields.io/badge/Muse-Skill-blue.svg)](#install)
[![Antigravity](https://img.shields.io/badge/Antigravity-Skill-blue.svg)](#install)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](#install)

A daily GTA 6 viral-shorts workflow as an Agent Skill — find fresh strange/funny moments, cut under-20-second vertical clips, add hook captions, credit the source, check for repeats, and post 3–4 a day.

Proven in production: **48 shorts posted to @sam.ai.expert (28 Nov – 7 Dec 2026)**, same clips to Facebook Page "Gta 6". Week 1: 820 views in 7 days, 79% from non-followers.

## Say hi — it asks you first

Download the repo, say **hi**, and the skill sets you up before it makes a single video. It asks 6 quick questions, each with tappable options, like buttons:

> **Hi, I'm GTA Shorts — I make your daily GTA 6 viral shorts.**
> Let's set you up in under a minute. First question:
>
> **How many videos do you want per day?**
> 1. 3 videos a day
> 2. 4 videos a day — recommended
> 3. 5 videos a day
>
> **Where should the shorts go?**
> 1. Instagram only
> 2. Facebook only
> 3. Both Instagram + Facebook — recommended
>
> **What style should the batch lean into?**
> 1. Animal first — gator / shark / tiger — recommended
> 2. Balanced mix
> 3. Reaction first
> 4. Physics fails first

Then it shows your setup, asks for confirmation, and saves it. Next time you say hi, it does **not** ask again — it just offers today's batch.

Prefer the terminal? Same 6 questions, same options:

```bash
python3 skills/gta-shorts/scripts/setup.py
```

Or in Antigravity / Claude, run the slash command: `/gta-setup`

Full onboarding script: [`skills/gta-shorts/references/onboarding.md`](skills/gta-shorts/references/onboarding.md)

## Does it work on Claude, Muse, and Antigravity?

**Yes — one repo, all three.**

All three use the same open Agent Skills format: a folder with a `SKILL.md` file, with `name` + `description` in the frontmatter. Google adopted Anthropic's format, so compatible Claude Code skills can run in Antigravity. Antigravity added skills on 13 Jan 2026.

No separate versions. Same files, same scripts, same workflow on all three. Only the install path is different.

| Agent | Where the skill lives |
|---|---|
| Claude Code | `~/.claude/skills/gta-shorts/` |
| Muse | `~/workspace/custom-skills/gta-shorts/` |
| Antigravity — workspace | `<workspace>/.agents/skills/gta-shorts/` |
| Antigravity — global | `~/.gemini/config/skills/gta-shorts/` |

Antigravity workspace scope is `<workspace-root>/.agents/skills/`, global scope is `~/.gemini/config/skills/` for Antigravity 2.0.

## Install

```bash
git clone https://github.com/<your-username>/gta-shorts-skill.git
cd gta-shorts-skill
./install.sh --target claude # or: muse, antigravity, antigravity-global, all
```

The installer copies the skill to the right folder, then offers to run setup. No cloud, no API key, no build step.

### Manual install

**Claude Code**
```bash
cp -r skills/gta-shorts ~/.claude/skills/gta-shorts
```

**Muse**
```bash
cp -r skills/gta-shorts ~/workspace/custom-skills/gta-shorts
```

**Antigravity — this project only**
```bash
cp -r skills/gta-shorts.agents/skills/gta-shorts
```

**Antigravity — every project**
```bash
cp -r skills/gta-shorts ~/.gemini/config/skills/gta-shorts
# also works with the installer:
npx skills add <your-username>/gta-shorts-skill -a antigravity
```

After installing, restart the agent / start a new session, then just say: **hi**

## What's inside

```
skills/gta-shorts/
SKILL.md # the skill — first-run onboarding is section 1
config.example.json # example setup — copy to gta-shorts-config.json
scripts/
setup.py # NEW: interactive first-run setup, 6 questions
make_caption.py # caption + follow hook + hashtags
make_batch.py # plan a 4-short batch — duplicate check + captions
check_duplicate.py # no-repeat check against posted-log.md
validate_short.py # duration / size / audio check (<=20s, 1080x1920)
references/
onboarding.md # NEW: exact onboarding script for the agent
workflow.md # full daily workflow, step by step
caption-templates.md # hook style, caption format, hashtags
viral-moments.md # what works: gator/shark/tiger, reaction, physics fail
posting-checklist.md # Instagram + Facebook posting checklist
examples/
example-batch.md # a real 4-short batch (#45-48, 7 Dec 2026)
posted-log-template.md # copy this to posted-log.md in your work folder
.agents/workflows/
gta-setup.md # Antigravity: /gta-setup
gta-daily-batch.md # Antigravity: /gta-daily-batch
.claude/commands/
gta-setup.md # Claude Code: /gta-setup
AGENTS.md # shared rules, read by Claude, Antigravity, Cursor
GEMINI.md # Antigravity-specific notes
install.sh # one-command installer
tests/
test_scripts.py # tests for the scripts
CONTRIBUTING.md # how to contribute
```

## Your setup — saved once, used every day

After onboarding, your answers live in `gta-shorts-config.json`:

```json
{
"videos_per_day": 4,
"platforms": ["instagram", "facebook"],
"instagram_handle": "@sam.ai.expert",
"facebook_page": "Gta 6",
"style": "animal-first",
"max_seconds": 20,
"follow_hook": true,
"instagram_time": "19:16 PKT",
"facebook_time": "09:08 PKT"
}
```

Change it any time: run setup again, or say "change my setup" in chat.

## Daily use

1. Say "make today's batch".
2. The skill finds fresh high-view GTA 6 videos (last 2–7 days).
3. Picks 3–4 strange/funny moments, checks duplicates.
4. Cuts to <20s vertical (1080x1920, 25fps).
5. Adds hook caption (0–4s), cover frame, caption file.
6. Logs it, posts Instagram 19:16 PKT, Facebook 09:08 PKT.

## Rules

- 3–4 new shorts/day, no repeats, ever.
- Under 20 seconds, vertical only.
- Credit the source on-screen + in the caption.
- Every caption ends with: `Follow @sam.ai.expert — new GTA 6 moment every day 🎮`

## License

MIT. The skill, scripts, and templates are original. GTA 6 footage in example logs belongs to its original creators — always credit them, and only use short excerpts.
