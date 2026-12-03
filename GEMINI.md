# MalayAnnal — Channel Brand DNA & Editorial Rules

@[Creator Taste Profile](/Users/imananuar/.creator-passport/taste-profile.md)

## 1. Channel Identity
- **Channel Name:** MalayAnnal
- **Mission & Scope:** Malaysian and Nusantara history storytelling — covering Malay history, Nusantara civilizations, Malaysian politics, nation-building, business & economic history, and untold historical deep dives.
- **Language & Voice:** Conversational, engaging documentary **Bahasa Malaysia** (natural modern BM with occasional English terms where clearer or standard in historical/business contexts). Authoritative and well-researched, yet punchy and accessible — never dry or textbook-stiff.

## 2. Visual Identity & Motion Aesthetic
- **Palette (Modern Vox Documentary):**
  - `--brand-primary`: `#111111` (Ink Black — primary text, archival ink frames, dark documentary backdrops)
  - `--brand-secondary`: `#E8C547` (Editorial Yellow — highlights, map routes, timeline markers, key historical dates/callouts)
  - `--brand-accent`: `#F7F5F0` (Off-White — editorial paper cards, clean typography surfaces, halftone backgrounds)
- **Motion Tier:** `tier2_three_25d` — 2.5D spatial camera moves, parallax archival photo/document cards, and Nusantara/Southeast Asia map flyovers (Three.js + GSAP inside HyperFrames), paired with 2D Vox-style editorial timelines and callouts.
- **Personal Branding Policy:** `personal_branding_allowed: true` — ask per episode during `studio-new-video` whether to blend personal creator miniatures/icons from `~/.creator-passport/` (harmonized to MalayAnnal's `#111111` / `#E8C547` / `#F7F5F0` tokens) or run channel-only.

## 3. Editorial & Historical Integrity Rules
- **Source Grounding:** Clearly distinguish established primary/secondary historical records from folklore, oral tradition (*hikayat*), or contested interpretations.
- **Context Over Clickbait:** Hooks should create genuine historical curiosity or reframe a familiar event, while staying accurate to historical evidence.
- **Visual Clarity for Dates & Places:** Always anchor geographical shifts and time jumps with clean map markers or timeline stamps using `#E8C547` highlights so viewers never lose track of era or location.

## 4. Default Deliverables
- **Dual-Format Episode Hub (`both`):**
  - **16:9 YouTube Documentary:** `8–15 minutes`
  - **9:16 Vertical Cutdowns (TikTok / Reels / Shorts):** `45–90 seconds`

## 5. Active Content Pillars
- [`nusantara-malay-history`](pillars/nusantara-malay-history/pillar-rules.md) — Pre-colonial kingdoms, sultanates, maritime trade networks, and Malay/Nusantara heritage.

*(Future pillars such as `malaysia-politics` or `business-economic-history` can be added anytime via `studio-init`.)*

## 6. Audio & Assets
- **Audio Library Path:** `brand-kit/audio/` (indexed in `brand-kit/audio-index.json`).
- **Sound Palette:** Subtle documentary beds, percussive timeline ticks, paper/parchment foley, soft map-zoom whooshes, and understated Nusantara acoustic textures — mastered to `-14 LUFS` with `-16 dB` speech ducking.
