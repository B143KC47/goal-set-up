#!/usr/bin/env bash
# Install /goal-set-up skill globally or into a target workspace.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_SRC="$SCRIPT_DIR/skills/goal-set-up"

usage() {
  cat <<'EOF'
Usage: ./install.sh [OPTIONS]

Options:
  --global             Install globally for Antigravity/Gemini CLI (~/.gemini/config/skills)
                       and Claude Code (~/.claude/skills) [default]
  --antigravity        Install only to ~/.gemini/config/skills/goal-set-up
  --claude             Install only to ~/.claude/skills/goal-set-up
  --codex              Install only to ~/.codex/skills/goal-set-up
  --workspace <DIR>    Install into a specific repo (<DIR>/.agents/skills/goal-set-up)
  --symlink            Symlink instead of copying files
  -h, --help           Show this help message
EOF
}

MODE="global"
WORKSPACE_DIR=""
USE_SYMLINK=0

while [ $# -gt 0 ]; do
  case "$1" in
    --global) MODE="global"; shift ;;
    --antigravity) MODE="antigravity"; shift ;;
    --claude) MODE="claude"; shift ;;
    --codex) MODE="codex"; shift ;;
    --workspace)
      MODE="workspace"
      WORKSPACE_DIR="${2:-}"
      [ -n "$WORKSPACE_DIR" ] || { echo "ERROR: --workspace requires a directory" >&2; exit 1; }
      shift 2
      ;;
    --symlink) USE_SYMLINK=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "ERROR: Unknown argument: $1" >&2; usage; exit 1 ;;
  esac
done

install_target() {
  local dest="$1"
  mkdir -p "$(dirname "$dest")"
  rm -rf "$dest"
  if [ "$USE_SYMLINK" -eq 1 ]; then
    ln -s "$SKILL_SRC" "$dest"
    echo "Linked: $dest -> $SKILL_SRC"
  else
    cp -R "$SKILL_SRC" "$dest"
    chmod +x "$dest/scripts/repo_probe.sh" "$dest/scripts/lint_goal.py"
    echo "Installed: $dest"
  fi
}

case "$MODE" in
  global)
    install_target "$HOME/.gemini/config/skills/goal-set-up"
    install_target "$HOME/.claude/skills/goal-set-up"
    ;;
  antigravity)
    install_target "$HOME/.gemini/config/skills/goal-set-up"
    ;;
  claude)
    install_target "$HOME/.claude/skills/goal-set-up"
    ;;
  codex)
    install_target "$HOME/.codex/skills/goal-set-up"
    ;;
  workspace)
    install_target "$WORKSPACE_DIR/.agents/skills/goal-set-up"
    ;;
esac

echo "Done! Invoke '/goal-set-up' inside any repository."
