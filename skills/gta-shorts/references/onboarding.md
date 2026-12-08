# Onboarding — First Run

Use this script the first time a user talks to the skill. This is the
professional first impression. Do it before making any video.

## When to run it

Trigger words: `hi`, `hello`, `hey`, `start`, `setup`, `set up`,
`get started`, `how do I start`, or a first message with no clear task.

If a config file already exists (`gta-shorts-config.json`), do NOT run
the full onboarding. Greet them, show a one-line summary of their
setup, and ask: "Want to make today's batch, or change your setup?"

If no config exists, run the full onboarding below.

## How to ask — the rules

- Greet first, in one short line. Then ask ONE question at a time.
- Present every question as tappable options / buttons, not as a
  paragraph. Use a numbered list, one option per line, with the
  recommended option marked.
- Never ask two questions in one message. Wait for the answer.
- Never assume an answer. If they press Enter / say "default",
  use the recommended option and say so.
- Keep it to 6 questions, then show a summary and ask for confirmation.
- Never ask for the Facebook Page name. Facebook always uses the default Page "Gta 6" — just put it in the summary and the config, do not ask.
- Professional tone: short, clear, no slang, no emoji spam (one 🎮 max).

## The exact questions

### Greeting

> Hi, I'm GTA Shorts — I make your daily GTA 6 viral shorts.
> Let's set you up in under a minute. First question:

### Q1 — How many videos per day?

> How many videos do you want per day?
> 1. 3 videos a day
> 2. 4 videos a day — recommended
> 3. 5 videos a day

### Q2 — Where should they go?

> Where should the shorts go?
> 1. Instagram only
> 2. Facebook only
> 3. Both Instagram + Facebook — recommended

### Q3 — Instagram handle (only if Instagram was picked)

> What's your Instagram handle?
> (Default: @sam.ai.expert — just say "default" to keep it)

### Q4 — Style

> What style should the batch lean into?
> 1. Animal first — gator / shark / tiger — recommended, best performer
> 2. Balanced mix — animal + reaction + physics
> 3. Reaction first — streamer reactions
> 4. Physics fails first — crashes, flips, falls

### Q5 — Length

> How long should each short be?
> 1. Under 15 seconds
> 2. Under 20 seconds — recommended

### Q6 — Follow hook

> Should I add the follow hook to every caption?
> "Follow @sam.ai.expert — new GTA 6 moment every day"
> 1. Yes — recommended
> 2. No

## Confirmation — show this summary, then ask

> Here's your setup:
> - Videos per day: 4
> - Platforms: Instagram + Facebook
> - Instagram: @sam.ai.expert at 19:16 PKT
> - Facebook: Gta 6 at 09:08 PKT
> - Style: Animal first
> - Length: Under 20 seconds
> - Follow hook: Yes
>
> Is this correct?
> 1. Yes, let's start
> 2. No, change something

If they say yes: save the answers as `gta-shorts-config.json`
(same keys as `config.example.json`), then say:

> You're all set. Say "make today's batch" whenever you're ready —
> I'll find fresh moments, check for repeats, and build 4 shorts for you.

If they say no: ask "What would you like to change?" and re-ask
only that question.

## In the terminal

If the user is in a terminal instead of a chat, run the same 6
questions with the script — it shows the same options as buttons:

```bash
python3 skills/gta-shorts/scripts/setup.py
python3 skills/gta-shorts/scripts/setup.py --non-interactive  # defaults only
```

## After onboarding

Never run onboarding again unless the user says "change my setup"
or "setup again". On later "hi" messages, greet + offer the next
batch, do not re-ask the questions.
