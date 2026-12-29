---
name: map-elements
description: Everything that sits on the 3D map in a map video - flags and country outlines, highlights and glow, city labels, icons, badges, arrows and dotted routes, rail and road tracks, trains and icons moving on a path, counters - how to add one (timing, placing by lon/lat, building it through the bridge, checking it), the rules they follow, and what to do when one is missing or looks wrong.
---

# Map elements

Part of [JOBS.md](../JOBS.md).

## What it is

Everything that sits **on the map** in a map video: flags, outlines, labels, icons, arrows, routes, counters, moving
things. Each element is normally a small picture on its own 3D plane in the map's 3D scene (a few older templates are 2D and
sit after the renderer), placed at its real longitude and
latitude, and shown or hidden by moving its plane (no fade nodes). The camera is another skill
([3d-camera-movement](../3d-camera-movement/SKILL.md)); building nodes in Resolve goes through the [bridge](../resolve-bridge/SKILL.md).

## How it works

| Piece | What it covers | More |
| --- | --- | --- |
| **Countries** | A country on the map: its flag fill (solid, emblem flags, multi-part countries), the bold outline around chosen countries, glow highlights | [countries](references/countries/COUNTRIES.md) |
| **Beats on the map** | Icons, badges, arrows, buildings, red X: built the diagram way; their placement, size, pop and shadow follow the Rules below | [map-beats](../diagrams/references/map-beats.md) |
| **Labels** | **Start here for any label or tag.** Every label is made with `label.py`: pick a style from its table, then read that style's page | [labels](references/labels/LABELS.md) |
| **Planes, order and timing** | Which plane sits above which (Z), show/hide, fading a plane, write-on keys | [z-order-and-write-on](references/z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md) |
| **Routes** | Rail and road tracks drawn from real data, running light along a track, trains on the track | [map-route-overlay](references/map-route-overlay/MAP-ROUTE-OVERLAY.md) |
| **Country number + photo** | A statistic inside a country: a cut-out photo fades in, then a big number rolls up beside it (`country_photo()`, `country_number()`) | [country-photo](references/country-photo/COUNTRY-PHOTO.md), [country-number](references/country-number/COUNTRY-NUMBER.md) |
| **Counters** | Rolling number counters on the map | [counters](references/counters/COUNTERS.md) |
| **Moving dots** | A dotted line whose dots flow along it (built with `dotted_line.py`) | [dotted-moving-line](references/dotted-moving-line/DOTTED-MOVING-LINE.md) |
| **Icon on a route** | A ship, tanker or dollar sign travelling along a route. Use `transfer()` for the 3D dotted route and traveller, `icon_on_route()` for the traveller alone. | [Icon on a route](references/icon-on-a-route/ICON-ON-A-ROUTE.md) |
| **Water** | Lakes that flood from their inlet and dry back along dated shorelines; canals that flow. `water_set()`, lon/lat config, own plane | [water](references/water/WATER.md) |
| **Landing impact** | Drop, squash, hops and dust shaped to the element. | [Landing impact](references/landing-impact/LANDING-IMPACT.md) |
| **Templates** | Ready node groups to copy (not labels or dotted lines: those come from `label.py` and [`dotted_line.py`](references/dotted-moving-line/DOTTED-MOVING-LINE.md)): [border glow](references/countries/assets/border_glow_highlight_v1.setting), [running light](references/map-route-overlay/assets/track_running_light_v2.setting), [counter](references/counters/assets/map_counter.setting) | the rule file of each |

## Adding an element

1. **Its word and frame:** find when the voice names it (`resolve-bridge/bridge/tools/voice_timing.py`
   on the placed voice clips). It
   appears a few frames before its word.
2. **Is it in the shot?** Read the camera at those frames (`read_values` / `sample` on the scene camera): the element's
   lon/lat must be inside the frame. If the camera is elsewhere, ask before building (the camera is its own skill).
3. **Its rule file:** pick the piece above; read only that file.
4. **Reuse:** start from a template in `assets/` or the same element in an earlier comp. Never rebuild from zero.
   Icons: use the project's asset library. Generate or source new artwork only as needed.
5. **Place it:** real lon/lat → map position with the package's coordinates ([map-generator](../map-generator/SKILL.md) →
   Coordinates); its own small texture on a 3D plane; Z above what is under it. Many icons in one region that move
   with the map (10+ in a country): one 2D overlay chain on one plane, as the china sv usa sections do.
