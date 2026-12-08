"""Tests for the gta-shorts scripts. Run: python3 -m pytest tests/ -q"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "skills" / "gta-shorts" / "scripts"


def run(script, *args):
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script), *args],
        capture_output=True, text=True)


def test_make_caption_has_follow_hook():
    r = run("make_caption.py", "--title", "A bird carried a man away.",
            "--credit", "Neonlane")
    assert r.returncode == 0
    assert "Follow @sam.ai.expert" in r.stdout
    assert "#gta6" in r.stdout


def test_check_duplicate_flags_known_title(tmp_path):
    log = tmp_path / "posted-log.md"
    log.write_text("45. **A bird carried a man away** — Neonlane\n", encoding="utf-8")
    r = run("check_duplicate.py", "--log", str(log),
            "--title", "A bird carried a man away")
    assert r.returncode == 1


def test_check_duplicate_accepts_new_title(tmp_path):
    log = tmp_path / "posted-log.md"
    log.write_text("45. **A bird carried a man away** — Neonlane\n", encoding="utf-8")
    r = run("check_duplicate.py", "--log", str(log),
            "--title", "A shark stole his jet ski at sunset")
    assert r.returncode == 0


def test_setup_non_interactive(tmp_path):
    import json
    out = tmp_path / "config.json"
    r = subprocess.run(
        [sys.executable, str(SCRIPTS / "setup.py"),
         "--non-interactive", "--config", str(out)],
        capture_output=True, text=True)
    assert r.returncode == 0
    config = json.loads(out.read_text(encoding="utf-8"))
    assert config["videos_per_day"] == 4
    assert config["platforms"] == ["instagram", "facebook"]
    assert config["follow_hook"] is True


def test_skill_frontmatter():
    skill = ROOT / "skills" / "gta-shorts" / "SKILL.md"
    text = skill.read_text(encoding="utf-8")
    assert text.startswith("---\nname: gta-shorts\n")
    assert "description:" in text.split("---")[1]
    assert len(text.split("---")[1].split("description:")[1].strip()) < 1024
