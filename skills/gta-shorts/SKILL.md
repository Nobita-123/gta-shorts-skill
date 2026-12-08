---
name: gta-shorts
description: The skill creates daily GTA 6 viral shorts for Instagram and Facebook. It finds fresh strange or funny moments from high-view GTA 6 videos, cuts under-20-second vertical clips, adds hook captions and source credit, checks for repeats, and posts 3-4 shorts a day to @sam.ai.expert. Use when the user says hi, hello, setup, get started, or mentions GTA 6, GTA shorts, viral clips, daily shorts, sam.ai.expert, Instagram reels, or making a short from a GTA 6 moment.
---

# GTA Shorts

Daily GTA 6 viral shorts. Proven in production: 48 shorts posted to @sam.ai.expert from 28 Nov to 7 Dec 2026, plus the same clips to Facebook Page "Gta 6".

## First run — say hi, then ask questions (read this first)

When the user says `hi`, `hello`, `hey`, `start`, or `setup` — or
this is their first message and there is no config file yet — do NOT
jump to making videos. Run onboarding first. Full script:
`references/onboarding.md`.

- Greet in one short line, then ask ONE question at a time.
- Present every question as options, like buttons — a numbered list,
  one option per line, recommended option marked. Never ask two
  questions in one message. Wait for the answer.
- The 6 questions, in order: (1) how many videos per day — 3 / 4 /
  5, (2) where to post — Instagram / Facebook / Both, (3) Instagram
  handle, (4) style — animal-first / mix / reaction / physics,
  (5) length — under 15s / under 20s, (6) follow hook — yes / no.
- Never ask for the Facebook Page name. Facebook always uses the
  default Page "Gta 6".
- Then show the summary, ask "Is this correct? 1. Yes, let's start /
  2. No, change something", and save the answers to
  `gta-shorts-config.json` (same keys as `config.example.json`).
- In a terminal, run the same flow with:
  `python3 scripts/setup.py`
- If a config already exists, do NOT re-run onboarding. Greet them,
  show a one-line summary, and ask: "Want to make today's batch,
  or change your setup?"
- On every later batch, read `gta-shorts-config.json` first and use
  its `videos_per_day`, `platforms`, `style`, `max_seconds`, and
  `follow_hook` instead of the defaults below. If no config exists,
  use the defaults: 4 videos/day, both platforms, animal-first,
  under 20s, follow hook on.

## The rules that never change

1. **3-4 new shorts per day, no repeats.** Check `posted-log.md` first. A moment, a source timestamp, or a title already used is out.
2. **Under 20 seconds, vertical.** 1080x1920, 25fps, h264 + AAC. 9-19s is the sweet spot.
3. **Strange or funny only.** Gator, shark, tiger, animal, physics fail, NPC chaos, streamer reaction. If the moment needs explaining, it is not viral enough.
4. **Hook in the first 4 seconds.** Burned-in text, 2 lines max, ALL CAPS. See `references/caption-templates.md`.
5. **Credit the source, always.** On-screen + caption file. Format: `Clip: <Creator> via <Channel>`. Never post without a source URL and timestamp.
6. **Follow hook in every caption** (since 6 Dec 2026):
   `Follow @sam.ai.expert — new GTA 6 moment every day 🎮`
7. **Posting time matters.** Instagram: 19:16 PKT (US morning). Facebook: 09:08 PKT, 5 videos/day, same clips as Instagram.

## Workflow

### 1. Find fresh sources
- Search YouTube for high-view GTA 6 videos from the last 2-7 days: "GTA 6 funny moments", "GTA 6 best clips", "GTA 6 WTF moments".
- Prefer chaptered compilation videos. Pick moments by chapter title, not by view count alone — view counts from yt-dlp have been unreliable.
- Record every candidate in `SOURCES.md` with URL + timestamps before cutting.

### 2. Pick 3-4 moments
- One animal moment first (gator/shark/tiger works best — the giant-gator reel drove 156 of the first 205 views).
- Mix reaction-style + physics-fail + animal. Do not pick 4 gator clips in one day.
- Verify the exact moment frame-by-frame: download the chapter range, watch every 2s. The tiger in the van, for example, does not appear until 7:05 even though the chapter starts at 6:14.
- Run the duplicate check before you cut:
  ```bash
  python3 scripts/check_duplicate.py --log posted-log.md --title "A bird carried a man away" --source "https://www.youtube.com/watch?v=..."
  ```

### 3. Cut the clip
- Cut with ffmpeg, lossless-first where possible. Keep the full moment, cut right after the payoff.
- 16:9 source: blurred-background fill, foreground 1080 wide, centred vertically. Hook text sits on the top blurred band.
- Validate the output:
  ```bash
  python3 scripts/validate_short.py gta6-short-49-example.mp4
  ```
  Must pass: duration <= 20s, 1080x1920, video + audio present.

### 4. Captions + cover
- Burned-in hook 0-4s, then one payoff line. See `references/caption-templates.md` for the exact style.
- Cover: jpg frame from the payoff second (tiger mauling, gator biting, dog with goggles). The cover must show the moment, not a title card.
- Caption file: use `scripts/make_caption.py` so the follow hook and hashtags are never forgotten:
  ```bash
  python3 scripts/make_caption.py --title "A bird carried a man away" --credit "Clip: Neonlane" --tags "gta6,gtavi,vicecity"
  ```

### 5. Log it, then post
- Append to `posted-log.md` with: number, title, source URL + timestamps, Instagram reel URL, file name, duration.
- Instagram (@sam.ai.expert): post in the evening batch, verify live, save the reel URL.
- Facebook (Page "Gta 6"): same clips, morning batch. Facebook needs an Allow tap on every publish card — there is no auto-approve.
- If a batch fails or a card times out, do not re-post the same clip twice. Log what went live and what is still held.

## What works (from real numbers)

- Week 1 (5 Dec 2026 check): last 7 days 820 views, 647 from non-followers (79%), 486 accounts reached. Discovery works, follows do not — that is why the follow hook was added.
- Best performers are all gator/shark reaction clips: giant gator 156-176 views, gator attack 176, gator snapped up a deer 133.
- Other clips stay at 3-11 views. When in doubt, pick the animal.
- Evening PKT posting beats morning PKT: morning lands overnight in the US.

Full detail: `references/workflow.md`, `references/viral-moments.md`, `examples/example-batch.md`.

## Do not do

- Do not reuse a moment, a source timestamp, or a title.
- Do not make a clip over 20s, or horizontal.
- Do not skip the source credit.
- Do not post a clip you have not watched frame-by-frame.
- Do not put a video file in this repo — the repo is the skill, the workflow, and the scripts. Videos stay in the user's work folder.
