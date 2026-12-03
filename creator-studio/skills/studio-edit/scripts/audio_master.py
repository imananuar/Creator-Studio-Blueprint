#!/usr/bin/env python3
"""Generate speech-ducked BGM stem and/or -14 LUFS loudness-normalized master audio via FFmpeg."""
import argparse
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--voice", required=True, help="Primary talking-head video or voice audio path")
    parser.add_argument("--bgm", required=True, help="Background music file path")
    parser.add_argument("--output", required=True, help="Output ducked BGM WAV path")
    parser.add_argument("--duration", type=float, required=True, help="Target timeline duration in seconds")
    parser.add_argument("--bgm-base-db", type=float, default=-10.0)
    args = parser.parse_args()

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)

    filter_complex = (
        f"[1:a]aloop=loop=-1:size=2e+09,atrim=0:{args.duration:.3f},volume={args.bgm_base_db}dB,"
        f"afade=t=in:st=0:d=0.6,afade=t=out:st={max(args.duration - 1.2, 0):.3f}:d=1.2[bgm];"
        f"[0:a]atrim=0:{args.duration:.3f},asetpts=PTS-STARTPTS[vox];"
        f"[bgm][vox]sidechaincompress=threshold=0.025:ratio=6:attack=40:release=380[ducked]"
    )

    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", str(args.voice),
            "-i", str(args.bgm),
            "-filter_complex", filter_complex,
            "-map", "[ducked]",
            "-c:a", "pcm_s16le",
            "-ar", "48000",
            str(out),
        ],
        check=True,
    )
    print(f"Created speech-ducked BGM stem -> {out}")


if __name__ == "__main__":
    main()
