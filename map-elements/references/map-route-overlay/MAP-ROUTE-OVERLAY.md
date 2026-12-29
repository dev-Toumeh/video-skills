# Map route overlays

## How to add a route

1. Get OSM or official GeoJSON route data and record source, date and length beside the output; use the package geometry and transform from [map-generator Coordinates](../../../map-generator/SKILL.md).
2. Join and smooth paths before drawing: continue straight through junctions, remove dead-end sidings and loops, preserve real junctions and snap branch ends to the main path; compare the cleaned route to the source.
3. Use `generators/stroke_tracks/mktracks.py --out /path/tracks.setting` to write the track `.setting` with the project's route config; crop to the route bbox, render sleepers then rail edges then rail centres, and use [small textures](../../SKILL.md#Rules).
4. Paste with `fusion_place_paste(item="<clip>", settings="@text:/path/tracks.setting", connect=["<country_merge>.SceneInputN=<tracks_group>"])`; include any missing group-output links in `connect` and use the [bridge wrappers](../../../resolve-bridge/references/adding-nodes.md) for replacement or layout.
5. Place its plane using [map-generator Coordinates](../../../map-generator/SKILL.md), the package's metadata and the actual map plate transform; follow [layer Z](../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md).
6. Run [check_comp.lua](../../../resolve-bridge/assets/check_comp.lua) for links and timing, then take one [close screenshot](../../../resolve-bridge/references/screenshots.md) to check sharpness and alignment with cities and junctions.

## Track rules

- One colour control per line drives the other shapes by expression; each line is a group and all lines share one shapes render to keep junction layering clean.
- For track width W, use rigid sleeper rectangles 0.19 W long every 0.57 W, rail edge 0.56 W and rail centre 0.31 W; adjust W to the shot's scale.
- Put all sleepers for a path in one filled sPolygon; use open rail sPolygons (`Solid=0`, `CapStyle=0`, `JoinStyle=2`) and `BorderWidth=width/render_width`.
- Fixed sleeper geometry is baked for the camera scale; regenerate the `.setting` when that scale changes, preserving any live edits separately.
- Reveal rails with the [two-key write-on rule](../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md); highlight with the running light below; soft glows follow [transparency](../countries/COUNTRIES.md).

## Running light

- For tracks copy [v2 running light](assets/track_running_light_v2.setting): white rail copies, WriteLength 0 → 1 and WritePosition 0 → render → inner Glow XGlowSize 7.9 / Glow 0 / Blend 1 → `_Over` on the tracks render; check inner glow size after pasting.
- Each light's width is its own rail BorderWidth × 1.6; scale glow size by main plane scale / that plane's scale.
- “The track” means the rail itself, not its highlight; identify the node before changing it.

## Trains

- `generators/stroke_tracks/mktrain.py <kind>` writes `train_<kind>.setting` from the project's route config; paste with `fusion_place_paste(..., connect=["<country_merge>.SceneInputN=<train_group>"])`.
- Give each car its own mover along the cleaned path, one car length behind the previous car, with heading measured over its length so it stays on curves; align the front car to each station's spoken frame.

## Bridge builders

- The native-pasting Lua builders `build.lua`, `build_train.lua`, `build_counter.lua`, `label_swap.lua`, `insert_country_stack.lua`, `group_counter.lua` and `replace_groups.lua` under `resolve-bridge/generators/` are retired because the bridge blocks their native node changes; generators may write `.setting` files, then paste with `fusion_place_paste(..., connect=[...])`.
