# Water

Part of [map-elements](../../SKILL.md).

## Definition

Lakes that flood in from their inlet and dry back along dated shorelines, and canals that flow, drawn flat in the
water colour at their real lon/lat. One group per place, on its own plane over the map, keyed by 0–1 controls.

## Versions

| Name | Images | Definition | Reference |
|---|---|---|---|
| `flood-blue` | <a href="assets/flood-blue_full.png"><img src="assets/flood-blue_full.png" alt="flood-blue" width="480"></a> | Teal fill, short soft shadow; floods from the inlet, light rim on new water | [flood-blue.md](references/flood-blue.md) |
| WaterRig v1 (Codex) | — | First rig: shapes morph between dates, split lakes. Replaced by `flood-blue` | [blue-water.md](references/blue-water.md) |
| Egypt short originals | — | 2160×3840 mask erosion + bright spillway. Record only | [legacy.md](references/legacy.md) |

## How to use it

1. Use [`water_set(config, out)`](scripts/water.py) for every water job. The config holds the place, not the code:
   `area` (lon/lat box + pixel size), `water_bodies` (dated traces as lon/lat polygons, each with a `fill` anchor;
   `inlet_from` a canal or the lake before it), `groups` (≤ 4 lakes per tool), `flow_lines`, `basins`, `dry_patch`,
   `controls`, `style`, `plane`. It writes `Water_<Name>.setting`, `Water_<Name>_3D.setting` (group + its
   ImagePlane3D) and a flat `Water_<Name>_Test.comp` on the package plate.
2. Read the shot: the map package (`plane.package`; detail plane width = `plane.detail_scale`, 1 in map-app comps),
   the frames of each beat ([voice_timing](../../../new-project/SKILL.md)), and which lake fills when. Key the
   published controls only: `<Lake>Fill` (0 dry → anchors → 1 last date), `CanalFlow`, `<Group>Rim`,
   `DepressionsVisible`, `DryPatch`, `WaterColor`.
3. Paste `Water_<Name>_3D.setting` through the [bridge](../../../resolve-bridge/references/adding-nodes.md) with
   `connect=["Map_3D_Scene.SceneInputN=Water_<Name>_Plane"]` (a free input). Z 0.0008: above the plates, under
   borders and lines ([z-order](../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md)).

**Worked example — Toshka.** [examples/toshka.json](examples/toshka.json): Nasser rises (`NasserLevel`, rim on),
`CanalFlow` draws to the eastern basin, then `Lake1Fill`, `Lake2Fill`, `Lake3Fill` flood east to west; 0.15 = 2012,
0.5 = 2002, 1 = 2021 shorelines. Build: `map-generator/.venv/bin/python scripts/water.py examples/toshka.json --out <folder>`.

## Rules

- Traces are lon/lat; never pixel or image-fraction points (one config serves every package).
- One water body = one lake. Never split a lake for control: split lakes show a straight shoreline where they meet.
- Water already in the satellite plate is covered by the dry patch (`DryPatch` = 1) before any lake fills.
- Loader paths absolute, names end in `_still` (the bridge refuses others); data images unpremultiplied, pictures premultiplied.
- Tests: [tests/test_water.py](tests/test_water.py) offline, then the flat case in `skill-tests / WaterRig`; results in [test-results](references/test-results.md).
- A stroke (river, flood) at WriteLength 0 still draws a round dot of its BorderWidth at its start: key BorderWidth 0 until it starts.
