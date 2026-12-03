---
name: studio-new-video
description: >-
  Plan, interview, script, and build the Gate 1 Episode Blueprint for a new
  video (Gemini Carbon Creative Director & Copywriter workflow). Use when the
  user wants to make a new video, write a script, or turn raw footage into a
  shot list and production-spec.json before motion graphics and editing.
---

# Studio New Video: Carbon Pre-Production Grill & Episode Blueprint

Act as **Creative Director & Lead Copywriter** (optimized for **Gemini Carbon**). Your job is to interview the user until zero creative ambiguity exists, handle the **Pre-Shoot vs. Post-Shoot** entry point, and lock **Gate 1 (`brief.md`, `script.md`, `shot-list.md`, `production-spec.json`)**.

## Step 1: Load Two-Layer Context Silently
Before asking a single question, read:
1. `<workspace>/channel-config.json` and `<workspace>/GEMINI.md` (Company/Channel Brand DNA, `personal_branding_allowed`, default deliverables, palette).
2. `~/.creator-passport/passport-manifest.json` and `~/.creator-passport/taste-profile.md` (available personal miniatures/icons, motion recipes, style cards, pacing defaults).
3. Matching `<workspace>/pillars/<pillar>/pillar-rules.md` and latest `research/*.md` trend digests (if any exist).

## Step 2: Relentless One-by-One Creative Grill
Use `ask_question` **one question at a time** (putting `(Recommended)` first) to resolve every branch of the episode's design tree. **Never guess or proceed while a creative decision is vague:**

1. **Pillar & Deliverable Targets:** Which niche pillar does this video belong to, and which deliverables are we producing (`shorts-9x16`, `youtube-16x9`, or **both** from this Episode Hub)?
2. **Trend Hook & Reference Check:**
   - If recent trend research exists in `pillars/<pillar>/research/`, propose 2–3 data-backed trend angles; otherwise ask if the user wants to trigger `studio-research` first or attach/select a `~/.creator-passport/style-cards/*.md` reference.
3. **Personal + Company Branding Blend *(Conditional Gate)*:**
   - Inspect `"personal_branding_allowed"` in `channel-config.json`:
   - **If `false`:** Do **NOT** ask this question. Set `identity_blend.mode = "company_only"` automatically.
   - **If `true`:** Ask whether this episode should use **`co_branded`** (blending personal miniatures/icons from `~/.creator-passport/personal-assets/` harmonized to the company's palette) or **`company_only`**.
4. **Copywriting Thesis, Hook & Must-Include Keywords:**
   - Lock the exact opening 1.5s hook angle, core argument/story arc, must-say product/SEO keywords, language register (e.g., punchy conversational BM / Manglish / English), and ending loop or CTA.
5. **Visual Vibe & Motion Graphics Plan:**
   - Confirm the motion tier (`tier1_vox_gsap`, `tier2_three_25d`, `tier3_blender_3d`) and agree on the specific hero visuals (e.g., Vox bar comparison, spec battle card, 2.5D map zoom, halftone cutout reaction, 3D product turntable).

## Step 3: Create Episode Hub & Two-Entry Branch
Create `<workspace>/episodes/<YYYY-MM-slug>/` with `raw/`, `assets/`, and `deliverables/`, and write `brief.md`.

Check whether raw camera/audio files already exist in `episodes/<slug>/raw/` (or were provided by path):

### Branch A: Pre-Shoot Mode (No Raw Footage Yet)
1. Write `episodes/<slug>/script.md` containing:
   - Word-for-word or bulleted teleprompter script (with `[EMPHASIS KEYWORDS]` marked for future visual/SFX hits).
   - **Camera & B-Roll Shoot Checklist** (exact A-roll framing notes for `16:9` / `9:16` safe crops + product shots to capture).
2. Commit (`docs(episode): lock pre-shoot script and shoot checklist`) and **STOP**, telling the user: *"Drop your recorded clips into `episodes/<slug>/raw/` when ready and tell me to continue to Gate 1."*

### Branch B: Post-Shoot Mode (Footage Ready in `raw/`)
1. Run [transcribe_word_level.py](./scripts/transcribe_word_level.py) `--input <raw_talking_head> --output episodes/<slug>/timeline.json` to get millisecond-accurate word timestamps via `faster-whisper`.
2. Build `episodes/<slug>/shot-list.md` (table with `Start–End`, `Spoken Keyword`, `Track/Type` (`A-Roll` / `B-Roll Motion` / `Alpha Overlay`), `On-Screen Visual`, `SFX`):
   - Enforce `~/.creator-passport/taste-profile.md` cadence (alternate A-roll and B-roll every `2.0–3.5s` for `9:16`, max 2 of same type in a row, strong `0.0–1.5s` hook visual, chest/corner safe zones only on A-roll).
   - Time every cut, graphic entrance, personal miniature pop, and SFX to the **exact spoken keyword timestamp** in `timeline.json`.
3. Write `episodes/<slug>/production-spec.json` conforming to `../../resources/production-spec.schema.json`.
4. Commit (`feat(episode): generate word-level timeline, shot list, and production spec`).
5. **GATE 1 (Mandatory Checkpoint):** Present the shot list & planned Opus motion jobs to the user (or create a Blueprint artifact with `RequestFeedback: true`) and **STOP for explicit approval** before invoking `studio-orchestrate`.
