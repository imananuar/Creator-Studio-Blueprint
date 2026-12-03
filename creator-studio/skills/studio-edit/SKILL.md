---
name: studio-edit
description: >-
  Cut raw A-roll via millisecond transcripts, master -14 LUFS audio with BGM
  sidechain ducking and tactile SFX, and assemble modular multi-track Editroom
  timelines (V1-V4, A1-A3) for 9:16 and 16:9 deliverables (Gemini Neon
  specialist skill).
---

# Studio Edit: Precision Cutting, Audio Mastering & Editroom Assembly (Neon)

Assemble an editable, frame-accurate multi-track project in **Editroom** plus exported `.mp4` masters from `<episode>/production-spec.json`, `shot-list.md`, `timeline.json`, and `~/.creator-passport/taste-profile.md`.

## 1. Editroom Pre-Flight & Recovery Guard
1. Ensure `/Applications/Editroom.app` is running (`pgrep -x Editroom` or `open -a Editroom`).
2. Read the schema files in `~/.gemini/antigravity/mcp/editroom/` before calling any `editroom` MCP tool via `call_mcp_tool`.
3. Call `editroom:get_project` first:
   - If an unrelated previous/recovered project is open with clips on the timeline, save/close cleanly or move stale recovery state aside and start/open the episode's dedicated `.room` project inside `episodes/<slug>/deliverables/<id>/<episode_id>.room` via `save_project` so you never clobber another video.

## 2. Frame-Accurate Timing & Track Architecture
For each deliverable in `production-spec.json` (`shorts-9x16` -> `1080x1920 @ 60fps`; `youtube-16x9` -> `1920x1080 @ 60fps`):

1. **Configure Sequence:** Call `editroom:set_sequence` (`width`, `height`, `fps: 60`, `hdr: false`).
2. **Import Media:** Call `editroom:import_media` with absolute paths to `raw/`, `assets/motion-<id>/`, and selected audio files, then call `editroom:list_media` and probe exact source durations via `ffprobe` before placing anything.
3. **Whole-Frame Alignment Rule (Prevents Overlap/Gap Errors):**
   - Snap every `start`, `source_start`, and `duration` value to exact frame boundaries: `snap(t) = round(t * fps) / fps`.
   - Never exceed `source_duration - source_start`.
4. **Multi-Track Layout (`V1–V4` & `A1–A3`):**
   - **`V1` (Primary Talking-Head A-Roll + Linked `A1` Voice):** Cut dead air, stumbles, and >`180ms` pauses using `timeline.json` word timestamps. Keep raw video playback native (never split talking-head video into image sequences or lip-sync will drift). Use subtle punch-in reframing (`set_transform` with `scale: 1.08`–`1.15`) on emphasis beats.
   - **`V2` (Fullscreen B-Roll & Opus Motion Scenes):** Place `fullscreen_broll` clips on `V2` starting on the exact spoken keyword timestamp so `V2` covers `V1` cleanly while keeping `A1` speech intact underneath.
   - **`V3` (Transparent Opus Alpha Overlays, Cutouts & Personal Miniatures):** Place `.mov` ProRes 4444 `alpha_overlay` clips and stickers on `V3`. Remember Editroom `set_transform` coordinates are **fractions of frame size, not pixels** (`x: 0, y: 0` = centre; `x: -0.25` = centre of left half; `y: 0.22` = chest level). Never cover the speaker's face.
   - **Captions (`set_captions`):** Call `editroom:set_captions` with `highlight: true`, `position: 0.72` (for `9:16` safe zone above TikTok/Reels UI; `0.86` for `16:9`), `size: 68`, and pass `edit: [...]` corrections cross-checked against `script.md` / `brief.md` brand keywords so product names and Bahasa Malaysia / English terms are 100% accurately spelled.
   - **`A2` (Ducked BGM):** Pre-render a speech-ducked BGM stem with [audio_master.py](./scripts/audio_master.py) (`--voice <voice_ref> --bgm <bgm_file> --output assets/audio/bgm-ducked.wav`) so BGM automatically dips to `-16 dB` during speech and rises to `-9 dB` in pauses, OR set clip-level gains via `editroom:set_audio` (`gain_db`, `fade_in`, `fade_out`).
   - **`A3` (Tactile Keyword-Synced SFX — Shotcraft Sound Design):**
     - Prefer short, physical textures over muddy booming "impact" SFX:
       - Card fly-in / camera push -> `short soft whoosh` (`whoosh`)
       - Paper collage / Vox chart slide -> `dry paper slide` / `single page turn` (`paper_slide`)
       - Counter tick / spec toggle -> `mechanical switch click` (`click`)
       - Miniature or badge entrance -> `subtle pop` (`pop`)
       - Chapter break -> `tight low thump` (`thump`)
     - Match from `brand-kit/audio-index.json` or `~/.creator-passport/personal-assets/signature-sfx/` first. If a needed tactile SFX is missing locally, synthesize a clean 48 kHz fallback via [synth_sfx.py](./scripts/synth_sfx.py) `--kind <whoosh|pop|click|thump|paper_slide> --output assets/audio/sfx-<kind>.wav` (or use an installed `vibe-motion` sound skill) and place at `gain_db: -10` to `-14` snapped to the exact visual entrance frame.

## 3. Snapshot, Export & Self-Verification
1. Save the project (`editroom:save_project`).
2. **Save Learning Baseline Snapshot:** Call `editroom:get_project` and write its JSON output to `deliverables/<id>/pre-human-project.json` so `studio-learn` can later diff any manual edits the user makes.
3. **Export Master MP4:** Call `editroom:export` with `codec: "h264"`, `quality: "high"`, `loudness: -14`, `shape: "original"`, `name: "<episode_id>-<id>"`, `wait: true`, and copy/ensure the exported `.mp4` is saved inside `deliverables/<id>/final.mp4`.
4. **Self-Check Export:** Run `ffprobe` on `deliverables/<id>/final.mp4` to confirm resolution, `60` fps, audio stream presence, and exact duration, and call `editroom:get_frame` at 3 cut transitions to verify zero black edges, covered faces, or caption overlaps.
5. Leave Editroom open on the finished timeline for the user, and run `git add` + `git commit -m "feat(edit): assemble Editroom multi-track cut and export final MP4"`.
