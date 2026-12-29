# Glow highlight (outline draws itself on, with a glow)

Part of [Countries](../COUNTRIES.md). Template: [border_glow_highlight_v1.setting](../assets/border_glow_highlight_v1.setting)
(the user's `SAU_Border_Highlight_Group`, gulf_trains 2026-10-29).

**Made by:** the app's `<CC>_Border_Highlight_Group` (already in every app comp at Blend 0). **Status:** app-made, not a function yet.

- Key `<CC>_Path.WriteLength` (draws it on) and `<CC>_Merge.Blend`; add no nodes.
- "More glow, less width" (1024-px canvas): BorderWidth 0.0018 (neighbours 0.0014), inner Glow 0.85 / size 8 / Blend 0.45,
  outer 0.89 / size 28 / Blend 1. Glow near 0.95 turns into a solid band.
- Scale glow size and border width by main plane scale / this plane's scale (Turkey ×0.36, Jordan ×1.53).
- Not for tracks (a milky band): use the [running light](../../map-route-overlay/MAP-ROUTE-OVERLAY.md).
- A glow makes holes in flags behind it: see Transparency on the [main page](../COUNTRIES.md).
