# GTA Shorts — Full Daily Workflow

## Accounts

- Instagram: @sam.ai.expert
  - Profile pic: original GTA VI logo
  - Bio: "🎮 GTA 6 viral moments daily | Funniest & strangest clips from Vice City | New short every day"
  - Post time: 19:16 PKT daily (US morning)
- Facebook: Page "Gta 6" (gta6clipin)
  - Post time: 09:08 PKT daily, 5 videos/day, same clips as Instagram
  - Every Facebook publish needs an Allow tap on the card. No auto-approve exists.

## Step 1 — Research (15 min)

Search YouTube for GTA 6 videos uploaded in the last 2-7 days:
- "GTA 6 funny moments"
- "GTA 6 best clips"
- "GTA 6 WTF moments"
- "GTA 6 funny fails"

Prefer chaptered compilations. Open the description, list chapters. Do not trust yt-dlp view counts — they have returned implausibly low numbers (1 view for a 2-day-old video).

Record candidates in SOURCES.md: channel, title, URL, chapter, timestamps.

## Step 2 — Pick 3-4 moments

Mix, in order of priority:
1. Animal (gator / shark / tiger / bird / whale) — best performer by far.
2. Streamer reaction (Speed, Kai Cenat, Jynxzi, IShowSpeed).
3. Physics fail (car flip, plane crash, parachute fail, truck flip).
4. NPC chaos (granny scooter, tiger in van, tased three times).

Rules:
- One moment = one payoff. If you need 2 sentences to explain it, skip it.
- Verify frame-by-frame: download the chapter range, watch every 2s. Title cards and setups do not count — the animal must actually appear in your cut.
- No repeats: check posted-log.md for title, source URL, and timestamp overlap.

Real example — Short 02, Tiger in the van:
Chapter starts 6:14, tiger appears 7:05. The correct cut is 7:02-7:20, not 6:14-6:32. The first download (6:14-6:39) had no tiger at all.

## Step 3 — Cut

- ffmpeg. Cut the exact moment, end right after the payoff.
- Output: 1080x1920, 25fps, h264 + AAC, <=20s.
- 16:9 source: blurred-background fill, foreground 1080 wide, centred vertically. Hook text on the top blurred band.
- File name: `gta6-short-NN-<slug>.mp4`, e.g. `gta6-short-45-bird-carries-man.mp4`
- Run `python3 scripts/validate_short.py <file>` — must pass duration, size, audio.

## Step 4 — Hook, cover, caption

Hook (burned-in, 0-4s, ALL CAPS, 2 lines max):
- "A DOG ON A JET SKI / JUST SAVED HIM"
- "HE OPENED THE VAN... / A TIGER JUMPED OUT"
- "MOM GOT BIT BY / AN ALLIGATOR"

Payoff line after the hook (1 short line):
- "Goggles. Life vest. Hero."
- "Worst delivery ever."
- "Only in GTA 6."

Cover: jpg from the payoff second. Must show the moment, not a title card.

Caption file (`gta6-short-NN-caption.txt`): use `scripts/make_caption.py`. Format:
```
<Hook line as a sentence>

Follow @sam.ai.expert — new GTA 6 moment every day 🎮

Credit: <Creator> via <Channel>
#gta6 #gtavi #vicecity #gta6clips
```

## Step 5 — Log and post

Append to posted-log.md:
```
NN. **<Title>** — <Channel> "<Video title>" <timestamps>
   - Source: <URL>
   - Instagram: <reel URL>
   - File: gta6-short-NN-<slug>.mp4 (<duration>s)
```

Post Instagram in the evening batch, verify each reel is live, save the URL. Post Facebook in the morning batch, tap Allow on each card.

If a card times out untapped, do NOT re-post the same clip blindly. Log what went live, keep the rest held for the next slot.

## Step 6 — Weekly check

Every 7 days, check Instagram Insights for the last 7 days:
- Views, views from non-followers, accounts reached, profile visits, follows.
- Week 1 (5 Dec 2026): 820 views, 647 non-follower (79%), 486 reached, 16 profile visits, 3 interactions, followers still 20.
- Lesson: discovery works, conversion does not. That is why the follow hook is mandatory.
- Double down on what worked (gator/shark), drop what stayed at 3-11 views.
