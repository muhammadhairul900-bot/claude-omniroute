#!/usr/bin/env bash
# Reinstall the Claude skills listed in .claude/SKILLS_MANIFEST.md into ~/.claude/skills.
# Every source is pinned to a reviewed commit. This script only clones and copies files;
# it never runs code from the cloned repositories.
set -euo pipefail
DEST="${1:-$HOME/.claude/skills}"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$DEST"

fetch() { # owner/repo sha
  local dir="$WORK/${1//\//_}"
  git init -q "$dir"
  git -C "$dir" fetch -q --depth 1 "https://github.com/$1" "$2"
  git -C "$dir" checkout -q FETCH_HEAD
  echo "$dir"
}

M=$(fetch mattpocock/skills fe3b143d813e0d9f0b22531e4e4c5f239745d643)
for n in grill-me handoff teach to-questionnaire wait-what; do cp -r "$M/skills/productivity/$n" "$DEST/"; done
for n in grill-with-docs to-spec to-tickets; do cp -r "$M/skills/engineering/$n" "$DEST/"; done
cp -r "$M/skills/engineering/setup-matt-pocock-skills" "$DEST/"  # needed by to-spec / to-tickets

O=$(fetch obra/superpowers 22f0b463e7a5e579904dd6211a520321035526f7)
for n in brainstorming writing-plans executing-plans subagent-driven-development using-git-worktrees; do cp -r "$O/skills/$n" "$DEST/"; done

H=$(fetch blader/humanizer a32f24407364c74c812b43c15926d638bee1e072)
mkdir -p "$DEST/humanizer"; cp "$H/SKILL.md" "$H/LICENSE" "$DEST/humanizer/"

F=$(fetch daymade/claude-code-skills f3afb2bab7fa4c6ea7e6abe1ccd58a2c15d5c420)
cp -r "$F/fact-checker" "$DEST/"

P=$(fetch nidhinjs/prompt-master 49b3a72469b1e7287d66387004ccfcca90e5968a)
mkdir -p "$DEST/prompt-master"; cp -r "$P/SKILL.md" "$P/LICENSE" "$P/references" "$DEST/prompt-master/"

C=$(fetch charlie947/social-media-skills 10ca79c0ec0be0f7654d19cd4f0c86b6fa6ed23b)
cp -r "$C"/skills/* "$DEST/"

A=$(fetch anthropics/skills 6e83444ffacecd38b93d1be8381967de84a427f6)
for n in docx pdf pptx xlsx doc-coauthoring internal-comms brand-guidelines skill-creator; do cp -r "$A/skills/$n" "$DEST/"; done

echo "Installed $(ls "$DEST" | wc -l) entries in $DEST"
