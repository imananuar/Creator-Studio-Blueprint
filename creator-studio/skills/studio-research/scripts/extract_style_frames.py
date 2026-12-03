#!/usr/bin/env python3
"""Download reference URL (if remote) and extract hook keyframes + 4x4 contact sheet for style analysis."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Local video path or YouTube/TikTok URL")
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args()

    out_dir = Path(args.out_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    video_path = Path(args.input)
    if args.input.startswith(("http://", "https://")):
        ytdlp = str(Path(".venv/bin/yt-dlp")) if Path(".venv/bin/yt-dlp").exists() else shutil.which("yt-dlp")
        if not ytdlp:
            raise RuntimeError("yt-dlp required to download reference URL")
        video_path = out_dir / "reference.mp4"
        subprocess.run(
            [ytdlp, "-f", "mp4[height<=720]/best[height<=720]/best", "-o", str(video_path), args.input],
            check=True,
        )

    probe = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(video_path)],
        text=True,
    )
    duration = max(float(json.loads(probe)["format"]["duration"]), 1.0)
    interval = max(duration / 16.0, 0.25)

    hook_frame = out_dir / "hook-0_5s.jpg"
    contact_sheet = out_dir / "contact-sheet-4x4.jpg"

    subprocess.run(
        ["ffmpeg", "-y", "-ss", "0.5", "-i", str(video_path), "-frames:v", "1", "-q:v", "3", str(hook_frame)],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(video_path),
            "-vf", f"fps=1/{interval:.3f},scale=360:-1,drawtext=text='%{{pts\\:hms}}':x=8:y=8:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6,tile=4x4",
            "-frames:v", "1", "-q:v", "3", str(contact_sheet),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    print(json.dumps({
        "video_path": str(video_path),
        "duration_sec": round(duration, 2),
        "hook_frame": str(hook_frame),
        "contact_sheet": str(contact_sheet),
    }, indent=2))


if __name__ == "__main__":
    main()
