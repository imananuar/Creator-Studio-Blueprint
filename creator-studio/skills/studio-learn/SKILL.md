---
name: studio-learn
description: >-
  Learn from manual adjustments the user made in Editroom by diffing the live
  Editroom project against Neon's pre-human-project.json baseline, routing
  personal craft rules into ~/.creator-passport/taste-profile.md and company
  brand rules into the channel's GEMINI.md.
---

# Studio Learn: Post-Edit Timeline Diff & Two-Layer Taste Router

Turn every manual tweak the user makes in **Editroom** into permanent institutional memory—without ever mixing personal editing craft into employer-owned files.

## Procedure

### Step 1: Capture Post-Human Editroom State & Diff
1. Locate the active deliverable's `pre-human-project.json` saved by `studio-edit` inside `episodes/<slug>/deliverables/<id>/pre-human-project.json`.
2. Call `editroom:get_project` via `call_mcp_tool` and save the live response to `episodes/<slug>/deliverables/<id>/post-human-project.json`.
3. Run [diff_editroom.py](./scripts/diff_editroom.py) `--before pre-human-project.json --after post-human-project.json` to extract concrete deltas:
   - Caption `size` or `position` shifts
   - Track/clip `gain_db` changes on `A2` (BGM) or `A3` (SFX)
   - Deleted clips (e.g., removed whoosh SFX or excess overlays)
   - Tightened/loosened A-roll cut pacing (`average_shot_duration_sec`)
   - Overlay `x` / `y` / `scale` repositioning

### Step 2: Classify Deltas into Layer 1 vs. Layer 2
Classify every detected preference strictly into one of two buckets:

1. **Layer 1 — Personal Craft (`~/.creator-passport/taste-profile.md` & `passport-manifest.json`):**
   - Pacing tightness, average shot duration, jump-cut threshold, BGM ducking dB, SFX loudness, caption vertical comfort zone, motion bounce/speed, personal miniature sizing.
   - *Rule:* Strip any mention of the company name, product name, or brand hex codes so the rule is 100% portable!

2. **Layer 2 — Company / Channel Brand Rule (`<workspace>/GEMINI.md` or `pillars/<pillar>/pillar-rules.md`):**
   - Company watermark/logo placement, mandatory legal disclaimer text, brand-specific terminology/spelling corrections, niche-specific visual formatting.

### Step 3: Quick User Confirmation & Persist
1. Present a concise two-bucket summary to the user:
   - **Going to Your Creator Passport (`~/.creator-passport/taste-profile.md`):** `<bullet list>`
   - **Staying in Company Workspace (`GEMINI.md`):** `<bullet list>`
2. Ask for a quick confirmation before writing.
3. Once confirmed, append dated entries under `## 5. Learned Preferences Log` in `~/.creator-passport/taste-profile.md` (and update numeric defaults in `passport-manifest.json` if applicable), update `<workspace>/GEMINI.md` for company rules, and commit workspace changes.
