# Fill (the flag inside the country)

Part of [Countries](../COUNTRIES.md). The default way a country appears: its flag, cut to its real shape.

**Made by:** the map app, in every package comp (`<CC>_Flag_...` stack). **Status:** app-made, not a function yet.

## Switch it on

- `<CC>_Flag_Color_Flag.Which = 0` shows the flag; `<CC>_Flag_Masked_On_Working_Canvas.Blend` = 0.75 on Esri
  satellite (see-through, user 2026-12-18), 1 on the flat Ivory Teal map (china sv usa); app comps start at 0.7.
- Flag every country the voice names. A neighbour shows only while the voice speaks about it.

## Fade in and out

See [fade.md](fade.md).

## Missing flag

- A country the package lacks comes from the app's country add-on ([map-generator rule](../../../../map-generator/SKILL.md#rules)).
- Example, china sv usa: `money_usa_center/images/flags/CHN_addon_b9.png` placed as in `fusion/addons/CHN_flag.setting`
  (plane T 4.7643/-0.0927, S 2.0247, Z 0.0062); fade it with a Merge Blend over a transparent 3840 canvas.

## Notes

- Looks transparent? Check Blend first; white flag areas can look like Ivory Teal land (Algeria).
- A tag over a flag = `pill` with text in the flag's colour ([labels](../../labels/LABELS.md)).
- Fix a wrong generated flag in the app too, not only in the comp ([map-generator](../../../../map-generator/SKILL.md)).
