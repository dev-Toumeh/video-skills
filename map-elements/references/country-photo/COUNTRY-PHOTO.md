# Country photo

Part of [map-elements](../../SKILL.md).

## Definition

A cut-out photo of the people (or place) behind a country statistic, with a soft black shadow, that fades in on the country just before its [number](../country-number/COUNTRY-NUMBER.md) rolls up.
It lies on the map: it zooms and tilts with the camera like the country under it.

## Versions

| Name | Images | Definition | Reference |
|---|---|---|---|
| `fade` | <a href="assets/fade.png"><img src="assets/fade.png" alt="fade" width="325"></a> | Cut-out PNG, black shadow to its left, fades in over 19 frames (linear). Built 2026-12-07 | syria_v3.0 / Timeline 1 / world-map-white-blue.png (V2) / `lebanon_gr` (MediaIn10, Shadow7) |
| `slide` | — | Slides up inside the country, clipped to its shape. Not built yet: needs a country mask (refuses with an error) | same clip, `Syria_01` (Path5), `jordan_gr` (Path8) |

## How to use it

1. Use [`country_photo()`](scripts/country_photo.py): `country_photo(path, media_id, size, lon, lat, frame, end, prefix, height_deg=…, geo=…, k=…)`.
2. Prepare the photo: a transparent PNG cut-out (the originals are 1920×1080 Canva exports). Import it into the media pool (`MediaPool:ImportMedia` through `fusion_run`) and pass its media id and pixel size. `frame` = the comp frame it starts to fade (a few frames before the statistic's word); `height_deg` = the PNG's height on the map.
3. Write the returned text to a `.setting`, paste it with the [bridge](../../../resolve-bridge/references/adding-nodes.md), connect group `<prefix>` to a free `SceneInputN` on `Map_3D_Scene`, then place its number with `frame + 19`.

## Rules

- Built only with `country_photo()`; MediaIn (media pool) only, never a Loader.
- Z 0.0077: under its number, above the labels and the paper.
- Tested 2026-12-07 in skill-tests / Country stats: same Shadow node and values as the original; pinned and scaling with the camera like the number; 4 nodes. The fade's mid-point brightness was not measured.
