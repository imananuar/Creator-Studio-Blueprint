#!/usr/bin/env python3
"""Diff Neon's pre-human Editroom project JSON against the user's manually tweaked Editroom project JSON."""
import argparse
import json
from pathlib import Path


def collect_clips(proj: dict):
    clips = {}
    for track in proj.get("tracks", []):
        tname = track.get("name") or track.get("id") or "unknown"
        for c in track.get("clips", []):
            cid = c.get("id") or f"{tname}:{c.get('name')}:{c.get('start')}"
            clips[cid] = {**c, "_track": tname}
    if not clips and "clips" in proj and isinstance(proj["clips"], list):
        for c in proj["clips"]:
            cid = c.get("id") or f"{c.get('track')}:{c.get('start')}"
            clips[cid] = c
    return clips


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--before", required=True)
    parser.add_argument("--after", required=True)
    args = parser.parse_args()

    before = json.loads(Path(args.before).read_text(encoding="utf-8"))
    after = json.loads(Path(args.after).read_text(encoding="utf-8"))

    deltas = {
        "captions_changed": {},
        "deleted_clips": [],
        "added_clips": [],
        "audio_gain_deltas": [],
        "transform_deltas": [],
        "trim_deltas": [],
    }

    b_cap = before.get("captions", {})
    a_cap = after.get("captions", {})
    if isinstance(b_cap, dict) and isinstance(a_cap, dict):
        for k in ("size", "position", "highlight", "hidden"):
            if b_cap.get(k) != a_cap.get(k):
                deltas["captions_changed"][k] = {"before": b_cap.get(k), "after": a_cap.get(k)}

    b_clips = collect_clips(before)
    a_clips = collect_clips(after)

    for cid, bc in b_clips.items():
        if cid not in a_clips:
            deltas["deleted_clips"].append({
                "id": cid,
                "track": bc.get("_track") or bc.get("track"),
                "name": bc.get("name"),
                "start": bc.get("start"),
            })
            continue
        ac = a_clips[cid]
        if bc.get("gain_db") != ac.get("gain_db"):
            deltas["audio_gain_deltas"].append({
                "id": cid,
                "track": ac.get("_track") or ac.get("track"),
                "name": ac.get("name"),
                "before_db": bc.get("gain_db"),
                "after_db": ac.get("gain_db"),
            })
        for tk in ("x", "y", "scale"):
            if bc.get(tk) != ac.get(tk):
                deltas["transform_deltas"].append({
                    "id": cid,
                    "name": ac.get("name"),
                    "param": tk,
                    "before": bc.get(tk),
                    "after": ac.get(tk),
                })
        if bc.get("duration") != ac.get("duration") or bc.get("start") != ac.get("start"):
            deltas["trim_deltas"].append({
                "id": cid,
                "track": ac.get("_track") or ac.get("track"),
                "name": ac.get("name"),
                "before_start": bc.get("start"),
                "after_start": ac.get("start"),
                "before_dur": bc.get("duration"),
                "after_dur": ac.get("duration"),
            })

    for cid, ac in a_clips.items():
        if cid not in b_clips:
            deltas["added_clips"].append({
                "id": cid,
                "track": ac.get("_track") or ac.get("track"),
                "name": ac.get("name"),
                "start": ac.get("start"),
            })

    print(json.dumps(deltas, indent=2))


if __name__ == "__main__":
    main()