6. **Build it through the bridge:** one group per element or section, every node inside starting with the same prefix
   (e.g. `S3_Bases_...`), pasted and wired in one call
   (`fusion_place_paste` with `connect=`). How: [adding-nodes.md](../resolve-bridge/references/adding-nodes.md).
7. **Check:** [check_comp.lua](../resolve-bridge/assets/check_comp.lua) through `fusion_run` with `args = {"prefix": "S3_Bases_"}`
   (wired, appears and disappears on the planned frames), then
   at most one small screenshot where it should be fully visible.
8. **Hand over:** say which frames to watch; journal it; a new lesson becomes one line in its rule file.

## Rules

- **A neighbour shows only while the voice speaks about it.**
- **On its word, then never static.** It appears a few frames before its word and keeps some movement afterwards.
- **Real places at their real lon/lat,** and the shot widens to show them all; never squeeze them into a corner.
- **Symbolic icons inside the country,** on its empty side, scattered by hand (no ring, no grid), never on borders or coasts;
  check badge and label edges against `data/geometry_<ISO3>.geojson`.
- **Small textures, each on its own plane,** never above 3840×2160; planes whose scale must match get textures of the
  same pixel size; a re-baked texture gets a new file name (Resolve caches stills by path). A 19 MP PNG on a Loader cost 0.5 s per frame; uncompressed PIL TIFFs broke the whole render (black, nodes failing) — keep PNG until a faster format is tested in skill-tests (Egypt short, 2026-12-03).
- **3D-looking objects are flat Blender PNG renders** on a Loader, never Fusion meshes ([map-beats](../diagrams/references/map-beats.md)).
- **A new element starts from [template](template/NAME%20OF%20THE%20ELEMENT.md):** copy the folder to `references/<element-name>/` and keep its page sections and order.
- **Reuse, native nodes only.** Copy a template or an earlier element; never invent a node type.
- **Drop-in is an effect, not the only entrance.** An element can wait parked under the map (Z −1) and drop in on its
  frame (from Z + 1.6 over 10 frames; labels: `drop=True`). Pops (0 → 1.15× → 1 over about 10 frames, on its word) and fades stay normal entrances. To fade, fade the
  picture (Merge Blend), never the plane's opacity (that punches holes in what's behind).
- **Soft edges get their own renderer.** Glow, wake or shadow over the paper punches dark holes: render the group with
  its own Renderer3D and merge it over the map in 2D ([countries](references/countries/COUNTRIES.md) "Transparency Sorting").
  Icons, badges and arrows get the [soft shadow](../diagrams/SKILL.md) recipe.
- **The brief's colour code wins** over a skill's default colour (china sv usa: amber = energy).
- **Stacking order by Z:** every element sits above what is under it. Order: [z-order-and-write-on](references/z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md).
- **Built only through the bridge's node functions;** the comp stays organized. Rules: [layout-rules.md](../resolve-bridge/references/layout-rules.md).

## When something looks wrong

| Symptom | Where to look |
|---|---|
| An element is missing, flickers or has gaps | Run [check_comp.lua](../resolve-bridge/assets/check_comp.lua) first (is it wired, on which frames is it shown); then its Z ([z-order-and-write-on](references/z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md)) |
| A label is cut in half, floats above its dot, or sits on the wrong side | [labels](references/labels/LABELS.md) (Placement), then [z-order-and-write-on](references/z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md) for its Z |
| A glow, wake or shadow cuts a hole in a flag or the paper, or a flag looks see-through | [countries](references/countries/COUNTRIES.md) |
| A label shows empty boxes instead of letters | Damascus has no Latin glyphs: pass `font='Arial'` ([labels](references/labels/LABELS.md) → Placement) |
| A route or track looks soft, broken or misses its cities | [map-route-overlay](references/map-route-overlay/MAP-ROUTE-OVERLAY.md) |

Related: [3d-camera-movement](../3d-camera-movement/SKILL.md) (camera), [map-generator](../map-generator/SKILL.md) (packages and
coordinates), [new-project](../new-project/SKILL.md) (comps), [resolve-bridge](../resolve-bridge/SKILL.md) (building in Resolve).
Stories behind the rules: [history](references/history.md).
