---
name: studio-orchestrate
description: >-
  Execute the multi-model Sequential Relay Swarm (Gemini Carbon coordinator ->
  Claude Opus motion-designer -> Gemini Neon video-editor -> Carbon retention QA)
  after the user approves the Gate 1 Episode Blueprint.
---

# Studio Orchestrate: Sequential Multi-Model Relay Swarm

Run **after** the user approves **Gate 1** (`shot-list.md` + `production-spec.json`) and raw footage + `timeline.json` exist in `episodes/<slug>/`.

> **Explicit Tool Authorization:** This skill explicitly instructs you to call the `swarm` tool to orchestrate model-pinned specialist workers (`motion-designer` on **Opus** and `video-editor` on **Neon**) in a **strict 1-worker-at-a-time sequential relay** so a 16 GB Apple Silicon Mac never runs heavy renders concurrently.

## Procedure

### Phase 1: Model Discovery & Swarm Initialization
1. Read `~/.gemini/antigravity/builtin/skills/swarm_pane/SKILL.md` so the Swarm Overview UI stays clean and informative.
2. Call `swarm(action="models", all=true)` to inspect exact accepted model identifiers:
   - Pick the best available **Opus** model identifier for `motion-designer` (if unavailable in the user's account, pause and ask the user which model from the returned list to use—never silently substitute without telling them).
   - Pick the best available **Neon** model identifier for `video-editor`.
3. Name the swarm: `swarm(action="title", title="Studio Relay: <episode_id>")`.

### Phase 2: Relay Leg 1 — Motion Graphics (`motion-designer` on Opus)
*(Skip directly to Phase 3 if `production-spec.json` has zero `motion_jobs`.)*

1. Spawn `motion-designer` with `workspace: "inherit"`:
   ```text
   swarm(
     action="add",
     name="motion-designer",
     model="<resolved_opus_model>",
     workspace="inherit",
     brief="You own all motion_jobs in <abs_episode_path>/production-spec.json. Read and follow the studio-motion skill strictly: harmonize personal miniatures/tokens with company_palette, render strictly ONE clip at a time (60fps MP4 for fullscreen_broll, ProRes 4444 alpha .mov for alpha_overlay), screenshot keyframes at 20%/50%/85% and visually inspect every shot via read_file to fix clipping/contrast/safe-zone bugs before moving on, commit finished assets to git, and post a completion summary naming @coordinator."
   )
   ```
2. **STOP calling tools immediately** after `swarm(action="add", ...)` so the system wakes you reactively when `motion-designer` finishes and posts back.
3. Upon wakeup:
   - Call `swarm(action="status")` to verify `motion-designer` is in `waiting` state (not still running background renders).
   - Verify every expected output file in `production-spec.json` (`assets/motion-*/...`) exists and is non-empty via `ffprobe`.

### Phase 3: Relay Leg 2 — Timeline & Audio Assembly (`video-editor` on Neon)
1. Only after `motion-designer` is `waiting`, spawn `video-editor` with `workspace: "inherit"`:
   ```text
   swarm(
     action="add",
     name="video-editor",
     model="<resolved_neon_model>",
     workspace="inherit",
     brief="You own final video/audio editing and Editroom multi-track assembly for <abs_episode_path>/production-spec.json and shot-list.md. Read and follow the studio-edit skill strictly: apply ~/.creator-passport/taste-profile.md rules, master audio (-14 LUFS with sidechain BGM ducking), assemble frame-snapped tracks V1-V4 and A1-A3 via the editroom MCP for each target deliverable, save pre-human-project.json snapshot for studio-learn, export final MP4s to deliverables/<id>/, leave Editroom open, commit to git, and report back to @coordinator."
   )
   ```
2. **STOP calling tools immediately** and wait for `video-editor` to report completion.

### Phase 4: Carbon Gate 2 QA & Creator Growth Report
1. Verify exported `deliverables/<id>/final.mp4` exists, inspect `ffprobe` streams/duration, and extract sample composite frames across cuts (`ffmpeg`) to verify visual alignment via `read_file`.
2. Shut down completed swarm workers cleanly (`swarm(action="kill", name="motion-designer")` and `swarm(action="kill", name="video-editor")`) now that all files are committed in the shared workspace.
3. Deliver **Gate 2** to the user with:
   - Clickable links to `deliverables/*/final.mp4`, `shot-list.md`, and confirmation that **Editroom** is open and multi-track editable.
   - **Retention & Growth Review** specific to *this* episode:
     1. Score the `0.0–1.5s` hook (`/10`) + **3 stronger hook alternatives** in the episode's target language.
     2. Exact timestamps where viewer drop-off risk is highest and why.
     3. Platform-ready titles, on-screen hook text, captions, and hashtags for each target platform (TikTok / IG Reels / YouTube Shorts / YouTube Long-Form).
     4. Two concrete **A/B test ideas** for the next episode.
   - Reminder: *"Tweak anything you like directly on the open Editroom timeline, then say `Learn from my Editroom changes` to save your preferences."*
