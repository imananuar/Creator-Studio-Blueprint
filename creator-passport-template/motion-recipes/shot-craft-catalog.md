# Shot Craft & Motion Choreography Catalog

> **Portability Notice:** Parameterized motion vocabulary for `studio-motion` (Opus). Driven exclusively by `--brand-*` CSS variables so every shot adopts the active company/channel palette automatically. Synthesizes proven patterns from `video-shotcraft`, `gbro-collage-broll`, and `vibe-motion/skills`.

## 1. Curated Shot Recipe Cards

| Recipe ID | Visual Archetype | Best Trigger Sentence | Duration | Primary SFX Cue |
| :--- | :--- | :--- | :---: | :--- |
| `vox-bar-compare` | Paper grid + animated racing bars + highlighter kicker | Numeric comparison (range, battery, benchmark, price) | 2.5–3.5s | `dry paper slide` + `mechanical switch click` |
| `halftone-collage-broll` | Editorial newspaper halftone cutouts + torn-paper assembly | Abstract thesis, hot take, or 5-second visual metaphor | 3.0–5.0s | `single page turn` + `short soft whoosh` |
| `fisheye-highlighter` | Screen-photo perspective zoom + glowing `--brand-secondary` highlight sweep | Quoting an article, spec sheet, or pricing page | 2.0–3.5s | `camera shutter` + `marker highlight swipe` |
| `miniature-pop-badge` | Transparent alpha `.mov` overlay with harmonized personal miniature + pill callout | Reaction beat, punchline, or caveat over A-roll | 1.5–2.5s | `subtle pop` |
| `ruler-progress` | Precision sliding measurement ruler / spec gauge with rolling counter | Speed, weight, charging time, or milestone progress | 2.0–3.0s | `fine ratchet tick` |
| `split-showdown` | Hard diagonal or 50/50 split screen comparing Subject A vs. Subject B | "Versus" comparison or Before/After reveal | 2.5–3.5s | `short soft whoosh` |
| `z-plane-cards` | Tier 2 Three.js 2.5D floating UI cards with subtle parallax camera push | Feature list (3–4 bullet points) or app walkthrough | 3.0–4.5s | `soft air whoosh` |
| `chapter-slam` | Full-bleed `--brand-primary` card with oversized kinetic typography + accent bar | Section transition / chapter break | 1.0–1.5s | `tight low thump` |

## 2. Animation Craft Principles (Disney-Inspired Motion Rules)
Apply these principles to every GSAP / Three.js timeline so motion feels organic rather than stiff:
1. **Staging (1 Focal Point):** Never animate 4 unrelated elements at equal visual weight. Establish a clear primary hero (headline or data bar) and keep secondary metadata 40–60% quieter.
2. **Anticipation & Overshoot:** Give hero entrances a snappy deceleration with slight physical settle (`back.out(1.35)` or `expo.out`), and stagger child elements by `40–80ms` (`stagger: 0.06`).
3. **Follow-Through & Secondary Motion:** Keep backgrounds alive with subtle `2–3%` slow camera drift or micro paper-grain shift so no frame feels frozen dead.
4. **Hold for Readability:** Every text element must remain completely legible for at least `0.8s` + `0.25s` per word before exit.

## 3. Mandatory Aesthetic Self-QA Checklist (20% / 50% / 85% Keyframes)
- [ ] **Zero Text Overflow:** No clipped descenders, awkward 1-word orphan wraps, or elements touching frame edges (minimum `7%` outer padding).
- [ ] **Mobile Legibility:** Minimum effective font size `>= 36px` on `1080x1920` vertical canvas; contrast ratio `>= 4.5:1`.
- [ ] **Safe-Zone Compliance:** On `9:16`, keep critical text above bottom `22%` and clear of lower-right `15%` platform buttons.
- [ ] **Alpha Integrity (`alpha_overlay`):** Confirm `background: transparent` and `yuva444p10le` ProRes 4444 output—zero dark matte halos.
