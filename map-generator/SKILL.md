---
name: map-generator
description: The local Map Asset Prep app (http://127.0.0.1:8787, map-generator) that exports satellite map packages, animates them and generates Fusion comps; also how to use its code from scripts, e.g. a sharp close-up satellite plate for a small area (Bahrain) placed on its own 3D plane. Use when a map video needs a new package, a close-up because the map goes soft at close zoom, the package's coordinates, or the app's API.
---

# Map generator (the Map Asset Prep app)

From the workspace, enter `map-generator/` (the companion repository root). Start with `.venv/bin/python server.py` from the repo root, then
open http://127.0.0.1:8787 (`GET /api/health` returns ok). Full user docs: `docs/REFERENCE.md`; open
work: `docs/BACKLOG.md`. Check whether the app is already running before starting another one.

## What it makes
- **Export package** `exports/<name>/` (Workflow in the README: pick countries, frame the red EXPORT
  TARGET, choose orientation, resolution, wide factor and imagery, then Export).
  - `images/satellite_wide.png` and `images/satellite_detail.png` (detail 3840×2160 for 4K), plus
    country masks and flags.
  - `json/metadata.json`: CRS (EPSG:3857), `detail.pixel_transform`
    (`px = (merc_x - x0)/mpp ; py = (y0 - merc_y)/mpp`), `wide.bbox_mercator`, the imagery source,
    and per-country pixel bounds.
  - `data/geometry_<ISO3>.geojson`: country shapes. Use them for border filters; don't draw borders
    by hand.
- **Animation editor** `/static/animation.html`: camera keyframes saved to `json/animation.json`, with
  reference-video pan/zoom scan.
- **Add a country to an existing package (use this, don't export a new package)**: the animation editor
  `/static/animation.html?export=<name>` → **Add country**, or `POST /api/animation/<name>/country` with
  `{"iso3": "DZA"}` (also `EU`, `GCC` composites; `/country/remove` undoes it). It writes the geometry and
  metadata and keeps the package's bbox, then generate a new comp version with `/fusion`. The package needs an
  `animation.json` first. Restart the server after app code changes (new entities) so the route sees them.
- **Fusion generation** (`POST /api/animation/<name>/fusion`): `fusion/scene_vNNN.comp` (2D) or
  `scene_vNNN_3d.comp` (3D scene with Map_3D_Satellite / Map_3D_Detail planes and a camera).
- Country stacks use ISO prefixes (`BHR_Plane`, `BHR_Local_Elements_MultiMerge`…). Every name stays
  unique.
- Other tools on the landing page: GIF → Fusion (`/gif`) and Archive Carousel (`/archive-carousel`).

## Coordinates

For app 3D comps on the Military/Money world plate, use [kit/map_geo.py](../../resolve-bridge/kit/map_geo.py): `from kit.map_geo import geo; wx, wy = geo(lon, lat)`; its constants fit the china sv usa Military/Money plate, so read the target plate's Mercator bbox and scale before reusing it elsewhere.

- For the gulf_trains detail plate, 3D world units: the detail plane is Scale 2 at Z 0.00025, so for detail px (x, y):
  `wx = (x/3840 - .5)*2`, `wy = (.5 - y/2160)*1.125` (16:9). Mercator → detail px uses the
  pixel_transform above.
- Z layers in gulf_trains: satellite 0, detail 0.00025, close-ups 0.0005, country flags ~0.00102–0.00107,
  links 0.0019, tracks 0.002, dots 0.00207, train 0.0025, labels 0.01. Follow [Z order and show/hide](../map-elements/references/z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md).
- gulf_trains package: `exports/saudi_arabia_qatar_united_arab_emirates_kuwait_bahrain_oman`, Esri
  World Imagery, about 1887 m per detail px. Small places (Bahrain is ~28 px wide) go soft when the
  camera is close.

## Close-ups (sharp local imagery)

The closest shot may enlarge a plate at most 2.5x; past that add a detail plate. How, in the app or from a script
(`stitch_bbox`, plane placement, alignment check, MapSnap scale fix): [close-ups.md](references/close-ups.md).

- **Sea in close shots:** check first what Esri has there. Off Ghana the open sea is flat blue at level 10-13 and missing at 14, so a zoom looks low quality. Then shade real GEBCO depth (free, one point per ~450 m) softly into the map pictures; example script: `shorts/When_Oil_Turned_a_Border_into_a_Dispute/build/sea_floor_plates.py`.

## Rules
- **Countries only from the map generator** (user, 2026-12-03): shape, flag, outline, border line and glow come from the package's country stack or `country_addon`; never draw one from geometry in a script (`mkborder.py`, `egy_flag_shape.png` in the Egypt short were wrong).
- **Flags after export = the country addon, always.** A country flag missing from an exported package's comp is made with
  `fusion.country_addon.add_country(package, ISO3, parts, show_frame)` and pasted ([paste-ready flag addon](#flag-fixes-and-map-border-layer));
  never a hand-built flag, never a new package export. Every country the voice names gets its flag, even small ones (QAT, KWT).
- **The package must cover the farthest shot** (videos open far out, the country centred): the wide plate needs about 3x the country's width around it. If it doesn't, add a far Esri plate under `Map_3D_Satellite` and fade the package plates in during the zoom (example: `shorts/Why_Egypt_threw_water_in_the_disert/build/mkfar.py`).
- Don't edit the app while using it for a video task unless asked. Its tests are in `tests`
  (`.venv/bin/python -m pytest tests`).
- Generated comps are new versions (`scene_vNNN`); never overwrite one the user edited in Fusion.
- Overpass and tile fetches need network access. Use User-Agent "gulf-trains-map/1.0" for Overpass,
  and the mirror https://overpass.kumi.systems/api/interpreter when overpass-api.de answers 502.

- **USA crosses 180 deg (2026-11-26):** the Aleutian polygons east of 180 make the USA vector span the whole map
  (bounds_px -585..4168 on 3840) and the flag/outline break. After export, drop polygons whose longitudes are
  > 0 from `data/geometry_USA.geojson`, recompute `bounds_px` in metadata, then generate the comp (keep the
  originals as `*.full.*`).
- Ivory Teal = `source: google_simple_map` (a theme only; the workflow is the same as satellite maps). Choose the source and theme for the active project.
- **Flag outline rings are optional, off by default (user, 2026-11-26):** `FLAG_BORDER_RINGS_CONNECTED = False` in
  `fusion/generator.py`; `<CC>_Flag_Border_Geometry` is generated with no inputs, the rings stay in the country's
  Shape group to reconnect by hand. Test: `tests/test_country_flags.py`. Restart the app server to pick it up.

**Flag opacity per package (2026-11-26):** flags default to 70% (`FLAG_OPACITY`); put `"flag_opacity": 1` in the
package's `json/animation.json` for solid flags (the money packages use it). Restart the server with
`cd map-generator && .venv/bin/python server.py` (system python3 lacks numpy).


## Adding country stacks to an edited comp

Paste only the new stacks, never a new comp over live edits: [country-stacks.md](references/country-stacks.md#adding-country-stacks-to-an-edited-comp).

## Flag fixes and map border layer

Paste-ready flag addon, border thickness and colour: [country-stacks.md](references/country-stacks.md#flag-fixes-and-map-border-layer).
