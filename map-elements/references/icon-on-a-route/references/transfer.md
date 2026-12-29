# `transfer()`: the curved line and the traveller in one call

Part of [Icon on a route](../ICON-ON-A-ROUTE.md). Code: [`transfer.py`](../../dotted-moving-line/scripts/transfer.py)
(lives with the [dotted moving line](../../dotted-moving-line/DOTTED-MOVING-LINE.md)).

Builds two groups from A to B: `<prefix>_Route`, the dotted line drawing itself on a few frames (`lead`, 3) ahead of
the traveller and then flowing, and `<prefix>_Traveller`, made by [`icon_on_route()`](icon-on-route.md) on the same
curve. Use it when the route is new.

## How to use it

1. **Places.** `a`, `b` = lon/lat. `path="arc"` (default) bows one smooth curve to the north by `bend` (0.18 x the
   distance); or pass waypoints `[(lon, lat), ...]` between A and B, smoothed into one curve.
2. **Timing.** Local Fusion frames: `frame` (line starts, traveller pops in at A), `arrive` (traveller at B; the line's
   draw-on time comes from `arrive - frame`), `end` (shot end).
3. **Camera.** Read the shot's camera track (`CAMERA_LUA` from `dotted_line.py`, see the
   [dotted line page](../../dotted-moving-line/DOTTED-MOVING-LINE.md)) and pass it as `camera_track`; `closest` = the
   smallest camera Z.
4. **Traveller.** `traveller="$"` or an absolute PNG path; leave it out for the line alone. `faces`, `turn`, `size_deg`
   work as in [`icon_on_route()`](icon-on-route.md). Line options (`style`, `color`, `dot`, `gap`, `shadow`) are on
   the dotted line page.
5. Write the text to a `.setting` and connect every name in `outputs` to its own free `SceneInputN` on the map's Merge3D.

```python
import sys
sys.path.insert(0, 'skills/map-elements/references/dotted-moving-line/scripts')
from transfer import transfer

text, outputs = transfer(a=(72.8, 18.9), b=(-0.3, 39.4), frame=10, arrive=70, end=239, prefix="X_Pay",
                         closest=0.48, camera_track=track, traveller="$", view=0.6034)
# outputs = ['X_Pay_Route', 'X_Pay_Traveller']
```

## Tests

- Offline: `pytest tests` in the dotted-moving-line folder (`test_transfer.py`).
- Live, skill-tests `dotted_moving_lines`, clip `dotted_moving_line`, group `X_Pay_Traveller` (India → Spain, gold `$`,
  frames 10 → 70, 2026-12-01): route and arrival hold checked by eye; the preview picture is from this test. Position error in pixels
  is still open. [Dotted route test results](../../dotted-moving-line/references/test-results.md)
