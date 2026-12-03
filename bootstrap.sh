#!/usr/bin/env bash
# Creator Studio installer for macOS.
# - Links ./creator-studio into ~/.gemini/config/plugins/creator-studio (symlink, so git tracks edits)
# - Seeds ~/.creator-passport from ./creator-passport-template ONLY if it doesn't exist yet
# Usage: ./bootstrap.sh [--copy]   (--copy installs a plain copy instead of a symlink)
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_SRC="$REPO_DIR/creator-studio"
PLUGIN_DEST="$HOME/.gemini/config/plugins/creator-studio"
PASSPORT_SRC="$REPO_DIR/creator-passport-template"
PASSPORT_DEST="$HOME/.creator-passport"
MODE="symlink"
[[ "${1:-}" == "--copy" ]] && MODE="copy"

echo "=== Creator Studio bootstrap ($MODE) ==="
mkdir -p "$(dirname "$PLUGIN_DEST")"

if [[ -L "$PLUGIN_DEST" ]]; then
  rm "$PLUGIN_DEST"
elif [[ -e "$PLUGIN_DEST" ]]; then
  # Keep backups OUTSIDE plugins/ so Antigravity doesn't load a duplicate "creator-studio" plugin
  BACKUP="$HOME/.gemini/config/creator-studio.backup-$(date +%Y%m%d%H%M%S)"
  mv "$PLUGIN_DEST" "$BACKUP"
  echo "[INFO] Existing plugin moved to $BACKUP"
fi

if [[ "$MODE" == "symlink" ]]; then
  ln -s "$PLUGIN_SRC" "$PLUGIN_DEST"
  echo "[OK] Linked $PLUGIN_DEST -> $PLUGIN_SRC"
else
  cp -R "$PLUGIN_SRC" "$PLUGIN_DEST"
  echo "[OK] Copied plugin to $PLUGIN_DEST"
fi

if [[ -e "$PASSPORT_DEST" ]]; then
  echo "[SKIP] $PASSPORT_DEST already exists (your personal Passport is never overwritten)"
else
  cp -R "$PASSPORT_SRC" "$PASSPORT_DEST"
  echo "[OK] Seeded $PASSPORT_DEST from template"
fi

[[ -d /Applications/Editroom.app ]] || echo "[WARN] /Applications/Editroom.app not found (needed by studio-edit)"
echo "Done. Open a channel folder in Antigravity and say: 'Initialize this channel'."
