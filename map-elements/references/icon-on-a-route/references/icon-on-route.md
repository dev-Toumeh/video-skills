# `icon_on_route()`: the traveller alone

Part of [Icon on a route](../ICON-ON-A-ROUTE.md). Code: [`icon_on_route.py`](../scripts/icon_on_route.py).

Builds one group, `<prefix>`: a `"$"` or a transparent PNG (ship, tanker) that pops in on `frame`, moves at one speed
along the route to its last point by `arrive`, and rests there until `end`. Use it when the route is already in the
comp (a dotted line, a track, another transfer) or drawn by other code.

## How to use it

1. **Route.** Pass the SAME points the line was drawn from: lon/lat pairs (smoothed into one curve, like
   `dotted_line()`), or world points with `lonlat=False, smooth=False` (for a `transfer()` route:
   `transfer.arc(geo(*a), geo(*b))`).
2. **Timing.** Local Fusion frames: `frame` (pops in on the first point), `arrive` (reaches the last point), `end`
   (shot end). One X/Y key per frame between `frame` and `arrive`.
3. **Camera.** `closest` = the smallest camera Z in the shot; `view` = the camera's view (0.6034 in skill-tests).
4. **Icon.** `icon="$"` (gold, stays upright) or an absolute PNG path. For images, `faces` = where the artwork points
   (0 right, 90 up: `Oil Tanker Ship.png` is 90). `turn=False` keeps the image fixed. `size_deg` (1.6) sets its width
   on the map; `shadow=False` drops the soft shadow.
5. Write the text to a `.setting` and connect `<prefix>` to its own free `SceneInputN` on the map's Merge3D.

```python
import sys
from pathlib import Path
sys.path[:0] = ['skills/map-elements/references/icon-on-a-route/scripts',
                'skills/map-elements/references/dotted-moving-line/scripts']
from icon_on_route import icon_on_route
from transfer import arc
from kit.map_geo import geo

route = arc(geo(72.8, 18.9), geo(-0.3, 39.4))          # the points the X_Pay route was drawn from
text = icon_on_route(route, frame=30, arrive=110, end=239, prefix="X_Ship", closest=0.48,
                     icon="assets/icons/Oil Tanker Ship.png",
                     lonlat=False, smooth=False, faces=90, view=0.6034)
Path("X_Ship.setting").write_text(text, encoding="utf-8")
```

Command line, from lon/lat points:
`python3 scripts/icon_on_route.py X_Ship 72.8,18.9 -0.3,39.4 --frame 30 --arrive 110 --end 239 --closest 0.48 --icon <png> --faces 90 -o X_Ship.setting`.

## How it works

The route is resampled at constant distance, one X/Y spline key per travel frame; image travellers get one heading
key per frame (unwrapped, minus `faces`). The icon is a small transparent texture on its own ImagePlane3D at
Z 0.0074 (above the dots at 0.0070, under labels at 0.0076). A Merge3D scales the group toward the camera's point by
`1 - z / camera Z`, so the raised plane stays exactly on its route at every camera distance.

## Tests

- Offline: `pytest tests` from the element folder (15 checks: keys per frame, first and last point, heading, no
  full-turn jumps, shadow, bad input).
- Live, skill-tests `dotted_moving_line`, `X_Ship` on the `X_Pay` route, frames 30–110: wired, image loaded,
  10 nodes, +0.039 s/frame (2026-12-01). Keys equal the computed route to 6 decimals; the ship's centre is 9 px from
  the route point at 4K (shadow side), bow along the route (2026-12-02). The test camera does not frame the ship while
  it moves.
- Same method, hand-built: `china sv usa` Money S1/S2 tanker and dollar, and the Energy `E2_Importer_map.png`
  tanker convoy (`e2_build.py`, on a thin solid line); the preview picture is E2 at comp frame 120.
