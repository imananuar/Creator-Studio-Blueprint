#!/usr/bin/env python3
"""Index local BGM and SFX folders by duration, sample rate, and folder mood tags."""
import argparse
import json
import subprocess
from pathlib import Path

AUDIO_EXTS = {".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg"}


def probe_audio(path: Path):
    try:
        out = subprocess.check_output(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration:stream=sample_rate,channels",
                "-of", "json", str(path)
            ],
            text=True,
            timeout=10,
        )
        data = json.loads(out)
        dur = float(data.get("format", {}).get("duration", 0.0))
        streams = data.get("streams", [{}])
        sr = int(streams[0].get("sample_rate", 48000)) if streams else 48000
        return round(dur, 3), sr
    except Exception:
        return 0.0, 48000


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dirs", nargs="+", required=True, help="Audio folders to index")
    parser.add_argument("--output", default="brand-kit/audio-index.json")
    args = parser.parse_args()

    items = []
    for raw_dir in args.dirs:
        root = Path(raw_dir).expanduser().resolve()
        if not root.exists():
            continue
        for f in sorted(root.rglob("*")):
            if f.is_file() and f.suffix.lower() in AUDIO_EXTS and not f.name.startswith("."):
                dur, sr = probe_audio(f)
                rel_parts = [p.lower() for p in f.relative_to(root).parts[:-1]]
                kind = "sfx" if (dur > 0 and dur <= 8.0) or "sfx" in rel_parts else "bgm"
                items.append({
                    "name": f.name,
                    "path": str(f),
                    "kind": kind,
                    "duration_sec": dur,
                    "sample_rate": sr,
                    "tags": rel_parts or [root.name.lower()],
                })

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps({"count": len(items), "items": items}, indent=2) + "\n", encoding="utf-8")
    print(f"Indexed {len(items)} audio files -> {out_path}")


if __name__ == "__main__":
    main()
