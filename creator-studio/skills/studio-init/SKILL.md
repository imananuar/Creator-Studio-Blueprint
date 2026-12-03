---
name: studio-init
description: >-
  Initialize a new video production channel workspace or add a new niche pillar.
  Use when starting a fresh video project folder, onboarding an existing or
  brand-new YouTube/TikTok/Reels channel, adding a content series/niche pillar,
  or importing an attached Creator Kit / Creator Passport at a new company.
---

# Studio Init: Channel & Pillar Onboarding

Onboard a channel workspace or add a new niche pillar while keeping **Layer 1 (`~/.creator-passport/`)** strictly decoupled from **Layer 2 (`<workspace>/`)**.

## Rules of Engagement
- Ask onboarding questions **one at a time** using the `ask_question` tool, always putting a `(Recommended)` option first.
- Never ask personal taste questions that are already answered inside `~/.creator-passport/taste-profile.md` or an attached Creator Kit.

## Procedure

### Phase 1: Creator Passport & Attached Config Crawl
1. Check whether the user attached or pointed to a portable config / `creator-kit.zip` / folder (e.g., *"I have my config ready"*), OR whether `~/.creator-passport/passport-manifest.json` already exists on this Mac:
   - Run [crawl_passport.py](./scripts/crawl_passport.py) passing `--source <attached_path>` (if provided) or `--inspect-only` (if already installed at `~/.creator-passport/`).
   - If importing a kit on a fresh Mac, `crawl_passport.py` restores `~/.creator-passport/` and reports all discovered miniatures, personal icons, cutouts, motion recipes, style cards, and default taste parameters.
   - Summarize in 2 lines what personal assets and taste settings were loaded so the user knows they do not need to repeat them.

### Phase 2: Channel & Company Gap Interview (One Question at a Time)
Walk through only the unresolved channel/company decisions one by one:

1. **Channel Status (Existing vs. Brand-New) — Skip if adding a pillar to an already-initialized workspace:**
   - Ask if this workspace is for an **existing channel** (YouTube / TikTok / IG links) or a **brand-new channel**.
   - **If Existing:** Ask for the URLs/handles, then dispatch an isolated subagent (`yt-dlp --flat-playlist -J` for YouTube + `browser` subagent with `Model: "flash"` for TikTok/IG) to extract bio, top-viewed video hooks, typical durations, and language/tone. Present the drafted **Brand DNA** and ask the user only to confirm or tweak gaps.
   - **If Brand-New:** Interview for brand name, target audience, language/slang (e.g., Bahasa Malaysia / English / Manglish), and 2–3 brand hex colours.

2. **Niche Pillars:**
   - Ask which initial content pillar(s) this channel covers (e.g., `tech-review`, `ev-cars`), creating `pillars/<slug>/pillar-rules.md` and `pillars/<slug>/research/` for each.

3. **Personal Branding Policy Gate (Asked Once per Channel):**
   - Ask: *"Is your personal branding (miniatures, personal icons, creator stamps from your Creator Passport) allowed alongside this company/channel's brand?"*
   - Store `"personal_branding_allowed": true | false` in `channel-config.json`.
   - Note: If `false`, `studio-new-video` will never ask about miniature blending on future episodes (invisible Passport taste still applies).

4. **Default Deliverable Presets:**
   - Ask which default deliverable targets apply (`9:16` vertical short-form + target seconds, `16:9` horizontal long-form + target minutes, or **both** from one Episode Hub).

5. **Visual Vibe & Reference Discovery:**
   - Ask what default motion aesthetic fits this channel/pillar:
     - `tier1_vox_gsap` — 2D Editorial / Vox / MKBHD spec cards & halftone cutouts (HyperFrames + GSAP/SVG)
     - `tier2_three_25d` — 2.5D Spatial Camera, Parallax Cards & Map Flyovers (Three.js inside HyperFrames)
     - `tier3_blender_3d` — Full 3D Studio Hero Assets (Headless Blender `bpy` + Metal EEVEE)
     - `minimal_clean` — Clean cuts, typography & subtle lower-thirds only
   - Ask if they have any **reference video links or local `.mp4`s** right now; if provided, invoke `studio-research` to distil them into `~/.creator-passport/style-cards/`.

6. **Audio & Subscription Source Mapping:**
   - Ask where BGM and SFX come from for this project: a music subscription folder (Artlist / Epidemic Sound), a custom local folder (e.g. `Downloaded Music`), or a shared studio vault (`~/video-studio/_shared-vault/`).
   - Run [index_audio.py](./scripts/index_audio.py) on the chosen path(s) to generate `brand-kit/audio-index.json` (duration, sample rate, loudness, folder mood tags).

### Phase 3: Just-in-Time Environment & Asset Provisioning
1. Run [check_env.sh](./scripts/check_env.sh) `--tier <chosen_tier>` inside `<workspace>` to inspect:
   - Core tools: `node`, `python3`, `ffmpeg`, `git`, `/Applications/Editroom.app`, and `editroom` MCP availability.
   - Project-local Python `.venv` with `faster-whisper` and `yt-dlp`.
   - Tier-specific tools:
     - `tier1_vox_gsap` / `tier2_three_25d`: project-local `package.json` with `hyperframes`, `gsap` (and `three` for Tier 2).
     - `tier3_3d`: `/Applications/Blender.app` + check whether a 3D asset library folder or Sketchfab/PolyHaven connector is configured. If 3D is chosen without `.glb`/`.blend` asset sources, guide the user step-by-step to connect Sketchfab API / PolyHaven HDRIs or create `brand-kit/models-3d/` so Opus never resorts to crude procedural meshes.
2. Install any missing project-local packages inside `<workspace>` (never globally with `npm -g` or global `pip`), using Homebrew only for missing system binaries (`node`, `python3`, `ffmpeg`, `git`) and reporting exactly what was installed.

### Phase 4: Write Workspace Memory & Commit
1. Create `<workspace>/channel-config.json` with all structured channel settings.
2. Create `<workspace>/GEMINI.md` containing:
   - Channel Brand DNA, compliance/editorial rules, palette, typography, and active pillars.
   - Explicit `@[Creator Taste Profile](/Users/<username>/.creator-passport/taste-profile.md)` include (using the resolved absolute home path) so every new chat window automatically loads both Company Brand DNA and Personal Creator Taste.
3. Scaffold `brand-kit/`, `pillars/<slug>/pillar-rules.md`, and `episodes/`.
4. Ensure `.venv/`, `node_modules/`, and `episodes/*/raw/` are in `.gitignore`, run `git init` (if not already a git repo), and commit: `chore(studio): initialize channel workspace and pillar profiles`.
