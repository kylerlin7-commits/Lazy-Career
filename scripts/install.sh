#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGETS=()

if [ -d "$HOME/.gemini/config" ]; then
  TARGETS+=("$HOME/.gemini/config/skills")
fi
if [ -d "$HOME/.claude" ]; then
  TARGETS+=("$HOME/.claude/skills")
fi
if [ -d "$HOME/.agents" ]; then
  TARGETS+=("$HOME/.agents/skills")
fi

if [ ${#TARGETS[@]} -eq 0 ]; then
  TARGETS+=("$HOME/.agents/skills")
fi

for target in "${TARGETS[@]}"; do
  mkdir -p "$target"
  for skill_dir in "$REPO_DIR"/skills/*; do
    [ -d "$skill_dir" ] || continue
    skill_name="$(basename "$skill_dir")"
    rm -rf "$target/$skill_name"
    cp -R "$skill_dir" "$target/$skill_name"
    echo "Installed $skill_name -> $target/$skill_name"
  done
done

echo "Done! Installed Lazy-Career skills."
