#!/usr/bin/env bash
set -euo pipefail

# Creator Studio Just-In-Time Environment Checker
# Usage: check_env.sh [--tier tier1_vox_gsap|tier2_three_25d|tier3_blender_3d|minimal_clean]

TIER="tier1_vox_gsap"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --tier) TIER="$2"; shift 2 ;;
    *) shift ;;
  esac
done

echo "=== Creator Studio Environment Check (Tier: ${TIER}) ==="

for cmd in git node npm python3 ffmpeg ffprobe; do
  if command -v "$cmd" >/dev/null 2>&1; then
    echo "[OK] $cmd: $(command -v "$cmd")"
  else
    echo "[MISSING] $cmd (install via: brew install $cmd)"
  fi
done

if command -v yt-dlp >/dev/null 2>&1 || [[ -x ".venv/bin/yt-dlp" ]]; then
  echo "[OK] yt-dlp available"
else
  echo "[MISSING] yt-dlp (install in .venv: .venv/bin/pip install yt-dlp)"
fi

if [[ -x ".venv/bin/python" ]] && .venv/bin/python -c "import faster_whisper" >/dev/null 2>&1; then
  echo "[OK] faster-whisper (.venv)"
else
  echo "[MISSING] faster-whisper in project .venv (run: python3 -m venv .venv && .venv/bin/pip install faster-whisper yt-dlp)"
fi

if [[ -d "/Applications/Editroom.app" ]]; then
  echo "[OK] Editroom.app installed (/Applications/Editroom.app)"
else
  echo "[MISSING] /Applications/Editroom.app"
fi

echo "--- Optional Research & Motion Power-Ups ---"
if [[ -d "$HOME/.agents/skills/last30days" || -d ".agents/skills/last30days" ]]; then
  echo "[OK] last30days skill installed (30-day multi-platform pulse)"
else
  echo "[OPTIONAL] last30days not installed (enable: npx skills add mvanhorn/last30days-skill)"
fi

if command -v agent-reach >/dev/null 2>&1; then
  echo "[OK] agent-reach CLI available (walled-garden URL reader)"
else
  echo "[OPTIONAL] agent-reach not installed (enable via uv, NOT PyPI: uv tool install https://github.com/Panniantong/Agent-Reach/archive/refs/tags/v1.6.0.zip && agent-reach setup)"
fi

if [[ "$TIER" == "tier1_vox_gsap" || "$TIER" == "tier2_three_25d" ]]; then
  if [[ -f "package.json" ]] && grep -q "gsap" package.json 2>/dev/null; then
    echo "[OK] GSAP configured in project package.json"
  else
    echo "[INFO] Project motion packages not yet initialized in ./package.json (install hyperframes + gsap locally)"
  fi
fi

if [[ "$TIER" == "tier2_three_25d" ]]; then
  if [[ -f "package.json" ]] && grep -q "three" package.json 2>/dev/null; then
    echo "[OK] Three.js configured in project package.json"
  else
    echo "[INFO] Three.js not yet in ./package.json (run: npm install three)"
  fi
fi

if [[ "$TIER" == "tier3_blender_3d" ]]; then
  if [[ -x "/Applications/Blender.app/Contents/MacOS/Blender" ]]; then
    echo "[OK] Blender CLI available"
  else
    echo "[MISSING] /Applications/Blender.app (install via: brew install --cask blender)"
  fi
  if [[ -d "brand-kit/models-3d" ]] && [[ -n "$(ls -A brand-kit/models-3d 2>/dev/null || true)" ]]; then
    echo "[OK] Local 3D models found in brand-kit/models-3d/"
  else
    echo "[ACTION_NEEDED] No 3D .glb/.blend assets found in brand-kit/models-3d/. Guide user to connect Sketchfab/PolyHaven or drop 3D product models."
  fi
fi
