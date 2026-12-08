# GTA Shorts Skill — Agent Rules

This repo is one Agent Skill: `skills/gta-shorts/`.

- Read `skills/gta-shorts/SKILL.md` first. It is the authority on the workflow.
- 3-4 new shorts/day, under 20s, vertical 1080x1920, no repeats, ever.
- Credit the source on-screen + in the caption.
- Every caption ends with: `Follow @sam.ai.expert — new GTA 6 moment every day 🎮`
- Scripts are Python stdlib only. No API key, no cloud, no network needed to run them.
- Test a script change with `python3 -m pytest tests/ -q` before committing.
- Never commit a video file (*.mp4 / *.mov). The repo is the skill, not the footage.
