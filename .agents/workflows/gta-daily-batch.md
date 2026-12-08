---
description: Make today's batch of 3-4 GTA 6 viral shorts for Instagram and Facebook
---

# /gta-daily-batch

Use the `gta-shorts` skill. Do not skip any step.

1. Find fresh high-view GTA 6 videos from the last 2-7 days.
2. Pick 3-4 strange/funny moments — animal first, then reaction, physics fail, NPC chaos.
3. Run `scripts/check_duplicate.py` for every title against `posted-log.md`. Drop any duplicate.
4. Cut each clip to under 20s, vertical 1080x1920. Validate with `scripts/validate_short.py`.
5. Make captions with `scripts/make_caption.py`. Every caption must end with the follow hook.
6. Write the cover frame, log the batch in `posted-log.md`, and report the 3-4 titles with their source URLs.

Post Instagram at 19:16 PKT, Facebook at 09:08 PKT. Do not post without the user's go-ahead if the account is not already set to auto-post.
