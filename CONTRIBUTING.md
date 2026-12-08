# Contributing to GTA Shorts Skill

Thanks for helping make this skill better.

## What to contribute

- New viral-moment patterns (with real numbers, not guesses)
- Better hooks and caption templates
- Script fixes and tests
- Translations of the onboarding questions

## Rules

1. Keep the skill professional: short, clear, no slang.
2. Never commit a video file (`*.mp4`, `*.mov`) or a real `posted-log.md` with reel URLs.
3. Every script change needs a test in `tests/`.
4. Run the checks before you open a PR:
   ```bash
   python3 skills/gta-shorts/scripts/setup.py --non-interactive --config /tmp/test-config.json
   python3 skills/gta-shorts/scripts/make_caption.py --title "Test title." --credit "Test"
   python3 skills/gta-shorts/scripts/validate_short.py <a-real-short.mp4>
   ```

## Style

- `SKILL.md` stays under 500 lines. Long detail goes in `references/`.
- Scripts are Python stdlib only — no new dependencies.
- Onboarding questions stay at 6. If you add one, remove one.
