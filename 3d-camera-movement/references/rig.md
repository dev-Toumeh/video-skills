# The camera rig and framing numbers

Part of the [3d-camera-movement skill](../SKILL.md).

## Which camera

- Read `Renderer3D.CameraSelector` to know which camera renders (`read_values` on the renderer).
- App 3D comps (china sv usa and later): `Map_3D_Camera`. gulf_trains: `Camera3D1` (not `Map_3D_Camera`).

## The rig

- `Camera3D` with **Use Target on**: the target sits on the subject and lands exactly mid-frame; the camera sits south
  of it for tilt: `P = T + d·(0, -sin tilt, cos tilt)`.
- **Rotate Z = roll** and works with Use Target. A roll equal to a line's heading (degrees counter-clockwise from north)
  makes the line run straight up the frame.
- Rotate X/Y stay 0 (check them: a viewer drag once left Y at 6.3 and every shot swung sideways).

## Framing numbers

- **App 3D comps (AoV 24, aperture 0.8315 x 0.4677, 16:9): visible width = 0.595 x distance**, height = width x 9/16.
  Not the 0.756 the formula gives; use the measured value.
- syria-railway rig: visible width = 0.191 x distance (map 1.333 wide).
- Egypt short (vertical, AoV 19.26): visible width = 0.191 x distance, not geo.py's 0.239. Measure each comp: match a plate render to a Fusion still by zoom search (2026-12-04).
- Map positions in app 3D comps: [map_geo.py](../../../resolve-bridge/kit/map_geo.py) `geo(lon, lat)` → world X, Y
  (fits the china sv usa Military/Money plate; other plates: [map-generator](../../map-generator/SKILL.md) → Coordinates).
- Plan in lon/lat and visible width in degrees of longitude, then convert: `width = geo(lon + w/2, 0)[0] - geo(lon - w/2, 0)[0]`,
  `distance = width / 0.595`.
- **Near clip:** Camera3D's near clip cannot go below 0.05; for closer framings stop at distance 0.08 and narrow the AoV
  instead (as `military_build.py` does).

## Labels and the plate

- Labels and stickers turn with the roll so they stay upright: their Rotate Z = camera roll, their Translate = station
  + offset turned by the roll, pivot 0 ([upright_labels.lua](../../../resolve-bridge/generators/stroke_tracks/upright_labels.lua)).
  Never a Transform3D pivot (it moves the plane).
- A wide view past 180° longitude shows black: add a copy of the world plate shifted by its own width
  (`Map_3D_World_BG_Wrap`).
- A dark strip at the top of a wide opening = the camera sees past the plate's top: lower the target latitude a few
  degrees and re-key only the camera.
