# Country stacks, flag fixes and borders

Part of [map-generator](../SKILL.md).

## Adding country stacks to an edited comp

- After adding countries to the package and generating the app comp, extract only the new country stacks to a `.setting`, preserving ISO prefixes and rescaling their plane transforms to the live plate with Coordinates above.
- Paste with `fusion_place_paste(item="<clip>", settings="@text:/path/countries.setting", connect=["<scene>.SceneInputN=<CC>_Plane"])`; use the bridge wrappers for layout and preserve existing live edits.
- When extending the clip, raise new Loaders' GlobalEnd / HoldLastFrame and check the [comp-size budget](../../new-project/SKILL.md#comp-size) first.

## Flag fixes and map border layer

- Fix generated flag problems in the map app too, so future comp versions keep the correction; the [element flag rules](../../map-elements/references/countries/COUNTRIES.md) describe the required appearance.
- For faint borders on Ivory Teal, render Natural Earth land borders per plate and put each image on a plane matching that plate's transform just above it; example Z values are world -0.0004, wide 0.0001 and detail 0.0003.
- Thicken borders with ErodeDilate and colour them with a Background; expose only `Borders_Color` and `Borders_Width` (X/YAmount about 0.0003), with other layers following by expressions.

- **Paste-ready flag addon for an existing 3D comp:** Edit scene → **Add country to this package** → Export flag addon, or `fusion.country_addon.add_country(package_dir, iso3, parts=None, show_frame=None)` / `POST /api/country-addons/<package>`; see [Add a country to an exported package](../../../map-generator/docs/REFERENCE.md#add-a-country-to-an-exported-package). Writes only addon PNGs/settings; returns placement and the original comp's first free scene input. Offline, no Resolve calls; verify the live scene input and alignment before pasting.
