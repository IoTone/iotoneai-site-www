# IoTone Japan Instagram kit

Everything here is made by `make-instagram.sh` from the brand sources in this
repo: the Concept B SVGs in `static/images/design2026/` and the Blender
spatial marks in `docs/branding/spatial-logo/`. Palette: cyan `#00F0FF` on
ink `#0A0A0F`. Wordmark fonts: Orbitron and Inter (SIL OFL), fetched at build time.

## logos/

| File | Size | Use |
|---|---|---|
| `profile-1080.png` | 1080 × 1080 | Profile picture. The icon is inset so its corners survive the circle crop |
| `post-icon-1080.png` | 1080 × 1080 | Square post, icon only |
| `post-primary-1080.png` | 1080 × 1080 | Square post, horizontal lockup |
| `post-white-1080.png` | 1080 × 1080 | Same, monochrome white |
| `post-stacked-1080x1350.png` | 1080 × 1350 | Portrait (4:5) post, stacked lockup with tagline |
| `story-stacked-1080x1920.png` | 1080 × 1920 | Story background |

## spatial/ (not in git)

The nine spatial marks at 1080 × 1080. Each has an MP4 (H.264, 24 fps, 9 s,
the 3 s seamless loop played three times, no audio) for a feed post or Reel,
and a PNG still. V3 Lattice is the adopted mark.

`v1-neon`, `v2-strata`, `v3-lattice`, `v4-glass`, `v5-gimbal`, `v6-voxel`,
`v7-chrome`, `v8-hologram`, `v9-orbit`

## reel/ (not in git)

- `lattice-reel-1080x1920.mp4`: 9:16 Reel or Story, 18 s. The Lattice loop
  sits in the upper part of the frame, with the IOTONE / JAPAN / UNIFIED HUMAN
  INTELLIGENCE wordmark below it, clear of Instagram's caption and button area.
- `lattice-reel-cover-1080x1920.png`: a cover frame for the Reel.

## Recreate

Only the script, this README and `logos/` are committed. `spatial/` and `reel/`
are large renders (about 52 MB): run the script to make them.


```sh
docs/branding/instagram/make-instagram.sh            # everything, about 70 min on an M5 Pro (V5 alone ~25)
docs/branding/instagram/make-instagram.sh logos      # logo PNGs only, seconds
docs/branding/instagram/make-instagram.sh spatial 3  # one mark
docs/branding/instagram/make-instagram.sh reel       # Reel, from spatial/v3-lattice-1080.mp4
```

You need Google Chrome, Blender 5.0+, ffmpeg and curl. Chrome renders the
logos, because rsvg on macOS ignores local font files and falls back to Helvetica.
