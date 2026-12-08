#!/usr/bin/env python3
"""Plan a full GTA Shorts batch in one go: duplicate check + captions.

Usage:
  python3 make_batch.py --log posted-log.md \
      --short "A bird carried a man away|Neonlane" \
      --short "Speed met the gator|Caminos GTA 6"
Each --short is "Title|Credit". Exits 1 if any title is a duplicate.
Prints the caption for every accepted short.
"""
import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def main():
    p = argparse.ArgumentParser(description="Plan a GTA Shorts batch")
    p.add_argument("--log", required=True, help="Path to posted-log.md")
    p.add_argument("--short", action="append", required=True,
                   help='"Title|Credit", repeatable, 3-4 recommended')
    args = p.parse_args()

    if len(args.short) > 4:
        print(f"Warning: {len(args.short)} shorts — daily batch is 3-4.")

    failed = False
    for item in args.short:
        if "|" not in item:
            print(f"SKIP (bad format, need Title|Credit): {item!r}")
            failed = True
            continue
        title, credit = (s.strip() for s in item.split("|", 1))
        dup = subprocess.run(
            [sys.executable, str(HERE / "check_duplicate.py"),
             "--log", args.log, "--title", title],
            capture_output=True, text=True)
        print(dup.stdout.strip())
        if dup.returncode != 0:
            failed = True
            continue
        cap = subprocess.run(
            [sys.executable, str(HERE / "make_caption.py"),
             "--title", title, "--credit", credit],
            capture_output=True, text=True, check=True)
        print(f"--- {title} ---")
        print(cap.stdout, end="")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
