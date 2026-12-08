#!/usr/bin/env python3
"""No-repeat check for GTA Shorts against posted-log.md.

Usage:
  python3 check_duplicate.py --log posted-log.md \
      --title "A bird carried a man away" \
      --source "https://www.youtube.com/watch?v=XXXX"
Exit 0 = OK to use. Exit 1 = duplicate found.
"""
import argparse
import re
import sys


def normalise(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def main():
    p = argparse.ArgumentParser(description="Check a GTA Shorts title/source for repeats")
    p.add_argument("--log", required=True, help="Path to posted-log.md")
    p.add_argument("--title", required=True)
    p.add_argument("--source", default="")
    args = p.parse_args()

    try:
        log = open(args.log, encoding="utf-8").read()
    except FileNotFoundError:
        print(f"No log found at {args.log} — nothing to check against. OK to use.")
        return 0

    log_norm = normalise(log)
    title_norm = normalise(args.title)
    # Title match: first 4 words are enough to catch a reworded repeat.
    title_words = title_norm.split()
    if len(title_words) >= 4 and " ".join(title_words[:4]) in log_norm:
        print(f"DUPLICATE: title looks already posted: {args.title!r}")
        return 1
    if title_norm and title_norm in log_norm:
        print(f"DUPLICATE: title already in log: {args.title!r}")
        return 1
    if args.source:
        video_id = re.search(r"(?:v=|youtu\.be/)([A-Za-z0-9_-]{6,})", args.source)
        if video_id and video_id.group(1) in log:
            # Same source video is allowed only if the timestamp/moment is new;
            # warn so the human checks the timestamp, do not block outright.
            print(f"NOTE: source video already used before ({video_id.group(1)}). "
                  "Check the timestamp/moment is new before cutting.")
    print("OK: no duplicate found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
