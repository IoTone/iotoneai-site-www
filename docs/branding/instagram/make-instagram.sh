#!/bin/bash
# Instagram kit for IoTone Japan: Concept B logos as PNGs, the nine spatial
# marks re-rendered at 1080 x 1080, and a 9:16 Reel/Story of V3 Lattice.
# See README.md in this directory.
#
#   docs/branding/instagram/make-instagram.sh            # everything
#   docs/branding/instagram/make-instagram.sh logos      # logo PNGs only (seconds)
#   docs/branding/instagram/make-instagram.sh spatial 3  # re-render some marks (V3 ~ 5-10 min)
#   docs/branding/instagram/make-instagram.sh reel       # Reel from an existing V3 render
#
# Needs: Google Chrome (CHROME=... to override), Blender 5.0+ (BLENDER=...),
# ffmpeg, curl. Fonts (Orbitron, Inter; SIL OFL) are fetched into a temp dir.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
SVG="$ROOT/static/images/design2026"
SPATIAL_PY="$ROOT/docs/branding/spatial-logo/iotone3d.py"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
BLENDER="${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}"
STAGE="${1:-all}"; shift || true
VARIANTS="${*:-3 1 2 4 5 6 7 8 9}"
NAMES=(x neon strata lattice glass gimbal voxel chrome hologram orbit)

need() { for t in "$@"; do command -v "$t" >/dev/null 2>&1 || [ -x "$t" ] || { echo "make-instagram: missing $t" >&2; exit 1; }; done; }
WORK="$(mktemp -d "${TMPDIR:-/tmp}/iotone-ig.XXXXXX")"
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$HERE/logos" "$HERE/spatial" "$HERE/reel"

fonts() {
  [ -f "$WORK/fonts/Orbitron.ttf" ] && return
  mkdir -p "$WORK/fonts"
  curl -sfL -o "$WORK/fonts/Orbitron.ttf" "https://github.com/google/fonts/raw/main/ofl/orbitron/Orbitron%5Bwght%5D.ttf"
  curl -sfL -o "$WORK/fonts/Inter.ttf" "https://github.com/google/fonts/raw/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf"
}

# shot <out.png> <width> <height> <html body>: render HTML on ink with the brand fonts.
shot() {
  local out="$1" w="$2" h="$3" body="$4" page="$WORK/page-$RANDOM.html"
  cat > "$page" <<EOF
<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:Orbitron;src:url("fonts/Orbitron.ttf")}
@font-face{font-family:Inter;src:url("fonts/Inter.ttf")}
html,body{margin:0;width:${w}px;height:${h}px;background:${BG:-#0A0A0F};overflow:hidden}
body{display:flex;flex-direction:column;align-items:center;justify-content:center}
.t{font-family:Orbitron;font-weight:700;color:#F0F0F5;text-align:center}
</style><body>$body</body>
EOF
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --user-data-dir="$WORK/chrome" --allow-file-access-from-files --virtual-time-budget=4000 \
    --window-size="$w,$h" --screenshot="$out" "file://$page" >/dev/null 2>&1
  [ -s "$out" ] || { echo "make-instagram: Chrome did not write $out" >&2; exit 1; }
  echo "  $out"
}
# svg <file> <width> [viewBox]: the logo inline, scaled to <width> px.
# The wide lockups are drawn on 800 x 200 but end at x 620; a viewBox of
# "0 0 650 200" gives them even margins.
svg() {
  local out; out="$(sed -E '1s/(<svg[^>]*) width="[0-9]+" height="[0-9]+"/\1/' "$SVG/$1" | sed -E "1s/<svg /<svg style=\"width:$2px;display:block\" /")"
  [ -n "${3:-}" ] && out="$(printf '%s' "$out" | sed -E "1s/viewBox=\"[^\"]*\"/viewBox=\"$3\"/")"
  printf '%s' "$out"
}

logos() {
  need "$CHROME" curl; fonts; echo "logos ->"
  shot "$HERE/logos/profile-1080.png"           1080 1080 "$(svg concept-b-icon.svg 760)"
  shot "$HERE/logos/post-icon-1080.png"         1080 1080 "$(svg concept-b-icon.svg 1080)"
  shot "$HERE/logos/post-primary-1080.png"      1080 1080 "$(svg concept-b-primary.svg 1000 "0 0 650 200")"
  shot "$HERE/logos/post-white-1080.png"        1080 1080 "$(svg concept-b-white.svg 1000 "0 0 650 200")"
  shot "$HERE/logos/post-stacked-1080x1350.png" 1080 1350 "$(svg concept-b-stacked.svg 1000)"
  shot "$HERE/logos/story-stacked-1080x1920.png" 1080 1920 "$(svg concept-b-stacked.svg 1000)"
}

