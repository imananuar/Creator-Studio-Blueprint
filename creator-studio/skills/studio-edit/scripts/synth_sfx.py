#!/usr/bin/env python3
"""Procedural tactile SFX fallback generator (48 kHz WAV) via FFmpeg when local SFX assets are missing."""
import argparse
import subprocess
from pathlib import Path

RECIPES = {
    "whoosh": (
        "anoisesrc=color=pink:duration=0.35:sample_rate=48000,"
        "bandpass=f=750:width_type=h:width=900,"
        "afade=t=in:st=0:d=0.14,afade=t=out:st=0.14:d=0.21,volume=0.85"
    ),
    "paper_slide": (
        "anoisesrc=color=white:duration=0.28:sample_rate=48000,"
        "highpass=f=1800,lowpass=f=6800,"
        "afade=t=in:st=0:d=0.05,afade=t=out:st=0.08:d=0.20,volume=0.55"
    ),
    "pop": (
        "aevalsrc=sin(2*PI*(240+420*exp(-t*28))*t)*exp(-t*32):s=48000:d=0.14,"
        "lowpass=f=2400,volume=0.9"
    ),
    "click": (
        "anoisesrc=color=white:duration=0.045:sample_rate=48000,"
        "bandpass=f=3200:width_type=h:width=1600,"
        "afade=t=out:st=0.005:d=0.04,volume=0.95"
    ),
    "thump": (
        "aevalsrc=sin(2*PI*(55+95*exp(-t*22))*t)*exp(-t*12):s=48000:d=0.32,"
        "lowpass=f=260,volume=0.95"
    ),
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--kind", required=True, choices=sorted(RECIPES.keys()))
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "lavfi", "-i", RECIPES[args.kind],
            "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2",
            str(out),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    print(f"Synthesized {args.kind} SFX -> {out}")


if __name__ == "__main__":
    main()
