---
name: studio-research
description: >-
  Research top-performing YouTube, TikTok, Reddit, and X trends from the last
  30 days or extract reusable editing style rules from reference video URLs and
  local MP4 files. Integrates last30days, Agent-Reach, yt-dlp, and browser
  fallbacks inside an isolated subagent to protect chat context.
---

# Studio Research: Multi-Platform Trend Scout & Reference Style Extractor

Protect the main conversation's context window! **Never** dump raw `yt-dlp` JSON, full transcripts, or multi-page scrape logs into the primary chat. Always execute scraping and frame inspection inside an **isolated subagent** (`invoke_subagent`) and persist compact `<500`-token Markdown artifacts.

## 3-Engine Research Stack (Automatic Capability Routing)

Before fetching, check which engines are installed on this machine and route cleanly:

| Priority | Engine | Best For | Check Command |
| :--- | :--- | :--- | :--- |
| **1** | **`last30days`** (`mvanhorn/last30days-skill`) | **30-day social pulse** across Reddit, X, YouTube, TikTok & HN — surfaces active controversies, hot takes, and fresh angles. | Check `~/.agents/skills/last30days` or project `.agents/skills/last30days` |
| **2** | **`agent-reach`** (`Panniantong/Agent-Reach`) | **Walled-garden reading & transcripts** (`agent-reach read <url>`, `agent-reach youtube ...`, `agent-reach reddit ...`) with uniform JSON output. | `command -v agent-reach` |
| **3** | **Local Zero-API Fallback** (`yt-dlp` + `browser`) | Always-available baseline: `scripts/yt_top10.py` for view-sorted YouTube Top 10 + Antigravity `browser` subagent (`Model: "flash"`) for TikTok. | Built into this skill |

> **Install hint (only if user wants to enable Engines 1 or 2):**
> - `last30days`: `npx skills add mvanhorn/last30days-skill`
> - `Agent-Reach` (install from GitHub release via `uv`, **never** from PyPI): `uv tool install https://github.com/Panniantong/Agent-Reach/archive/refs/tags/v1.6.0.zip && agent-reach setup`

---

## Mode A: Top-10 Niche Trend & 30-Day Pulse Research

When triggered (standalone or during `studio-new-video`):

1. **Confirm Scope:** Identify the target niche keyword(s), language/region (e.g., Malaysia BM / Global English), and platform(s) (YouTube, TikTok, Reddit/X).
2. **Run Research in an Isolated Subagent (`invoke_subagent`):**
   - **30-Day Cross-Platform Pulse (if `last30days` is installed):** Invoke the `last30days` skill/script on `<topic>` to capture what audiences are actively debating across Reddit, X, YouTube, and TikTok over the past 30 days.
   - **YouTube Top 10 by Views:** Run [yt_top10.py](./scripts/yt_top10.py) `--query "<keyword>" --pool 25 --top 10` (and if `agent-reach` is available, pull transcripts/subtitles of the top 2 outlier videos via `agent-reach read <url>` to analyze their exact opening 15-second hooks).
   - **TikTok Top Trends:** Use `agent-reach` (if configured) or invoke the `browser` subagent (`Model: "flash"`) to inspect top-viewed TikTok results for `<keyword>`. If TikTok shows a login wall or CAPTCHA, stop cleanly without bypassing it and note the block.
3. **Write Distilled Digest:**
   - Save `<workspace>/pillars/<pillar>/research/<YYYY-MM-DD>-<slug>-trends.md` (<500 tokens) structured as:
     - **Top 10 Snapshot Table** (Title/Hook, Views, Length, Angle)
     - **30-Day Hot Debates & Audience Pain Points** (from Reddit/X/comments)
     - **3 Winning Hook Formulas** spotted across outliers
     - **Visual & Motion Trends** (recurring B-roll, collage, or data-viz motifs)
   - Return a brief 4–5 bullet summary and clickable file link.

## Mode B: Reference Video Style Extractor (URL or Attached `.mp4`)

When the user provides a reference video URL or local `.mp4` to emulate rhythm/style:

1. **Extract Media & Keyframes in Subagent:**
   - If the reference is a URL on a platform supported by `agent-reach` (YouTube, Bilibili, Xiaohongshu, X), optionally read metadata/transcript via `agent-reach read <url>`.
   - Run [extract_style_frames.py](./scripts/extract_style_frames.py) `--input <url_or_path> --out-dir <scratch_dir>` to produce `hook-0_5s.jpg` and a `4x4` timestamped `contact-sheet-4x4.jpg`.
2. **Multimodal Style Distillation:**
   - Read the contact sheet and hook frame with `read_file` inside the subagent and extract **abstracted, reusable editing rules** (copy rhythm and visual logic, never plagiarize proprietary branding):
     - **Palette Archetype** (max 3 roles: Background, Primary Ink, High-Contrast Accent)
     - **Shot Change Cadence** (average seconds per cut, A-roll vs. B-roll ratio)
     - **Sentence-to-Visual Mapping** (what triggers a chart, halftone collage, fisheye zoom, or text slam)
     - **Caption & Safe-Zone Placement** (vertical position, words per line, highlight style)
     - **Typography & SFX Rhythm** (font weight contrast, tactile sound hit types)
3. **Save to Portable Career Vault:**
   - Write `~/.creator-passport/style-cards/<reference-slug>.md` (<500 tokens, zero current employer IP) so this reference card travels with the creator forever.
   - Link the created style card in chat.
