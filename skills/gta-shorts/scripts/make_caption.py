#!/usr/bin/env python3
"""Make a GTA Shorts caption file. Never forgets the follow hook.

Usage:
  python3 make_caption.py --title "A bird carried a man away" \
      --credit "Clip: Neonlane" --tags "gta6,gtavi,vicecity"
  python3 make_caption.py --title "A bird carried a man away" \
      --credit "Clip: Neonlane" --out gta6-short-45-caption.txt
"""
import argparse

FOLLOW_HOOK = "Follow @sam.ai.expert — new GTA 6 moment every day 🎮"
DEFAULT_TAGS = ["gta6", "gtavi", "vicecity", "gta6clips"]


def build_caption(title: str, credit: str, tags) -> str:
    tag_line = " ".join(f"#{t.lstrip('#')}" for t in tags)
    lines = [title.strip(), "", FOLLOW_HOOK, ""]
    if credit:
        lines.append(f"Credit: {credit.strip()}")
    lines.append(tag_line)
    return "\n".join(lines) + "\n"


def main():
    p = argparse.ArgumentParser(description="Make a GTA Shorts caption")
    p.add_argument("--title", required=True, help="Hook as a sentence, e.g. 'A bird carried a man away.'")
    p.add_argument("--credit", default="", help="e.g. 'Neonlane via YouTube'")
    p.add_argument("--tags", default=",".join(DEFAULT_TAGS), help="Comma-separated, without #")
    p.add_argument("--out", default="", help="Output file. Prints to stdout if omitted.")
    args = p.parse_args()
    tags = [t.strip() for t in args.tags.split(",") if t.strip()]
    caption = build_caption(args.title, args.credit, tags)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(caption)
        print(f"Wrote {args.out}")
    else:
        print(caption, end="")


if __name__ == "__main__":
    main()
