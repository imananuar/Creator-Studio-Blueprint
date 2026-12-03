---
name: studio-research
description: >-
  Research top-performing YouTube and TikTok videos in a niche or extract
  reusable editing style rules from reference video URLs and local MP4 files.
  Use when scouting Top 10 most-viewed trends, analyzing competitor hooks, or
  saving a reference video's pacing, palette, and motion style as context.
---

# Studio Research: Zero-API Trend Scout & Reference Style Extractor

Protect the main conversation's context window! **Never** dump raw `yt-dlp` JSON, full transcripts, or multi-page scrape logs into the primary chat. Always execute scraping and frame inspection inside an **isolated subagent** (`invoke_subagent`) and persist compact `<500`-token Markdown artifacts.

## Mode A: Top-10 Niche Trend Research (YouTube + TikTok)

When triggered (standalone or during `studio-new-video`):

1. **Confirm Scope:** Identify the target niche keyword(s), language/region (e.g., Malaysia BM / Global English), and platform(s) (YouTube, TikTok, or both).
2. **YouTube Top 10 (Local `yt-dlp` — Zero API Key):**
   - Delegate to a `self` subagent (or run [yt_top10.py](./scripts/yt_top10.py) inside the subagent) to query `ytsearch25:<keyword>` via `yt-dlp --dump-json --flat-playlist` (plus metadata fetch on top candidates), sort by `view_count`, and extract top 10 titles, view counts, durations, upload dates, channel names, and opening 30s subtitles if available.
3. **TikTok Top Trends (Built-in Browser Subagent):**
   - Invoke the `browser` subagent (`Model: "flash"`) to search TikTok for `<keyword>`, inspect top-viewed/liked results visible on the page, and return titles/captions, view counts, visual hook descriptions, and audio/editing trends. (If TikTok prompts a login/CAPTCHA block, report cleanly without attempting to bypass it, and rely on YouTube Shorts + `search_web` fallback.)
4. **Write Distilled Digest:**
   - Save `<workspace>/pillars/<pillar>/research/<YYYY-MM-DD>-<slug>-trends.md` (<500 tokens) structured as:
     - **Top 10 Snapshot Table** (Title/Hook, Views, Length, Angle)
     - **3 Winning Hook Formulas** spotted across outliers
     - **Visual & Motion Trends** (what graphics/B-roll keep appearing)
     - **Content Gaps** (what viewers ask in comments or what competitors missed)
   - Return a brief 4–5 bullet summary and link the file.

## Mode B: Reference Video Style Extractor (URL or Attached `.mp4`)

When the user provides a reference video URL or local `.mp4` to emulate rhythm/style:

1. **Extract Media & Keyframes in Subagent:**
   - Run [extract_style_frames.py](./scripts/extract_style_frames.py) `--input <url_or_path> --out-dir <scratch_dir>`:
     - Downloads video via `yt-dlp` (if URL) at 720p max to save bandwidth/RAM.
     - Runs `faster-whisper` (if `.venv` available) or FFmpeg audio analysis for speech cadence.
     - Extracts scene-change frames + a `4x4` timestamped contact sheet (`contact-sheet.jpg`) + first `3.0s` hook frames.
2. **Multimodal Style Distillation:**
   - Read the contact sheet and hook frames with `read_file` inside the subagent and extract **abstracted, reusable editing rules** (copy rhythm and logic, never plagiarize exact proprietary visuals):
     - **Palette Archetype** (max 3 roles: Background, Primary Ink, High-Contrast Accent)
     - **Shot Change Cadence** (average seconds per cut, A-roll vs. B-roll ratio)
     - **Sentence-to-Visual Mapping** (what triggers a chart, cutout, split-screen, or text slam)
     - **Caption & Safe-Zone Placement** (vertical position, words per line, highlight style)
     - **Typography & SFX Rhythm** (font weight contrast, sound hit types)
3. **Save to Portable Career Vault:**
   - Write `~/.creator-passport/style-cards/<reference-slug>.md` (<500 tokens, zero current employer IP) so this reference card travels with the creator forever.
   - Link the created style card in chat.
