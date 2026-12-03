#!/usr/bin/env python3
"""Transcribe talking-head video/audio into a millisecond-accurate word-level timeline.json using faster-whisper."""
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Input video or audio file")
    parser.add_argument("--output", default="timeline.json", help="Output JSON path")
    parser.add_argument("--model", default="medium", help="Whisper model size (small, medium, large-v3-turbo)")
    parser.add_argument("--language", default=None, help="ISO language code, e.g. ms or en")
    args = parser.parse_args()

    from faster_whisper import WhisperModel

    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments_gen, info = model.transcribe(
        args.input,
        language=args.language,
        word_timestamps=True,
        vad_filter=True,
    )

    segments = []
    all_words = []
    for seg in segments_gen:
        seg_words = []
        for w in seg.words or []:
            word_obj = {
                "word": w.word.strip(),
                "start_sec": round(w.start, 3),
                "end_sec": round(w.end, 3),
                "start_ms": int(round(w.start * 1000)),
                "end_ms": int(round(w.end * 1000)),
                "probability": round(float(w.probability), 3),
            }
            seg_words.append(word_obj)
            all_words.append(word_obj)
        segments.append({
            "id": seg.id,
            "start_sec": round(seg.start, 3),
            "end_sec": round(seg.end, 3),
            "text": seg.text.strip(),
            "words": seg_words,
        })

    payload = {
        "source": str(Path(args.input).resolve()),
        "language": info.language,
        "duration_sec": round(float(info.duration), 3),
        "segment_count": len(segments),
        "word_count": len(all_words),
        "segments": segments,
        "words": all_words,
    }

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(all_words)} word timestamps ({payload['duration_sec']}s) -> {out_path}")


if __name__ == "__main__":
    main()
