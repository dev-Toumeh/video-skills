# Outline (bold black line around chosen countries)

Part of [Countries](../COUNTRIES.md). Like the user's reference clips `main/Aj+/maps/china-1.png`, `usa-1.png`.

**Made by:** the app's `<CC>_Border_Highlight_Group`, set by hand. **Status:** app-made, not a function yet.

- "Borders" means a bold black outline around the **chosen** countries only; others keep the map's thin borders.
  Look at the user's reference first.
- Set only the look, never bulk-copy another country's inputs (mask sizes differ per country):
  `<CC>_Core` RGB 0, `<CC>_Inner_Merge` / `<CC>_Outer_Merge` Blend 0, `<CC>_Path.WriteLength = 1`, `<CC>_Merge.Blend = 1`,
  BorderWidth = `0.0042 × USA_Plane scale / this country's plane scale`.
- Optional `<CC>_Flag_Border_Geometry` inputs stay empty; the general map border layer belongs to [map-generator](../../../../map-generator/SKILL.md).

## Extra parts (islands, Alaska)

- `<CC>_Path` traces only the main ring. One PolylineMask per GeoJSON ring above ~3000 km² in a `.setting`, pasted with
  `fusion_place_paste(..., connect=["<CC>_Path.EffectMask=<extra_mask>"])`; chain them; BorderWidth linked to `<CC>_Path.BorderWidth`.
- Ring points: `X = (wx - Tx) / S`, `Y = (wy - Ty) / (S × H / W)` for plane Translate T, Scale S, canvas W×H; world
  positions from [map-generator Coordinates](../../../../map-generator/SKILL.md).
