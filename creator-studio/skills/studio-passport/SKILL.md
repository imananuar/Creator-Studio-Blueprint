---
name: studio-passport
description: >-
  Manage, audit, import, and export the user's portable Personal Creator Passport
  (~/.creator-passport/) and Self-Bootstrapping Creator Kit. Use when adding
  personal miniatures/icons/SFX, checking that no company IP leaked into
  personal configs, or exporting/syncing the studio setup for a new company or Mac.
---

# Studio Passport: Portable Creator Identity & Kit Exporter

Maintain strict ownership separation so the user's personal creative craft, miniatures, icons, motion recipes, and style cards travel effortlessly across companies and machines with **zero employer IP leakage**.

## Supported Operations

### 1. Inventory & Asset Registration (`inventory` / `add asset`)
- Inspect `~/.creator-passport/` and update `passport-manifest.json` (`personal_assets_inventory`) whenever the user drops new files into:
  - `personal-assets/miniatures/` (chibi poses, PNG/SVG/WebP/GLB)
  - `personal-assets/icons/` (creator badges, stamps, watermarks)
  - `personal-assets/cutouts/` (segmented/halftone creator reaction cutouts)
  - `personal-assets/signature-sfx/` (personal signature sound hits)
- Name assets descriptively by emotion/purpose (e.g., `miniature-shocked.png`, `miniature-pointing-right.png`, `icon-verified-stamp.svg`) so Carbon and Opus can select the right pose semantically.

### 2. Company IP Cleanliness Audit (`audit`)
Before exporting or pushing `~/.creator-passport/` to personal Git:
1. Run [ip_audit.py](./scripts/ip_audit.py) `--passport ~/.creator-passport` (and optionally `--workspace <current_workspace>` if open).
2. The script scans `taste-profile.md`, `motion-recipes/`, and `style-cards/` for:
   - Employer/channel brand names, handles, or domain URLs from `channel-config.json`.
   - Hardcoded company logo paths outside `~/.creator-passport/`.
   - Non-parameterized hex colours where `--brand-*` CSS variables should be used.
3. Report any flagged lines to the user and sanitize/abstract them into generic craft rules before exporting.

### 3. Self-Bootstrapping Creator Kit Export (`export`)
When the user says *"Export my Creator Kit"* or *"Pack my config for a new laptop/company"*:
1. Run Step 2 (`ip_audit.py`) first; block export until clean.
2. Run [export_creator_kit.py](./scripts/export_creator_kit.py) `--output <destination_dir>`.
3. This builds `creator-kit-<YYYYMMDD>.zip` containing:
   - `creator-studio/` — Full copy of `~/.gemini/config/plugins/creator-studio/` (all 8 skills + schemas + Editroom MCP template).
   - `creator-passport/` — Full IP-verified copy of `~/.creator-passport/` (taste profile, miniatures, icons, motion recipes, style cards).
   - `bootstrap.sh` — One-command installer for a brand-new Mac that installs `creator-studio` into `~/.gemini/config/plugins/creator-studio/`, restores `~/.creator-passport/`, and checks Editroom MCP configuration.
4. Give the user the clickable `file://` link to the exported `.zip` and remind them that on any new Mac they can either run `./bootstrap.sh` or attach the zip in Antigravity and say *"Initialize project — I have my config ready."*
