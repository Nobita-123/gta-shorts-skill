#!/usr/bin/env bash
# Install the gta-shorts skill for Claude, Muse, or Antigravity.
# Usage: ./install.sh --target claude|muse|antigravity|antigravity-global|all
set -e
SRC="$(cd "$(dirname "$0")/skills/gta-shorts" && pwd)"
TARGET="${2:-all}"

install_to() {
  local dest="$1"
  mkdir -p "$(dirname "$dest")"
  rm -rf "$dest"
  cp -r "$SRC" "$dest"
  echo "Installed gta-shorts -> $dest"
}

case "$TARGET" in
  claude) install_to "$HOME/.claude/skills/gta-shorts" ;;
  muse) install_to "$HOME/workspace/custom-skills/gta-shorts" ;;
  antigravity) install_to ".agents/skills/gta-shorts" ;;
  antigravity-global) install_to "$HOME/.gemini/config/skills/gta-shorts" ;;
  all)
    install_to "$HOME/.claude/skills/gta-shorts"
    install_to "$HOME/workspace/custom-skills/gta-shorts"
    install_to ".agents/skills/gta-shorts"
    install_to "$HOME/.gemini/config/skills/gta-shorts"
    ;;
  *) echo "Usage: $0 --target claude|muse|antigravity|antigravity-global|all"; exit 1 ;;
esac
echo ""
echo "Done. Now let's set you up — 6 quick questions:"
echo ""
if [ -t 0 ]; then
  read -r -p "Run setup now? [Y/n] " answer
  case "$answer" in
    [nN]*) echo "OK — run it later with: python3 skills/gta-shorts/scripts/setup.py" ;;
    *) python3 "$(dirname "$0")/skills/gta-shorts/scripts/setup.py" ;;
  esac
else
  echo "Run setup with: python3 skills/gta-shorts/scripts/setup.py"
  echo "Or just start a new agent session and say: hi"
fi
