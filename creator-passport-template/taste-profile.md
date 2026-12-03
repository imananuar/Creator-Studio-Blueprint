# Personal Creator Taste Profile

> **Portability Notice:** This file belongs exclusively to the creator (`~/.creator-passport/taste-profile.md`). Never write company-specific names, proprietary disclaimers, or employer palettes here. Company rules belong in each channel's `<workspace>/GEMINI.md`.

## 1. Pacing & Story Rhythm
- **Hook Window (0.0s – 1.5s):** Open immediately on a visual pattern interrupt + spoken thesis. Never start with dead air, throat clearing, or generic greetings.
- **A/B-Roll Alternation:** Alternate between clean talking-head A-roll and B-roll / motion graphics every **2.0s – 3.5s** for vertical short-form (`9:16`), and every **4.0s – 7.0s** for horizontal long-form (`16:9`). Avoid more than 2 consecutive shots of the same visual type.
- **Keyword-Locked Cuts:** Trigger cuts, text slams, miniatures, and SFX on the **exact spoken keyword** millisecond (from `timeline.json`), never arbitrarily at sentence boundaries.
- **Jump-Cut Tightness:** Trim inter-sentence breath/pauses longer than `180ms` unless held intentionally for dramatic emphasis.

## 2. Audio & Sound Design
- **Loudness Target:** Master final deliverables to **`-14 LUFS`** (`-1 dBTP` true peak).
- **BGM Ducking:** Keep BGM subtle (`-16 dB` to `-18 dB` relative under active speech; lift gently to `-9 dB` during B-roll beats without dialogue).
- **SFX Discipline:** Layer crisp, tactile sound design (paper rustle, subtle tick, soft whoosh, camera shutter) synced to visual motion entrances—never drown out vocal clarity.

## 3. Typography & Safe Zones
- **Vertical (`9:16`) Safe Zones:**
  - Keep captions around `position: 0.70 – 0.74` (above TikTok/Reels/Shorts bottom caption & description UI).
  - Keep right `15%` width clear of text/badges in the lower half (platform like/comment/share buttons).
  - Never cover eyes or mouth on A-roll; place lower-third stickers/miniatures at chest level or corner safe zones.
- **Caption Readability:** High-contrast word-by-word active highlight (`highlight: true`), short punchy 2–4 word phrases.

## 4. Motion Physics & Visual Craft (Opus)
- **Easing:** Prefer snappy organic spring/overshoot curves (`cubic-bezier(0.22, 1, 0.36, 1)` or GSAP `back.out(1.4)` / `expo.out`) over robotic linear tweens.
- **Texture & Depth:** Add subtle tactile grain/grid/halftone depth (Vox / editorial feel) rather than flat HTML boxes.
- **Palette Harmonization for Personal Assets:** When personal miniatures or creator icons appear in a co-branded company video, harmonize border strokes, drop shadows, and badge backdrops using `--brand-secondary` / `--brand-primary` tokens so personal assets blend natively with the company's palette.

## 5. Learned Preferences Log (`studio-learn`)
<!-- New personal craft preferences extracted from manual Editroom tweaks are appended below -->
