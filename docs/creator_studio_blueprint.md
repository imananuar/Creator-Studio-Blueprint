# Creator Studio: End-to-End AI Video Production Blueprint

This blueprint captures our finalized architecture: **Two-Layer Identity (Personal Creator Passport vs. Company Brand)**, **how the system runs across Carbon, Opus, and Neon**, **how you use it day-to-day (including switching companies)**, and the **8 skills inside the `creator-studio` plugin**.

---

## 1. Two-Layer Identity & Workspace Memory Architecture

To ensure **your personal creative brain and personal branding assets belong 100% to you**—even while working on an employer's or client's channel—identity is strictly separated into **two decoupled layers**:

1. **Layer 1: Personal Creator Passport (`~/.creator-passport/`) — 100% Yours, Zero Company IP**
   - Travels with you across every channel, client, and future employer.
   - Contains your **Personal Branding Assets** (`miniatures/`, `personal-icons/`, `avatar-cutouts/`, `signature-sfx/`), your **Personal Taste Profile** (`taste-profile.md`—cut tightness, BGM ducking dB, caption rhythm, spring physics), **Parameterized Motion Recipes** (`motion-recipes/` built with CSS variables so they adopt any company's palette automatically), and your career-wide **Public Style Vault** (`style-cards/`).
2. **Layer 2: Company / Channel Workspace (`~/video-studio/<channel-name>/`) — Employer / Brand Scoped**
   - Opening a new chat inside a channel workspace automatically loads its `GEMINI.md`, which combines **Company Brand DNA** + a live `@` reference to `~/.creator-passport/taste-profile.md`.
   - Holds **Niche / Series Pillars** (`pillars/tech-review/`, `pillars/ev-cars/`) and **Episode Hubs** (`episodes/<slug>/`).

```text
~/.gemini/config/plugins/creator-studio/      # Global plugin (installed once, active everywhere)
├── plugin.json
├── mcp_config.json                           # Editroom MCP + optional 3D asset MCPs
└── skills/                                   # All 8 studio skills (listed in Section 4)

~/.creator-passport/                          # LAYER 1: YOUR PORTABLE CREATOR BRAIN (Syncable to private Git / Zip)
├── passport-manifest.json                    # Inventory of personal assets, preferred motion tiers & tool deps
├── taste-profile.md                          # Personal editing craft: cut ms, ducking dB, pacing, spring curves
├── personal-assets/
│   ├── miniatures/                           # Your chibi / miniature poses (PNG/SVG/3D)
│   ├── icons/                                # Personal badges, creator stamps, watermarks
│   ├── cutouts/                              # Reusable halftone / segmented creator reaction cutouts
│   └── signature-sfx/                        # Your go-to personal sound effects
├── motion-recipes/                           # Parameterized GSAP / Three.js / HyperFrames components (CSS token-driven)
└── style-cards/                              # Career-wide vault of public YT/TikTok editing breakdowns (<500 tokens each)

~/video-studio/
├── _shared-vault/                            # Optional shared universal SFX & royalty-free BGM
└── <company-or-channel-name>/                # LAYER 2: OPEN THIS AS AN ANTIGRAVITY PROJECT
    ├── GEMINI.md                             # Auto-loaded every new chat: Company Brand DNA + links ~/.creator-passport/taste-profile.md
    ├── channel-config.json                   # Deliverables (9:16, 16:9), personal_branding_allowed (bool), audio paths
    ├── brand-kit/                            # Company logos, corporate hex colours, fonts, LUTs, brand guidelines
    ├── pillars/                              # Multi-niche profiles inside one channel
    │   ├── tech-review/
    │   │   ├── pillar-rules.md               # Niche tone, pacing & motion tier
    │   │   └── research/                     # Saved Top-10 trend digests
    │   └── ev-cars/
    │       ├── pillar-rules.md
    │       └── research/
    └── episodes/
        └── 2026-12-xiaomi-su7-review/        # Episode Hub (one core idea -> multiple platform deliverables)
            ├── brief.md                      # Locked creative vision (including Personal + Company blend choice)
            ├── script.md                     # Spoken script + shoot checklist (Pre-Shoot) or aligned transcript
            ├── production-spec.json          # Machine-readable handoff contract for Opus & Neon
            ├── shot-list.md                  # Timestamped A-roll / B-roll / Miniature / Overlay / SFX plan
            ├── timeline.json                 # faster-whisper millisecond word-level transcript
            ├── raw/                          # Raw camera A-roll, product B-roll, screen recordings
            ├── assets/
            │   ├── motion-16x9/              # Opus standalone B-roll (.mp4) & transparent overlays (.mov ProRes 4444)
            │   ├── motion-9x16/              # Responsive 9:16 variants
            │   └── audio/                    # Selected BGM, SFX hits, ducked/normalised -14 LUFS stems
            └── deliverables/
                ├── youtube-16x9/             # Editroom .room project + final MP4 + title/thumbnail/chapters pack
                └── shorts-9x16/              # Editroom .room project + final MP4 + TikTok/Reels/Shorts copy pack
```

---

## 2. End-to-End Orchestration Flow (Carbon → Opus → Neon)

> [!IMPORTANT]
> **M4 (16 GB RAM) Sequential Safety Rule:** `studio-orchestrate` uses Antigravity's native `swarm` roster to pin exact models (**Gemini Carbon**, **Claude Opus**, **Gemini Neon**) inside one episode window, enforcing a **strict 1-active-worker relay**. Opus renders one scene at a time and sleeps (`waiting`, zero RAM) before Neon wakes up.

```mermaid
flowchart TD
    Start["Open New Chat in Channel Workspace (Gemini Carbon)"] --> AutoContext["GEMINI.md Auto-Loads: Company Brand + Linked Creator Passport"]
    AutoContext --> EntryChoice{"What do you want to do today?"}

    EntryChoice -->|"New Channel / New Job"| Init["Skill: studio-init (Crawl Attached Passport if given -> Ask Only Company Gaps)"]
    EntryChoice -->|"Scout trends or save reference"| Res["Skill: studio-research (3-Engine: last30days + Agent-Reach + yt-dlp/Browser -> trend-digest & style-cards)"]
    EntryChoice -->|"Pack up for new company/Mac"| Pass["Skill: studio-passport (IP-Clean Audit -> Export Self-Bootstrapping Kit)"]
    EntryChoice -->|"Make a new video"| NewVid["Skill: studio-new-video (Carbon Deep-Dive Grill)"]

    Init --> NewVid
    Res --> NewVid

    NewVid --> Grill["Carbon Grills Relentlessly: Pillar, 16:9 vs 9:16, Trend Hooks, 2D/2.5D/3D Vibe, Personal+Company Blend (if allowed), Keywords"]
    Grill --> ClearCheck{"Vision 100% Clear?"}
    ClearCheck -->|"No (Gaps remain)"| Grill
    ClearCheck -->|"Yes"| ModeCheck{"Raw Footage Already in raw/?"}

    ModeCheck -->|"No (Pre-Shoot Mode)"| PreShoot["Carbon Writes Script + Camera/B-Roll Shoot List -> PAUSE While You Film"]
    PreShoot --> DropRaw["You Drop Recorded Clips into raw/ & Resume"]
    DropRaw --> Whisper["faster-whisper Word-Level Transcription (timeline.json)"]
    ModeCheck -->|"Yes (Post-Shoot Mode)"| Whisper

    Whisper --> Blueprint["Carbon Generates Timestamped Shot List + Motion Spec"]
    Blueprint --> Gate1[["GATE 1: You Review & Approve Episode Blueprint"]]

    Gate1 -->|"Approved"| Orch["Skill: studio-orchestrate (Sequential Relay Swarm)"]
    Orch --> Opus["Wake Worker 1: motion-designer (Pinned to Opus)"]
    Opus --> OpusWork["Skill: studio-motion -> Shot-Craft Catalog + Halftone Collage/Fisheye + Harmonized Miniatures -> 1-by-1 Keyframe QA -> Sleep"]
    OpusWork --> Neon["Wake Worker 2: video-editor (Pinned to Neon)"]
    Neon --> NeonWork["Skill: studio-edit -> Cut A-Roll + Audio Ducking (-14 LUFS) + Tactile/Synth SFX + Editroom V1-V4 & A1-A3 -> Sleep"]
    NeonWork --> CarbonQA["Carbon Final QA + Retention Audit + Platform Copy Pack"]
    CarbonQA --> Gate2[["GATE 2: Final Delivery (Open in Editroom for Tweaks)"]]

    Gate2 -->|"After manual Editroom tweaks"| Learn["Skill: studio-learn (Diff Timeline -> Route Personal Craft to Passport vs. Brand Rule to GEMINI.md)"]
```

---

## 3. How You Use It (User Playbook)

### Workflow A: Initializing a Channel—Fresh OR Bringing Your Config to a New Company (`studio-init`)
1. Open a new project folder (e.g., `~/video-studio/new-company-channel/`).
2. **If moving to a new company / fresh laptop:** Attach or point to your exported **Creator Kit** (`creator-kit.zip` or folder) and say: **"Initialize project — I have my config ready."**
   - **Smart Config Crawler:** Installs the `creator-studio` plugin if missing on the new Mac, links your `taste-profile.md`, miniatures, icons, motion recipes, and style cards into `~/.creator-passport/`, checks local tools (`Editroom`, `Whisper`, `HyperFrames`, `Blender`), and **skips 100% of personal taste questions**.
3. **Interviews Only on Channel / Company Specifics:**
   - **Existing vs. New Channel:** Auto-audits provided TikTok/YouTube/IG links to draft Brand DNA, then interviews only on gaps (or full brand interview if brand-new).
   - **Personal Branding Policy Gate (Asked Once per Channel):** *"Is your personal branding (miniatures, personal icons) allowed alongside this company's brand?"* → Saves `personal_branding_allowed: true | false` in `channel-config.json`.
   - **Deliverable Presets:** Sets default formats & durations (`9:16` vertical, `16:9` horizontal, or both).
   - **Visual Vibe & Just-in-Time Setup:** Picks default motion tier (*2D Vox Editorial*, *2.5D Three.js Spatial*, or *3D Blender Studio*) and guides installation/connection of any missing engines or 3D asset sources (Sketchfab / PolyHaven `.glb` models).
   - **Audio & Subscription Mapping:** Links this project's audio source (Artlist/Epidemic Sound subscription folder, your `Downloaded Music`, or shared `_shared-vault`).

### Workflow B: Trend Research & Building Your Career Style Vault (`studio-research`)
- **"Research top 10 `<niche>` videos on YouTube and TikTok"** → Isolated subagent (`yt-dlp` + Browser Subagent) writes a compact `trend-digest.md` inside `pillars/<niche>/research/` without bloating your chat context.
- **"Save this video as a reference: `<URL or .mp4>`"** → Extracts a `<500`-token `style-card.md` directly into `~/.creator-passport/style-cards/` (since public video style breakdowns contain zero company IP, your reference library grows across your whole career).

### Workflow C: Producing a Video End-to-End (`studio-new-video` → `studio-orchestrate`)
1. Open a new chat in the channel workspace (**Gemini Carbon** selected). Both Company `GEMINI.md` and your Passport `taste-profile.md` are active immediately.
2. Say: **"New `<pillar>` video on `<topic>`"**.
3. **Carbon's Relentless Pre-Production Grill (`studio-new-video`):**
   - Interviews you one decision at a time:
     - Deliverables for this episode (`9:16`, `16:9`, or both)?
     - **Personal + Company Blend Check** *(asked ONLY if `personal_branding_allowed: true`)*: *"Should this video blend your personal miniature/icon with the company brand, or run strictly company-branded?"*
     - Trend angles from `trend-digest.md` or visual inspiration from `style-cards/`?
     - Visual look & motion graphics needed (2D Vox chart, halftone cutout, 2.5D map, 3D hero)?
     - Must-include copywriting keywords, hook tone, and CTA?
   - Refuses to proceed until every creative decision is crystal clear.
4. **Pre-Shoot vs. Post-Shoot Branch → Gate 1 (Blueprint Sign-Off):**
   - If unfilmed: outputs `script.md` + **Camera/B-Roll Checklist** and pauses while you film and drop clips into `raw/`.
   - Once footage is in `raw/`: runs `faster-whisper` (`timeline.json`), builds keyword-timed `shot-list.md` + `production-spec.json`, and pauses at **Gate 1** for your approval.
5. **Sequential Relay Swarm (`studio-orchestrate`):**
   - **Opus (`motion-designer`)**: Pulls parameterized recipes from `~/.creator-passport/motion-recipes/`. When blending your personal miniature/icon into a company video, Opus **harmonizes outlines/accents/backdrops around your miniature** to match the company's hex palette. Screenshots keyframes to fix bugs, renders standalone `.mp4` B-roll + transparent ProRes 4444 `.mov` overlays one clip at a time, commits, and sleeps.
   - **Neon (`video-editor`)**: Trims raw A-roll via `timeline.json` using your Passport's cut-tightness rules, ducks BGM & normalises audio to `-14 LUFS`, lays out **Editroom** (`V1` A-roll, `V2` B-roll, `V3` alpha overlays & personal miniatures, `V4` captions, `A1–A3` audio), exports `./deliverables/<format>/final.mp4`, and sleeps.
   - **Carbon**: Watches the export and presents **Gate 2** (editable Editroom timeline + `.mp4` + retention critique + platform titles/captions/hashtags).

### Workflow D: Learning Your Taste vs. Company Rules (`studio-learn`)
- After manually tweaking Neon's timeline in Editroom, say: **"Learn from my Editroom changes."**
- `studio-learn` diffs the live Editroom timeline against Neon's draft and classifies every adjustment:
  - **Personal Craft** (e.g., *"tighter 120ms jump cuts, -17dB BGM ducking, chest-high captions"*) → routed to **`~/.creator-passport/taste-profile.md`**.
  - **Company Rule** (e.g., *"company logo pinned top-right at 8% scale"*) → routed to **`<channel>/GEMINI.md`**.
- Shows you a 2-line preview to confirm before writing.

### Workflow E: Leaving a Company / Moving to a New Machine (`studio-passport`)
- Say: **"Export my Creator Kit."**
- Runs an **IP Sanitizer Check** (verifying zero company logos, product names, or proprietary client rules exist inside `~/.creator-passport/`), then packages **both** the `creator-studio` plugin + your `~/.creator-passport/` into a single `creator-kit.zip` (or pushes to your private personal Git repo)—ready to attach into `studio-init` on Day 1 at your next company.

---

## 4. Complete Catalog of Skills to Build (8 Skills)

All 8 skills live inside `~/.gemini/config/plugins/creator-studio/skills/`:

| # | Skill Name | Primary Model | Trigger / Purpose | Key Scripts & Capabilities |
| :--- | :--- | :--- | :--- | :--- |
| **1** | `studio-init` | Any (Carbon default) | Onboard a new channel or niche pillar. Includes **Smart Config Crawler** when you attach a Creator Kit/Passport, existing YT/TikTok channel auto-audit, `personal_branding_allowed` policy gate, 2D/2.5D/3D JIT setup, and audio folder indexing. | `scripts/crawl_passport.py`, `scripts/check_env.sh` (Node, venv, FFmpeg, Whisper, HyperFrames, Blender, Editroom MCP), `scripts/index_audio.py`. |
| **2** | `studio-passport` | Any (Carbon default) | Manage your portable Creator Passport (`~/.creator-passport/`): add/tag new personal miniatures & icons, run the **Company IP Audit**, and export/sync a **Self-Bootstrapping Creator Kit** (Plugin + Passport + `bootstrap.sh`). | `scripts/ip_audit.py`, `scripts/export_creator_kit.py` (bundles plugin + passport cleanly). |
| **3** | `studio-research` | Subagent (`flash` / `inherit`) | On-demand Top-10 YouTube/TikTok trend research (saved to pillar `research/`) OR reference video style extraction (saved directly into `~/.creator-passport/style-cards/`). | `scripts/yt_top10.py` (`yt-dlp`), TikTok Browser Subagent workflow, `scripts/extract_style_frames.py`. |
| **4** | `studio-new-video` | **Gemini Carbon** | Creative Director & Copywriter skill. Runs the relentless `/grill-me` pre-production interview (checking `personal_branding_allowed` before asking about miniature blending), handles Pre-Shoot vs. Post-Shoot, and locks Gate 1 (`brief.md`, `script.md`, `shot-list.md`, `production-spec.json`). | `scripts/transcribe_word_level.py` (`faster-whisper` -> `timeline.json`), multi-deliverable (`16:9` + `9:16`) spec builder. |
| **5** | `studio-orchestrate` | **Gemini Carbon** (Coordinator) | Runs after Gate 1 sign-off. Executes the **Sequential Relay Swarm** (`swarm` tool): wakes `motion-designer` (Opus) -> verifies renders -> puts Opus idle -> wakes `video-editor` (Neon) -> verifies Editroom & MP4 -> runs Carbon retention & copy review. | Swarm roster brief templates, `production-spec.json` validator, 16GB RAM single-worker guardrails, phase `git commit` checkpoints. |
| **6** | `studio-motion` | **Claude Opus** | Renders motion clips 1-by-1 from `production-spec.json` using Passport `motion-recipes/` (Tier 1 HyperFrames + GSAP/SVG Vox, Tier 2 Three.js 2.5D, Tier 3 Headless Blender `bpy`). Harmonizes personal miniatures with company palettes & enforces keyframe screenshot self-QA. | Brand CSS token injector, macOS Vision cutout + halftone script (`scripts/person_cutout.swift`), ProRes 4444 alpha overlay renderer. |
| **7** | `studio-edit` | **Gemini Neon** | Precision editing & multi-track assembly. Applies Passport `taste-profile.md` cut/audio rules, masters `-14 LUFS` sidechain-ducked audio, builds frame-aligned **Editroom** timelines (`V1–V4`, `A1–A3`) per deliverable (`16:9` / `9:16`), saves `pre-human-project.json` snapshot, and exports `.mp4`. | `editroom` MCP playbook, `scripts/audio_master.py` (FFmpeg sidechain ducking + `loudnorm`). |
| **8** | `studio-learn` | Any (Carbon default) | Diffs your manual Editroom edits against `pre-human-project.json`, classifies each change into **Personal Craft** (`~/.creator-passport/taste-profile.md`) vs. **Company Rule** (`<channel>/GEMINI.md`), and saves upon your quick confirmation. | `scripts/diff_editroom.py` (compares Editroom `get_project` state vs. Neon baseline). |

---

## 5. Updated Handoff Contract (`production-spec.json`)

Notice how `identity_blend` passes both Company Brand tokens and your Creator Passport miniature/taste pointers cleanly to Opus and Neon:

```json
{
  "episode_id": "2026-12-xiaomi-su7-review",
  "channel": "company-auto-my",
  "pillar": "ev-cars",
  "language": "ms-MY",
  "vibe_tier": "2.5d-vox",
  "identity_blend": {
    "mode": "co_branded",
    "company_palette": ["#0A192F", "#FFD700", "#F8FAFC"],
    "passport_taste_ref": "~/.creator-passport/taste-profile.md",
    "active_personal_assets": [
      "~/.creator-passport/personal-assets/miniatures/iman-shocked.png",
      "~/.creator-passport/personal-assets/icons/iman-stamp.svg"
    ],
    "palette_harmonization": "tint_outline_and_badge_to_company_secondary"
  },
  "deliverables": [
    { "id": "shorts-9x16", "width": 1080, "height": 1920, "fps": 60, "target_sec": 60 },
    { "id": "youtube-16x9", "width": 1920, "height": 1080, "fps": 60, "target_sec": 480 }
  ],
  "motion_jobs": [
    {
      "job_id": "m01_hook_range_compare",
      "type": "fullscreen_broll",
      "tier": "tier1_vox_gsap",
      "recipe": "~/.creator-passport/motion-recipes/vox-bar-race",
      "deliverables": ["shorts-9x16", "youtube-16x9"],
      "duration_frames": 150,
      "trigger_keyword": "700 kilometer",
      "visual_brief": "Vox grid in company navy/gold, animated bar race Xiaomi SU7 vs Model 3, highlighter slam on 700KM"
    },
    {
      "job_id": "m02_miniature_reaction",
      "type": "alpha_overlay",
      "tier": "tier1_vox_gsap",
      "deliverables": ["shorts-9x16"],
      "duration_frames": 90,
      "safe_zone": "bottom_left_above_caption",
      "visual_brief": "Pop in iman-shocked.png miniature with #FFD700 halftone border + price bubble RM 1xx,xxx?!"
    }
  ]
}
```
