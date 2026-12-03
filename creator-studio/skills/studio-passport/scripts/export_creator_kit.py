#!/usr/bin/env python3
"""Export a Self-Bootstrapping Creator Kit (.zip) bundling creator-studio plugin + ~/.creator-passport."""
import argparse
import datetime
import shutil
import tempfile
import zipfile
from pathlib import Path

BOOTSTRAP_SH = """#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=== Installing Creator Studio Plugin & Creator Passport ==="
mkdir -p "$HOME/.gemini/config/plugins"
rm -rf "$HOME/.gemini/config/plugins/creator-studio"
cp -R "$SCRIPT_DIR/creator-studio" "$HOME/.gemini/config/plugins/creator-studio"
echo "[OK] Installed plugin -> ~/.gemini/config/plugins/creator-studio"

mkdir -p "$HOME/.creator-passport"
cp -R "$SCRIPT_DIR/creator-passport/." "$HOME/.creator-passport/"
echo "[OK] Restored Creator Passport -> ~/.creator-passport"

echo "Done! Open Antigravity in any new channel folder and say: 'Initialize this channel project'."
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--passport", default="~/.creator-passport")
    parser.add_argument("--plugin", default="~/.gemini/config/plugins/creator-studio")
    parser.add_argument("--output", default=".")
    args = parser.parse_args()

    passport_dir = Path(args.passport).expanduser().resolve()
    plugin_dir = Path(args.plugin).expanduser().resolve()
    out_dir = Path(args.output).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    stamp = datetime.date.today().strftime("%Y%m%d")
    zip_path = out_dir / f"creator-kit-{stamp}.zip"

    with tempfile.TemporaryDirectory() as tmp:
        stage = Path(tmp) / "creator-kit"
        shutil.copytree(plugin_dir, stage / "creator-studio")
        shutil.copytree(passport_dir, stage / "creator-passport")
        boot = stage / "bootstrap.sh"
        boot.write_text(BOOTSTRAP_SH, encoding="utf-8")
        boot.chmod(0o755)

        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
            for item in sorted(stage.rglob("*")):
                zf.write(item, item.relative_to(stage))

    print(str(zip_path))


if __name__ == "__main__":
    main()
