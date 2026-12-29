# Dotted moving line

Part of [map-elements](../../SKILL.md).

## Definition

Shows a route between places as a line of dots that keep sliding along it. The dots sit on the 3D map and grow,
shrink and tilt with it as the camera moves.

## Versions

| Name | Images | Definition | Reference |
|---|---|---|---|
| `white` | <a href="assets/white.png"><img src="assets/white.png" alt="White dotted route" width="270"></a> | White dots with a soft shadow for shipping routes on Esri maps, originally used in 9:16. | [Hand-made original](references/hand-made-original.md) |
| `gold` | <a href="assets/gold.png"><img src="assets/gold.png" alt="Gold dotted route" width="200"></a> | Gold dots with the same size, spacing and shadow for money and trade routes. | [Test results](references/test-results.md) |

Both styles use 0.30° dots spaced 1.0° centre to centre. The current white style uses larger, fewer dots than the
earlier generator version. Matching it to the hand-made original by measurement is still open.

## How to use it

1. Use [`dotted_line()`](scripts/dotted_line.py) for dots flowing along route waypoints. Use
   [`transfer()`](scripts/transfer.py) for an A → B draw-on with an optional traveller such as a dollar sign,
   ship or tanker.
2. Read the shot's camera with `fusion_run(item=<clip>, run=CAMERA_LUA, args={"from": 0, "to": <last frame>})`.
   Import `CAMERA_LUA` from `dotted_line.py` and pass the result's `track` (one `[x, y, z]` per frame) as
   `camera_track`. Set `closest` to the shot's smallest camera Z distance.
3. Generate the setting text, write it to a `.setting` file and paste it through the
   [bridge](../../../resolve-bridge/references/adding-nodes.md). Connect the route group to a free
   `SceneInputN` on the map's Merge3D. For `transfer()`, connect each group named in `outputs` to its own input.

```python
import sys

sys.path.insert(0, 'skills/map-elements/references/dotted-moving-line/scripts')
from dotted_line import dotted_line
from transfer import transfer

route_text = dotted_line(
    [(67.0, 24.8), (63.0, 20.0), (58.0, 15.0)],
    frame=10, end=119, prefix="R1_Dots", closest=0.48, camera_track=track,
)

transfer_text, outputs = transfer(
    a=(72.8, 18.9), b=(-0.3, 39.4),
    frame=120, arrive=170, end=239, prefix="M1",
    closest=0.48, camera_track=track, traveller="$",
)
```

| Option | Default | What it does |
|---|---|---|
| `style`, `color` | `white` for `dotted_line()`, `gold` for `transfer()` | Selects a look and optionally overrides its colour. |
| `dot` / `gap` | style | Dot diameter and dot-to-dot distance in map degrees |
| `shadow` | style | False = no shadow |
| `smooth` | False | One smooth curve through the points |
| `loop` / `reveal` | 24 / 20 for `dotted_line()` | Frames to move one gap and to draw on the route. Set `reveal=0` for an immediate entrance. `transfer()` sets the draw-on duration from `arrive - frame`. |
| `z`, `view`, `out_w` / `out_h` | 0.0070, 0.595, 3840 / 2160 | Height above the map, camera view (0.6034 in the skill-tests camera), frame size (2160 x 3840 for 9:16) |
| `path`, `bend` (transfer) | `'arc'`, 0.18 | The default arc bows north. Pass intermediate waypoints to follow a custom path. |
| `traveller`, `arrive` (transfer) | `None`, required | Pass `"$"` or an image path to add a traveller. It reaches B on `arrive` and stays there. |
| `size_deg`, `turn`, `faces` (transfer) | 1.6, `True`, 0 | Traveller size in map degrees, whether it turns along the path and its forward direction. The traveller is built by [icon-on-a-route](../icon-on-a-route/ICON-ON-A-ROUTE.md)'s `icon_on_route()`. |

The route is split into a few pieces (`<prefix>_P1`, `_P2`…), each a rectangle up to 3072 px at the pixels the camera
needs for it, in 8-bit. Each piece uses Text+ with its own shadow, a reveal mask and an ImagePlane3D. One Merge3D
joins the pieces. Dot spacing, flow and reveal speed carry through each join.

## Rules

- Build dotted routes with `dotted_line()` or `transfer()`.
- On Ivory Teal, use near-black for oil routes and gold for money routes. Teal disappears on water. On Esri, use white.
- Follow [Z order and show/hide](../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md) when placing the route.
- Keep each line within 20 nodes and 24 Mpx. The generator rejects lines that exceed either limit. Use
  `camera_track` for long routes, and regenerate the setting with a fresh track if the camera moves closer after placement.
- Run the [performance test](../../../element-builder/references/testing/TESTING.md) before using a route in a video. The
  [test results](references/test-results.md) document the `skill-tests` environment and measurements.
  Run `pytest tests` from this element's folder for the code checks.


