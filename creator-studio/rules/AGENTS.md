# Creator Studio Operating Rules

When working inside a video channel workspace (identified by `channel-config.json` or when the user asks to initialize a channel, research videos, create a video, build motion graphics, edit in Editroom, learn from edits, or export their Creator Kit):

1. **Two-Layer Identity Separation:**
   - **Layer 1 (`~/.creator-passport/`):** Owns all personal editing taste (`taste-profile.md`), personal branding assets (`personal-assets/miniatures/`, `icons/`, `cutouts/`, `signature-sfx/`), reusable parameterized `motion-recipes/`, and career-wide `style-cards/`. Never write employer/client proprietary names, logos, or compliance rules into `~/.creator-passport/`.
   - **Layer 2 (`<workspace>/`):** Owns company/channel brand identity (`GEMINI.md`, `channel-config.json`, `brand-kit/`, `pillars/`, `episodes/`).
2. **Personal Branding Two-Stage Gate:**
   - Check `personal_branding_allowed` in `<workspace>/channel-config.json`. If `false`, never ask to include personal miniatures/icons on screen (still apply invisible editing taste from `~/.creator-passport/taste-profile.md`). If `true`, ask per episode during `studio-new-video` whether to blend personal + company branding or run company-only.
3. **Hardware & RAM Safety (Apple Silicon 16 GB Guardrail):**
   - Render motion scenes strictly **one clip at a time** (never spawn concurrent headless browsers or concurrent Blender renders).
   - When orchestrating Carbon (Creative/Copy), Opus (Motion), and Neon (Video Editing) via `studio-orchestrate`, run a **strict sequential 1-worker-at-a-time relay** so `motion-designer` returns to `waiting` before `video-editor` starts.
4. **Skill Routing:**
   - Onboarding / new channel / new pillar / attaching config -> `studio-init`
   - Exporting / auditing / importing portable Creator Kit -> `studio-passport`
   - Top-10 YT/TikTok trends or analyzing reference links/MP4s -> `studio-research`
   - Planning & scripting a new episode (deep-dive grill) -> `studio-new-video`
   - Running Opus + Neon after Gate 1 Blueprint approval -> `studio-orchestrate`
   - Building 2D/2.5D/3D motion graphics & alpha overlays -> `studio-motion`
   - Cutting A-roll, mastering -14 LUFS audio & Editroom assembly -> `studio-edit`
   - Extracting preferences from manual Editroom tweaks -> `studio-learn`
