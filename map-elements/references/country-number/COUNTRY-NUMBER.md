# Country number

Part of [map-elements](../../SKILL.md).

## Definition

A statistic inside a country: a big white number with a small word beside it («722 الفاً»), soft black shadow, that rolls up into place through an invisible window right after the country's [photo](../country-photo/COUNTRY-PHOTO.md) has come in.
It lies on the map: it zooms and tilts with the camera like the country under it.

## Versions

| Name | Images | Definition | Reference |
|---|---|---|---|
| `white` | <a href="assets/white.png"><img src="assets/white.png" alt="white" width="200"></a> | White Tahoma Bold number, word at 0.3x, black shadow to the left, rolls up over 14 frames. Built 2026-12-07 | syria_v3.0 / Timeline 1 / world-map-white-blue.png (V2) / `lebanon_gr` ([original](assets/original_lebanon_gr.setting)); other originals: `original_*.setting` |
| `red-glass` | — | Large semi-transparent red number. Not built yet (refuses with an error) | same clip, `turkey_gr` |

## How to use it

Install Tahoma Bold for this style. Set `VIDEO_SKILLS_TAHOMA_BOLD` to the font file if Pillow cannot locate it.

1. Use [`country_number()`](scripts/country_number.py): `country_number(number, word, lon, lat, frame, end, prefix, window_deg=…, geo=…, k=…)`.
2. Read the shot: `frame` = the comp frame the photo has finished coming in (photo frame + 19); `lon/lat` = a spot on the photo's upper side, inside the country; `window_deg` = the number's height in map degrees, `0.175 × the photo's height_deg` keeps the original pair's proportion. Pass `geo, k` from `kit.map_geo.for_package` when the map is not the china sv usa world plate.
3. Write the returned text to a `.setting`, paste it with the [bridge](../../../resolve-bridge/references/adding-nodes.md) and connect group `<prefix>` to a free `SceneInputN` on `Map_3D_Scene`. Never edit its roll keys by script: regenerate it with a new `frame`.

## Rules

- Built only with `country_number()`; a style not in its STYLES raises an error.
- The number always follows its photo: the roll starts when the photo has finished.
- Z 0.0078: above the photo, the labels and the paper.
- Tested 2026-12-07 in skill-tests / Country stats: look within 1 px of the original (497×151 vs 496×150, shadow −62 px, mid-roll 364×72 vs 365×73); size follows the camera within 1 %, tilt follows the 10° roll; 7 nodes, 8.3 Mpx a frame.
