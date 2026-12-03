#!/usr/bin/env python3
"""Crawl, restore, and inventory a Creator Passport or exported Creator Kit."""
import argparse
import json
import os
import shutil
import zipfile
from pathlib import Path


ASSET_EXTS = {".png", ".svg", ".webp", ".jpg", ".jpeg", ".gif", ".mov", ".mp4", ".wav", ".mp3", ".m4a", ".glb", ".blend"}


def list_assets(folder: Path):
    if not folder.exists():
        return []
    return sorted(
        p.name for p in folder.iterdir()
        if p.is_file() and not p.name.startswith(".") and p.suffix.lower() in ASSET_EXTS
    )


def crawl_and_update(passport_dir: Path):
    manifest_path = passport_dir / "passport-manifest.json"
    manifest = {}
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    inv = {
        "miniatures": list_assets(passport_dir / "personal-assets" / "miniatures"),
        "icons": list_assets(passport_dir / "personal-assets" / "icons"),
        "cutouts": list_assets(passport_dir / "personal-assets" / "cutouts"),
        "signature_sfx": list_assets(passport_dir / "personal-assets" / "signature-sfx"),
    }
    recipes = sorted(
        p.name for p in (passport_dir / "motion-recipes").iterdir()
        if p.is_dir() and not p.name.startswith(".")
    ) if (passport_dir / "motion-recipes").exists() else []
    style_cards = sorted(
        p.name for p in (passport_dir / "style-cards").glob("*.md")
    ) if (passport_dir / "style-cards").exists() else []

    manifest["personal_assets_inventory"] = inv
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    return {
        "passport_dir": str(passport_dir),
        "taste_profile_exists": (passport_dir / "taste-profile.md").exists(),
        "defaults": manifest.get("defaults", {}),
        "inventory": inv,
        "motion_recipes": recipes,
        "style_cards": style_cards,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", help="Attached creator-kit.zip or passport directory")
    parser.add_argument("--target", default=os.path.expanduser("~/.creator-passport"))
    parser.add_argument("--inspect-only", action="store_true")
    args = parser.parse_args()

    target = Path(args.target).expanduser().resolve()

    if args.source and not args.inspect_only:
        src = Path(args.source).expanduser().resolve()
        tmp_extract = None
        if src.is_file() and zipfile.is_zipfile(src):
            tmp_extract = Path("/tmp/creator_kit_import")
            if tmp_extract.exists():
                shutil.rmtree(tmp_extract)
            with zipfile.ZipFile(src, "r") as zf:
                zf.extractall(tmp_extract)
            candidate = tmp_extract / "creator-passport"
            if not candidate.exists():
                subs = [d for d in tmp_extract.iterdir() if d.is_dir()]
                if len(subs) == 1 and (subs[0] / "creator-passport").exists():
                    candidate = subs[0] / "creator-passport"
                else:
                    candidate = tmp_extract
            src_passport = candidate
            plugin_candidate = src_passport.parent / "creator-studio"
            plugin_dest = Path.home() / ".gemini" / "config" / "plugins" / "creator-studio"
            if plugin_candidate.exists() and not plugin_dest.exists():
                plugin_dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copytree(plugin_candidate, plugin_dest)
        else:
            src_passport = src / "creator-passport" if (src / "creator-passport").exists() else src

        target.mkdir(parents=True, exist_ok=True)
        shutil.copytree(src_passport, target, dirs_exist_ok=True)

    if not target.exists():
        print(json.dumps({"installed": False, "passport_dir": str(target)}, indent=2))
        return

    summary = crawl_and_update(target)
    summary["installed"] = True
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
