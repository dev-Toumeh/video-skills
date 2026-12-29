# Border highlight

Part of [Countries](../COUNTRIES.md). Group `<CC>_Border_Highlight_Group`.

**Made by:** the map generator (in every comp, off). **Status:** app-made.

The line around the country, used in most videos. A separate line, not the [vector borders](vectors.md):
`<CC>_Path` (PolylineMask, `Solid = 0`, BorderWidth 0.004, WriteLength draws it on) → coloured by `<CC>_Core` →
inner glow (Blend 0.55) and outer glow (0.3) → `<CC>_Merge` → layer 1 of [local elements](local-elements.md).
Off by default (`<CC>_Merge.Blend = 0`).

## Two looks

- **Bold black outline:** `<CC>_Core` black, glows off ([outline.md](outline.md)).
- **Glow:** draws itself on with a glow ([glow.md](glow.md)).

## Tested

2026-11-30 (Germany): switched on as generated (`<CC>_Merge.Blend = 1`, `<CC>_Path.WriteLength = 1`) it is a
**cyan glow around the mainland only**; the islands get no highlight.
