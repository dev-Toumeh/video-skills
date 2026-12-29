# Dotted line: test results

Part of [Dotted moving line](../DOTTED-MOVING-LINE.md). How elements are tested: [testing](../../../../element-builder/references/testing/TESTING.md).

**Environment:** skill-tests, timeline `dotted_moving_lines`, clip `dotted_moving_line`: the standard map scene and camera
move (made with [new_env.py](../../../../element-builder/references/testing/scripts/new_env.py)) plus a zoom-out: frames 120–150 out to camera
distance 5.04 (3x the start), hold, 160–190 back to 0.48. Test case in it: `X_SpainIndia` (red, `LONG_TEST_ROUTE` in
the script: Valencia → Sicily → Port Said → Suez → Red Sea → Aden → Mumbai, `closest=0.48`, `view=0.6034`, `reveal=40`).
Measured with [measure_dots.py](../scripts/measure_dots.py).

**Spain → India, 2026-12-01** (final: 10 pieces, rectangles up to 3072 px, 8-bit, 33 Mpx in all)

| Frame | Camera distance | Dots seen | Dot px | Gap/dot | Off the route, worst px |
|---|---|---|---|---|---|
| 120 | 0.96 | 22 (Suez, Red Sea) | 28.3 | 3.35 | 3.6 |
| 135 | 3.0 | 140 (whole route) | 9.0 | 3.36 | 1.1 |
| 155 | 5.04 | whole route, ~5 px dots (too small to measure) | – | – | – |

Gaps: all even except shorter ones at the sharp bends (the straight distance cuts the corner); none at the piece joins.
First version: 4 square canvases up to 7834 px in float (167 Mpx): the comp was very heavy (user). Lighter: rectangles,
3072 px limit, 8-bit. Two join errors found on the way: each piece moved its own path ends sideways (dots stepped ~4 px
at a join on a bend) and measured its length on the unmoved route; now the whole route is moved once, then cut.

**Short route, 2026-12-01** (first runs, before long routes): (44,29) → (47,31) → (51,30): dots 28 → 57 px with the 2x
zoom, on the route within 1.1 px, soft edge under 0.9 px, one gap per 24 frames (8.0 px per frame = gap/24).

**Dropped:** a `screen` option (dots keep their size on screen) was built and tested; when the camera went far out only
1–2 dots fit on the route. The hand-made original doesn't behave that way, so it was removed (user, 2026-12-01).

**Transfer India → Spain, 2026-12-01** (`X_Pay`: gold arc, `$` traveller, frames 10 → 70): the `$` rides on the dots
with a soft shadow, the dots draw 3 frames ahead of it, it stays at Valencia after arriving; at the far camera the whole
arc and the red sea route show. Fixes found: shadows showed ahead of the draw-on (the shadow now uses the same mask);
the `$` was half its planned size (Text+ Size 0.62 → 1.2). Not measured in pixels yet (only looked at).

**Weight, 2026-12-01** (skill-tests `dotted_moving_line`, red Spain → India + gold India → Spain + `$`; seconds a frame
from `comp:Render`, the comp without the dots: 0.03–0.07)

| Version | Canvases | Frame |
|---|---|---|
| Sized for `closest` everywhere, 2 dot margins, Background + full-size Gaussian shadow (4 nodes) per piece | 23 pieces, 67 Mpx | 0.70 s |
| Same, shadow off | 67 Mpx | 0.16 s |
| Sized from the camera track, 1.4 dot margins, 1024 px pieces, shadow at 1/4 size, no Background | 29 pieces, 13.6 Mpx, 131 + 146 nodes | 0.17–0.23 s |
| **Now:** 3072 px pieces, Text+'s own shadow (element 3), 3 nodes a piece | 11 pieces, 35 Mpx, 16 + 19 nodes | 0.13 s |

Found: the full-size Gaussian blur of the shadow was 80% of the cost; pieces off screen still render (Fusion renders
everything feeding a plane); the 2-dot margin doubled the close-up canvases. Each Text+ piece redrawn every frame costs
~3–4 ms whatever its size (1/16 of the pixels saved only 0.02 s): few big pieces beat many small ones. A TimeStretcher looping one 24-frame cycle gave no gain in
`comp:Render` (removed). The old version also showed a grey band along the route (shadow layer under the wide draw-on
mask); gone now.

Text+ shadow (element 3, "Black Shadow"): `Offset3` is in Text+ Size units and turns with the glyphs along the path
(the engine turns it back per piece); softness follows the canvas width (same on screen at half canvas size);
softness 8 cost +0.01 s, 20 cost +0.05 s. After many `comp:Render` runs Resolve refused every paste until the project
was reopened, and a reopened comp's Merge3D drops its empty `SceneInputN` (wire to the next free one).

## Learned while building (calibration, Fusion facts)

- Arial "●" in Text+ at Size S: dot 0.31 S, dot-to-dot 0.4328 S, a space 0.199 S, each +1 CharacterSpacing adds 1 S
  (probe on a flat 3840 px canvas, Size 0.05; the probe was replaced by the environment).
- On a path, Text+ draws the dots 0.0574 S to the right of the path (its baseline, sideways to the direction): the
  engine moves the path that far to the left. A first fix shifted the canvas down instead; it looked right on an
  east-west route but left the steep Red Sea stretch 4.8 px off.
- A plane floating z above the map looks bigger and slides off its place: each piece is pulled toward the camera's point
  and shrunk by (1 - z / camera distance), exact for every point (a single shift was not enough for a long route).
- An ImagePlane3D here is **1 unit wide at Scale 1** whatever the texture's pixel size (a 2472 px canvas came out 1.55x
  too big with the "px against 3840" rule from the Z-order page). Open: check where that rule came from.
- The 3D Test camera: aperture 0.8315 in, 35 mm lens → visible width 0.6034 x distance (app comps: 0.595).
- Fusion renames a pasted WriteLength curve to `<Mask>Length`: the engine names it `<prefix>_RevealLength` itself.
- Round caps on the draw-on mask let one dot show past the route's end: the engine uses flat caps.

## Not done yet

- Match `white` to the hand-made original by measurement (needs that shot's camera); one 4K picture for `assets/`.
- Clean loop at a still camera over a whole 24 frames (checked by per-frame motion only).
