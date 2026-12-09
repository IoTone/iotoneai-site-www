# IoTone Japan spatial marks (Concept B in 3D)

Nine turntable studies of the Concept B "IO" circuit glyph
(`static/images/design2026/concept-b-icon.svg`) re-imagined as spatial objects,
made in Blender on 2026-12-08. Every variant keeps the same parts: the I with
its three nodes, the square O with a node at each corner, the dashed link and
the framed grid. Every variant also keeps the palette: cyan `#00F0FF` on ink
`#0A0A0F`, frame `#2A2D3A`.

**V3 Lattice is the adopted mark.** It is the IoTone Japan screen in the
RobotARme apps: the contributor phone app, the Android XR headset app and the
WebXR app.

| V | Name | Idea | Motion |
|---|------|------|--------|
| 1 | Neon ネオン | Logo drawn in emissive tubes, frame and grid faint | 1 turn |
| 2 | Strata 層 | Grid, I and O on separate depth planes; the link bridges them | 1 turn, parallax |
| 3 | **Lattice 格子** | Frame becomes a steel cube; glyph extruded inside | 1 turn + ±20° tilt |
| 4 | Glass 玻璃 | Glyph inside a clear glass slab over a floor of light lines | 1 turn |
| 5 | Gimbal ジンバル | Three nested frames on three axes; glyph counter-turns | 1 : 1 : 2 turns |
| 6 | Voxel ボクセル | Glyph raised as blocks on its own 20 × 20 grid | 1 turn |
| 7 | Chrome クローム | Polished bars, lit cyan nodes, dark mirror floor | 1 turn |
| 8 | Hologram ホログラム | Point cloud with a sweeping scan plane | 1 turn + 1 scan |
| 9 | Orbit 軌道 | The I is an axis; the O orbits it and spins twice | 1 orbit |

All loops are seamless: 72 frames at 24 fps (3 s), 540 × 540. All motion is a
Blender driver of `frame` with a whole number of cycles per loop.

## Files

- `iotone3d.py`: the Blender scene builder. It builds one variant per run.
- `render-all.sh`: renders the variants and encodes them with the neon glow.
  It writes into `static/images/design2026/spatial/`.
- `gallery.html`: the 3 × 3 review panel. Open it in a browser straight from
  this directory.
- `static/images/design2026/spatial/v1..v9.mp4` / `.jpg`: the loops and their posters.
- `static/images/design2026/spatial/lattice/`: the V3 derivatives the apps ship:
  - `iotone_lattice.webp`: animated, 360 px. Used by the phone app and the headset app.
  - `iotone_lattice_still.webp`: the front-on still, for reduced motion.
  - `iotone-lattice.webm` / `.mp4` / `.jpg`: the WebXR splash video and its poster.

## Recreate

```sh
docs/branding/spatial-logo/render-all.sh      # all nine, about 10 min on an M5 Pro
docs/branding/spatial-logo/render-all.sh 3    # just V3, plus the lattice derivatives
```

You need Blender 5.0+, ffmpeg, and `img2webp`/`cwebp` (`brew install webp`).
The script renders with Cycles on the CPU, because the Metal kernel compile
hung on macOS 27.

For a single still of a variant, to check a look:
`Blender -b -P iotone3d.py -- 3 /tmp/out 72 400 24 --still`

## Where the apps keep their copies

In the RobotARme repo (`~/common-lisp/robotarme`):

- `contributor/assets/branding/iotone_lattice*.webp`
- `androidxr/app/src/main/res/raw/iotone_lattice*.webp`
- `static/images/branding/iotone-lattice.{webm,mp4,jpg}` (WebXR, `static/js/xr-splash.js`)

After re-rendering, copy the new files over those.
