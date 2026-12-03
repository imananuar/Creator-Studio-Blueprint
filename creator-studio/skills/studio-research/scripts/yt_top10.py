#!/usr/bin/env python3
"""Fetch Top 10 most-viewed YouTube videos for a niche query using yt-dlp (zero API key)."""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def find_ytdlp():
    venv_bin = Path(".venv/bin/yt-dlp")
    if venv_bin.exists():
        return str(venv_bin)
    return shutil.which("yt-dlp")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", required=True)
    parser.add_argument("--pool", type=int, default=25, help="Search pool size before sorting by views")
    parser.add_argument("--top", type=int, default=10)
    args = parser.parse_args()

    ytdlp = find_ytdlp()
    if not ytdlp:
        print(json.dumps({"error": "yt-dlp not installed. Run: .venv/bin/pip install yt-dlp"}))
        sys.exit(1)

    cmd = [ytdlp, "--dump-json", "--flat-playlist", f"ytsearch{args.pool}:{args.query}"]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    entries = []
    for line in proc.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            d = json.loads(line)
            entries.append({
                "title": d.get("title"),
                "url": d.get("url") or f"https://www.youtube.com/watch?v={d.get('id')}",
                "channel": d.get("channel") or d.get("uploader"),
                "view_count": d.get("view_count") or 0,
                "duration_sec": d.get("duration"),
            })
        except json.JSONDecodeError:
            continue

    entries.sort(key=lambda x: x["view_count"] or 0, reverse=True)
    print(json.dumps({"query": args.query, "top_videos": entries[: args.top]}, indent=2))


if __name__ == "__main__":
    main()
