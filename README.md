# Creator Studio Blueprint

A multi-model AI video production workflow for [Antigravity](https://antigravity.google), packaged as a global plugin. One creative brief goes through **Gemini Carbon** (creative direction and copy), **Claude Opus** (motion graphics) and **Gemini Neon** (editing in Editroom), and comes out as finished 9:16 and/or 16:9 videos on an editable timeline.

## Two-Layer Identity

| Layer | Location | Owns |
| :--- | :--- | :--- |
| **1. Creator Passport** (personal, portable) | `~/.creator-passport/` | Your editing taste, miniatures/icons/cutouts, signature SFX, motion recipes, style cards |
| **2. Channel Workspace** (company/brand) | `<channel-folder>/` | `GEMINI.md` brand DNA, `channel-config.json`, brand kit, niche pillars, episodes |

Company IP never goes into the Passport, so you can take your taste and personal assets with you when you change jobs.

## Install (macOS)

```bash
git clone https://github.com/imananuar/Creator-Studio-Blueprint.git
cd Creator-Studio-Blueprint
./bootstrap.sh          # symlinks the plugin; use --copy for a plain copy
```

`bootstrap.sh`:
- links `creator-studio/` to `~/.gemini/config/plugins/creator-studio`
- seeds `~/.creator-passport/` from `creator-passport-template/` **only if you don't already have one**

**Requirements:** Antigravity, `git`, `node`, `python3`, `ffmpeg`, Editroom (`/Applications/Editroom.app`). Optional: Blender (for 3D motion). `studio-init` checks for these and installs project-local packages (faster-whisper, yt-dlp, HyperFrames, GSAP) when needed.

**Optional ecosystem power-ups** (automatically detected by `studio-init` and `studio-research`):
```bash
# 30-day multi-platform social pulse (Reddit, X, YouTube, TikTok, HN)
npx skills add mvanhorn/last30days-skill

# Unified reader for YouTube subtitles, Reddit, X, Bilibili, Xiaohongshu (GitHub release via uv, NOT PyPI)
uv tool install https://github.com/Panniantong/Agent-Reach/archive/refs/tags/v1.6.0.zip && agent-reach setup

# Extra specialized motion templates (fisheye, ruler-progress, threejs-earth, claude-typer)
npx skills add vibe-motion/skills
```

## The 8 skills

| Skill | Model | What it does |
| :--- | :--- | :--- |
| `studio-init` | Any | Sets up a channel or niche pillar, imports an attached Creator Kit, audits existing YT/TikTok channels, sets the personal-branding policy, 2D/2.5D/3D setup, audio sources |
| `studio-passport` | Any | Personal asset inventory, company IP audit, Creator Kit export |
| `studio-research` | Subagent | 3-engine research (`last30days` 30-day pulse + `Agent-Reach` URL reader + `yt-dlp`/Browser fallback); reference video style cards |
| `studio-new-video` | **Carbon** | Grill-me pre-production interview, pre-shoot/post-shoot branch, word-level transcript, Gate 1 blueprint |
| `studio-orchestrate` | **Carbon** | Runs workers one at a time (Opus, then Neon), then Gate 2 QA and a retention report |
| `studio-motion` | **Opus** | HyperFrames + GSAP/SVG (Vox, halftone collage, fisheye highlighter), Three.js 2.5D, Blender 3D; Shot-Craft & Disney animation rules; ProRes 4444 alpha overlays |
| `studio-edit` | **Neon** | A-roll cuts, ducked BGM, -14 LUFS master, tactile/procedural SFX (`synth_sfx.py`), frame-aligned Editroom timeline (V1–V4, A1–A3) |
| `studio-learn` | Any | Compares your manual Editroom tweaks with Neon's draft; sends personal craft rules to the Passport and brand rules to the workspace |

## Day-to-day

1. Open a channel folder in Antigravity, then: **"Initialize this channel"**
2. **"New tech review video on <topic>"**: Carbon interviews you until the brief is clear, then you approve Gate 1
3. Opus and Neon build the video, then you review Gate 2 in Editroom
4. **"Learn from my Editroom changes"**
5. Changing jobs or Macs: **"Export my Creator Kit"**

Full architecture: [docs/creator_studio_blueprint.md](docs/creator_studio_blueprint.md).

## Repo layout

```text
creator-studio/              # The Antigravity plugin (skills, rules, schema, scripts)
creator-passport-template/   # Starter Passport: default taste profile, starter motion recipes, empty asset folders
docs/                        # Architecture blueprint
bootstrap.sh                 # Installer
```

## License

MIT