# Same neon glow as the site renders, with the blur doubled for 1080 px.
GLOW="format=gbrp,split[a][b];[b]gblur=sigma=20[g];[a][g]blend=all_mode=screen:all_opacity=0.55"

spatial() {
  need "$BLENDER" ffmpeg
  for v in $VARIANTS; do
    local n="v$v-${NAMES[$v]}" f="$WORK/v$v"; mkdir -p "$f"
    echo "V$v ${NAMES[$v]}: rendering 72 frames at 1080 (started $(date +%H:%M))"
    # CPU on purpose: Cycles' Metal kernel compile hung on macOS 27 (2026-12-08).
    if ! IOT_CPU=1 "$BLENDER" -b -P "$SPATIAL_PY" -- "$v" "$f" 72 1080 48 > "$f.log" 2>&1; then
      echo "make-instagram: V$v render failed, log follows" >&2; tail -20 "$f.log" >&2; exit 1
    fi
    # Feed video: the 3 s loop played three times (9 s); Instagram loops it again.
    ffmpeg -v error -y -stream_loop 2 -framerate 24 -i "$f/f%04d.png" -filter_complex "[0:v]$GLOW,format=yuv420p" \
      -c:v libx264 -profile:v high -crf 18 -preset slow -movflags +faststart -an "$HERE/spatial/$n-1080.mp4"
    ffmpeg -v error -y -i "$f/f0010.png" -filter_complex "[0:v]$GLOW,format=rgb24" "$HERE/spatial/$n-1080.png"
    rm -rf "$f"
    echo "  $HERE/spatial/$n-1080.mp4 (+ .png)"
  done
}

reel() {
  need "$CHROME" ffmpeg curl; fonts
  local src="$HERE/spatial/v3-lattice-1080.mp4"
  [ -f "$src" ] || { echo "make-instagram: render V3 first (spatial 3)" >&2; exit 1; }
  echo "reel ->"
  # The glow lifts the render's background a little above the ink, so sample
  # it from the video and use it for the whole frame: no visible square.
  local bg; bg="#$(ffmpeg -v error -i "$src" -vf crop=20:20:5:5,scale=1:1 -frames:v 1 -f rawvideo -pix_fmt rgb24 - | xxd -p)"
  # Background: ink with the wordmark below where the mark will sit (y 260..1340).
  BG="$bg" shot "$WORK/reel-bg.png" 1080 1920 '<div style="height:1340px"></div>
<div class="t" style="font-size:118px;letter-spacing:.12em;margin-left:.12em">IOTONE</div>
<div class="t" style="font-size:44px;font-weight:400;color:#8B8B99;letter-spacing:.5em;margin:22px 0 0 .5em">JAPAN</div>
<div style="font-family:Inter;font-size:28px;color:#4A8B99;letter-spacing:.15em;margin-top:44px">UNIFIED HUMAN INTELLIGENCE</div>
<div style="flex:1"></div>'
  # 9 s source looped once more = 18 s; Reels under 90 s loop on their own.
  ffmpeg -v error -y -loop 1 -framerate 24 -i "$WORK/reel-bg.png" -stream_loop 1 -i "$src" \
    -filter_complex "[0:v][1:v]overlay=0:260:shortest=1,format=yuv420p" \
    -c:v libx264 -profile:v high -crf 18 -preset slow -movflags +faststart -an "$HERE/reel/lattice-reel-1080x1920.mp4"
  ffmpeg -v error -y -ss 0.4 -i "$HERE/reel/lattice-reel-1080x1920.mp4" -frames:v 1 "$HERE/reel/lattice-reel-cover-1080x1920.png"
  echo "  $HERE/reel/lattice-reel-1080x1920.mp4 (+ cover .png)"
}

case "$STAGE" in
  logos) logos ;;
  spatial) spatial ;;
  reel) reel ;;
  all) logos; spatial; case " $VARIANTS " in *" 3 "*) reel ;; esac ;;
  *) echo "usage: $0 [all|logos|spatial|reel] [variants...]" >&2; exit 2 ;;
esac
