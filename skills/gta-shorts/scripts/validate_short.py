#!/usr/bin/env python3
"""Validate a GTA Short: <=20s, 1080x1920, video + audio present.

Usage:
  python3 validate_short.py gta6-short-45-bird-carries-man.mp4
Needs ffprobe on PATH. Exit 0 = pass, 1 = fail.
"""
import json
import subprocess
import sys


def probe(path: str):
    cmd = ["ffprobe", "-v", "quiet", "-print_format", "json",
           "-show_streams", "-show_format", path]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 validate_short.py <file.mp4>")
        return 2
    path = sys.argv[1]
    try:
        data = probe(path)
    except FileNotFoundError:
        print("FAIL: ffprobe not found on PATH")
        return 1
    except subprocess.CalledProcessError as e:
        print(f"FAIL: ffprobe could not read {path}: {e.stderr.strip()}")
        return 1

    streams = data.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    duration = float(data.get("format", {}).get("duration", 0) or 0)

    errors = []
    if duration <= 0:
        errors.append("could not read duration")
    elif duration > 20:
        errors.append(f"duration {duration:.1f}s is over 20s")
    if not video:
        errors.append("no video stream")
    else:
        w, h = video.get("width"), video.get("height")
        if (w, h) != (1080, 1920):
            errors.append(f"size is {w}x{h}, expected 1080x1920")
    if not audio:
        errors.append("no audio stream")

    if errors:
        print(f"FAIL {path} ({duration:.1f}s): " + "; ".join(errors))
        return 1
    print(f"PASS {path} ({duration:.1f}s, 1080x1920, video + audio)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
