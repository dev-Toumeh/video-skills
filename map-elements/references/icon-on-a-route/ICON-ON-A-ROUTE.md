# Icon on a route

Part of [map-elements](../../SKILL.md).

## Definition

Moves an icon (a dollar sign, a ship, a tanker, any transparent PNG) along a route as the line draws on. On the 3D map the icon moves with the map and its camera, and directional artwork can turn to follow the route.

## Versions

| Name | Images | Definition | Reference |
| --- | --- | --- | --- |
| `icon_on_route()` | <a href="assets/ship-convoy-e2.jpg"><img src="assets/ship-convoy-e2.jpg" alt="Red tanker convoy sailing from Hormuz to Malacca" width="240"></a> | The traveller alone: puts an icon on a route that is already there (a dotted line, a track) and moves it along. | [icon_on_route()](references/icon-on-route.md) |
| `transfer()` | <a href="assets/dollar-transfer.jpg"><img src="assets/dollar-transfer.jpg" alt="Gold dollar sign travelling along a dotted route" width="240"></a> | The curved dotted line from A to B and its traveller in one call (it uses `icon_on_route()` for the icon). | [transfer()](references/transfer.md) |

## How to use it

1. Pick the function: the route is new → `transfer()`; the route is already in the comp → `icon_on_route()` with the
   same points it was drawn from. Each page has its own steps and example.
2. Read the shot: its camera (smallest Z for `closest`, its view), and the local frames where the icon appears, arrives
   and the shot ends. Time the start and arrival to the voice.
3. Pick the icon: `"$"` or an absolute path to a transparent PNG; for an image, check which way it points (`faces`).
4. Write the text to a `.setting`, run `perf_test.py offline` on it, and paste it with
   [`fusion_place_paste`](../../../resolve-bridge/references/adding-nodes.md); connect each new group to its own free
   `SceneInputN` on the map's Merge3D.
5. Check it in the comp (see Rules), then take one still.

## Rules

- Use the same route points for the line and the traveller. Put the 3D traveller on its own plane above the dots and follow the [Z order and visibility rules](../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md).
- Check which way the source artwork points before applying heading. In `transfer()`, `faces` is the artwork's forward angle in degrees (0 points right, 90 points up). Set `turn=False` for an image that should keep its orientation. The dollar stays upright.
- For a custom 3D comp, resample the shared route at the desired progress for each frame and key the plane's X and Y translation separately. Use constant-distance steps for steady motion or ease the progress to change speed.
- Check wiring, start and arrival frames, and heading in the target comp.
