---
name: studio-motion
description: >-
  Build, harmonize, visually QA, and render studio-grade 2D (HyperFrames +
  GSAP/SVG Vox, halftone collage, fisheye highlighter), 2.5D (Three.js), and 3D
  (Blender bpy) motion graphics and transparent ProRes 4444 alpha overlays from
  production-spec.json (Claude Opus specialist skill).
---

# Studio Motion: Multi-Tier Motion Graphics & Brand Harmonizer (Opus)

Produce broadcast/creator-grade motion graphics from `<episode>/production-spec.json` while keeping peak RAM well inside **16 GB unified memory** by rendering **strictly ONE `motion_job` at a time**.

## 1. Brand Token, Shot-Craft Catalog & Personal Miniature Harmonization
Before coding scenes:
1. Read `production-spec.json` (`identity_blend`), `<workspace>/channel-config.json`, `~/.creator-passport/taste-profile.md`, and **`~/.creator-passport/motion-recipes/shot-craft-catalog.md`** (shot recipe cards, Disney animation principles, and QA checklist).
2. Generate `episodes/<slug>/assets/brand-tokens.css` (extending `~/.creator-passport/motion-recipes/brand-tokens.css`) mapping `company_palette` to `--brand-primary`, `--brand-secondary`, `--brand-bg`, and `--brand-text`.
3. **Co-Branded Miniature Harmonization (`identity_blend.mode == "co_branded"`):**
   - Pull personal miniatures/icons from `~/.creator-passport/personal-assets/`.
   - Apply `--miniature-stroke: var(--brand-secondary)` and `--miniature-badge-bg: var(--brand-primary)` outlines, halftone frames, or drop-shadows so the creator's personal miniature looks tailor-made for the company's colour palette.
   - If a fresh creator face cutout with newspaper halftone texture is needed from the raw talking-head clip, run [person_cutout.swift](./scripts/person_cutout.swift) `<frame.png> <cutout-out.png> --halftone`.

## 2. Three-Tier Rendering Rules (Strictly Sequential — 1 Clip at a Time)

### Tier 1: Editorial / Vox / Collage / Fisheye (`tier1_vox_gsap`)
- Start from matching recipes in `~/.creator-passport/motion-recipes/` (`vox-bar-compare`, `halftone-collage-broll`, `fisheye-highlighter`, `miniature-pop-badge`, plus any installed `vibe-motion/skills` such as `ruler-progress-render`, `fisheye-motion`, or `claude-typer`).
- **Editorial Halftone Collage Pattern (`halftone-collage-broll`):** For abstract 3–5s spoken points, distill the sentence into ONE sharp visual metaphor. Optionally generate a bespoke cutout illustration via the `image-generator` subagent, then animate its torn-paper/halftone assembly in HyperFrames.
- Use deterministic frame stepping (`window.__setFrame(frame, fps)` driving a paused GSAP master timeline `tl.time(frame / fps)`) inside HyperFrames / headless Chromium—never rely on wall-clock `setTimeout` or `requestAnimationFrame` drift.
- Apply **Disney animation craft** from `shot-craft-catalog.md`: 1 clear focal point (staging), snappy anticipation/overshoot (`back.out(1.35)` / `expo.out`), `40–80ms` child stagger, subtle background drift, and `>= 0.8s + 0.25s/word` readability hold.

### Tier 2: 2.5D Spatial Parallax & Maps (`tier2_three_25d`)
- Run Three.js inside the deterministic HyperFrames page (`renderer.render(scene, camera)` inside `window.__setFrame`), arranging UI cards, charts, `threejs-earth-render` globe flyovers, or SVG map layers across Z-planes with subtle camera push/pan.

### Tier 3: Hero 3D Studio (`tier3_blender_3d`)
- Import real `.glb` / `.blend` models from `<workspace>/brand-kit/models-3d/` (never build complex products like phones or cars out of crude primitive cubes).
- Render headlessly via `/Applications/Blender.app/Contents/MacOS/Blender -b -P <scene_script.py>` using `BLENDER_EEVEE_NEXT` (Apple Silicon Metal GPU) at target resolution & `60` fps.

## 3. Output Formats (Modular for Editroom)
- **`fullscreen_broll`:** Export `60` fps `.mp4` (`-c:v libx264 -pix_fmt yuv420p -crf 18`).
- **`alpha_overlay`:** Capture PNG RGBA frames with transparent background (`background: transparent`) and encode to **Apple ProRes 4444 with Alpha** (`.mov`):
  ```bash
  ffmpeg -y -framerate 60 -i frames/%05d.png -c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le output_overlay.mov
  ```
  *(Preserves crisp transparency and soft shadows on Editroom track `V3`.)*

## 4. Mandatory Keyframe Screenshot Self-QA (Never Skip!)
For **every** `motion_job` and **every** deliverable aspect ratio (`9:16` / `16:9`):
1. Extract 3 verification PNGs at **20%**, **50%**, and **85%** of `duration_frames`.
2. Inspect all 3 PNGs using `read_file` against the checklist in `shot-craft-catalog.md`:
   - Zero text clipping, wrapping collisions, or overflowing boxes.
   - Mobile legibility (`>= 36px` effective size on `1080x1920`, contrast `>= 4.5:1`).
   - Respects `9:16` platform safe zones (nothing important in bottom `22%` or lower-right `15%`, and `alpha_overlay` badges stay out of the speaker's face zone).
   - No accidental black background on `alpha_overlay` jobs (`ffprobe` confirms `yuva444p10le`).
3. Fix any visual defect and re-verify before rendering the next job.
4. Once all `motion_jobs` pass QA, run `git add` and `git commit -m "feat(motion): render verified motion graphics for <episode_id>"`.
