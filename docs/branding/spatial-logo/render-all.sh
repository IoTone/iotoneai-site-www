#!/bin/bash
# Re-render the nine spatial IoTone Japan marks (Concept B in 3D) and the
# V3 "Lattice" derivatives the apps ship. See README.md in this directory.
#
#   docs/branding/spatial-logo/render-all.sh            # all nine
#   docs/branding/spatial-logo/render-all.sh 3          # just V3 (+ lattice/)
#
# Needs: Blender 5.0+ (BLENDER=/path/to/blender to override), ffmpeg,
# img2webp + cwebp (brew install webp). Frames go to a temp dir, never the repo.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="$(cd "$HERE/../../.." && pwd)/static/images/design2026/spatial"
BLENDER="${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}"
for tool in "$BLENDER" ffmpeg img2webp cwebp; do
  command -v "$tool" >/dev/null 2>&1 || [ -x "$tool" ] || { echo "render-all: missing $tool" >&2; exit 1; }
done
WORK="$(mktemp -d "${TMPDIR:-/tmp}/iotone-spatial.XXXXXX")"
trap 'rm -rf "$WORK"' EXIT
mkdir -p "$OUT/lattice"

# Glow is a screen-blended blur done in RGB (gbrp). Done in YUV it tints the
# whole frame purple.
GLOW="[0:v]format=gbrp,split[a][b];[b]gblur=sigma=10[g];[a][g]blend=all_mode=screen:all_opacity=0.55"

VARIANTS="${*:-1 2 3 4 5 6 7 8 9}"
for v in $VARIANTS; do
  mkdir -p "$WORK/v$v"
  # CPU on purpose: Cycles' Metal kernel compile hung on macOS 27 (2026-12-08).
  if ! IOT_CPU=1 "$BLENDER" -b -P "$HERE/iotone3d.py" -- "$v" "$WORK/v$v" 72 540 48 > "$WORK/v$v.log" 2>&1; then
    echo "render-all: V$v render failed, log follows" >&2; tail -20 "$WORK/v$v.log" >&2; exit 1
  fi
  ffmpeg -v error -y -framerate 24 -i "$WORK/v$v/f%04d.png" -filter_complex "$GLOW,format=yuv420p" \
    -c:v libx264 -crf 21 -preset slow -movflags +faststart -an "$OUT/v$v.mp4"
  ffmpeg -v error -y -i "$WORK/v$v/f0010.png" -filter_complex "$GLOW" -q:v 3 "$OUT/v$v.jpg"
  echo "V$v -> $OUT/v$v.mp4"
done

case " $VARIANTS " in *" 3 "*)
  L="$OUT/lattice"; mkdir -p "$WORK/g" "$WORK/s"
  ffmpeg -v error -y -framerate 24 -i "$WORK/v3/f%04d.png" -filter_complex "$GLOW,format=rgb24" "$WORK/g/g%04d.png"
  ffmpeg -v error -y -i "$WORK/g/g%04d.png" -vf scale=360:360:flags=lanczos "$WORK/s/s%04d.png"
  img2webp -loop 0 -lossy -q 72 -m 6 -d 42 "$WORK"/s/s*.png -o "$L/iotone_lattice.webp" >/dev/null
  cwebp -quiet -q 85 "$WORK/s/s0001.png" -o "$L/iotone_lattice_still.webp"
  ffmpeg -v error -y -framerate 24 -i "$WORK/g/g%04d.png" -c:v libvpx-vp9 -b:v 0 -crf 34 -row-mt 1 \
    -pix_fmt yuv420p -an "$L/iotone-lattice.webm"
  cp "$OUT/v3.mp4" "$L/iotone-lattice.mp4"; cp "$OUT/v3.jpg" "$L/iotone-lattice.jpg"
  echo "lattice derivatives -> $L (copy them into the apps; see README.md)"
esac
