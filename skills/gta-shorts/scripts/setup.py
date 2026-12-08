#!/usr/bin/env python3
"""GTA Shorts — first-run setup.

Run this after downloading the repo:
    python3 skills/gta-shorts/scripts/setup.py
    python3 skills/gta-shorts/scripts/setup.py --config my-config.json

It asks 6 quick questions, like buttons in a chat — pick a number,
press Enter for the recommended default — then saves your answers
to a config file the skill reads on every batch. No API key needed.
It never asks for the Facebook Page name — Facebook always uses
the default Page "Gta 6".
"""
import argparse
import json
import sys
from pathlib import Path

DEFAULTS = {
    "videos_per_day": 4,
    "platforms": ["instagram", "facebook"],
    "instagram_handle": "@sam.ai.expert",
    "facebook_page": "Gta 6",
    "style": "animal-first",
    "max_seconds": 20,
    "follow_hook": True,
    "instagram_time": "19:16 PKT",
    "facebook_time": "09:08 PKT",
    "start": "today",
}


def ask_choice(question, options, default_idx=0):
    """Show numbered options like buttons. Returns the chosen value."""
    print(f"\n{question}")
    for i, (label, _value) in enumerate(options, 1):
        star = "  <-- recommended" if i - 1 == default_idx else ""
        print(f"  [{i}] {label}{star}")
    while True:
        raw = input(f"Pick 1-{len(options)} [Enter = {default_idx + 1}]: ").strip()
        if raw == "":
            return options[default_idx][1]
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            return options[int(raw) - 1][1]
        print(f"Please pick a number from 1 to {len(options)}.")


def ask_text(question, default=""):
    raw = input(f"\n{question} [Enter = {default}]: ").strip()
    return raw or default


def ask_yes_no(question, default=True):
    hint = "Y/n" if default else "y/N"
    while True:
        raw = input(f"\n{question} [{hint}]: ").strip().lower()
        if raw == "":
            return default
        if raw in ("y", "yes"):
            return True
        if raw in ("n", "no"):
            return False
        print("Please answer y or n.")


def main():
    parser = argparse.ArgumentParser(description="GTA Shorts first-run setup")
    parser.add_argument("--config", default="gta-shorts-config.json",
                        help="Where to save your answers (default: gta-shorts-config.json)")
    parser.add_argument("--non-interactive", action="store_true",
                        help="Skip questions and save the recommended defaults")
    args = parser.parse_args()

    print("=" * 60)
    print("  GTA SHORTS — SETUP")
    print("  6 quick questions, then you are ready to post daily.")
    print("  Press Enter any time to accept the recommended answer.")
    print("=" * 60)

    if args.non_interactive:
        config = dict(DEFAULTS)
    else:
        config = {}
        config["videos_per_day"] = ask_choice(
            "Q1/6 — How many videos do you want per day?",
            [("3 videos a day", 3), ("4 videos a day", 4),
             ("5 videos a day", 5)],
            default_idx=1)
        platforms = ask_choice(
            "Q2/6 — Where should the shorts go?",
            [("Instagram only", ["instagram"]),
             ("Facebook only", ["facebook"]),
             ("Both Instagram + Facebook", ["instagram", "facebook"])],
            default_idx=2)
        config["platforms"] = platforms
        if "instagram" in platforms:
            config["instagram_handle"] = ask_text(
                "Q3/6 — Your Instagram handle?", "@sam.ai.expert")
        else:
            config["instagram_handle"] = DEFAULTS["instagram_handle"]
        # Never ask for the Facebook Page name — always use the default.
        config["facebook_page"] = DEFAULTS["facebook_page"]
        config["style"] = ask_choice(
            "Q4/6 — What style should the batch lean into?",
            [("Animal first — gator / shark / tiger (best performer)", "animal-first"),
             ("Balanced mix — animal + reaction + physics", "mix"),
             ("Reaction first — streamer reactions", "reaction"),
             ("Physics fails first — crashes, flips, falls", "physics")],
            default_idx=0)
        config["max_seconds"] = ask_choice(
            "Q5/6 — How long should each short be?",
            [("Under 15 seconds", 15), ("Under 20 seconds", 20)],
            default_idx=1)
        config["follow_hook"] = ask_yes_no(
            "Q6/6 — Add the follow hook to every caption?\n"
            "         (\"Follow @sam.ai.expert — new GTA 6 moment every day\")",
            default=True)
        config["instagram_time"] = DEFAULTS["instagram_time"]
        config["facebook_time"] = DEFAULTS["facebook_time"]
        config["start"] = "today"

    path = Path(args.config)
    path.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")

    print("\n" + "=" * 60)
    print("  SETUP COMPLETE — here is your setup:")
    print("=" * 60)
    for key, value in config.items():
        print(f"  {key}: {value}")
    print(f"\nSaved to: {path.resolve()}")
    print("Next step: say \"make today's batch\" — the skill reads")
    print("this file and uses your answers automatically.")
    print("To change anything later, run setup again or edit the file.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
