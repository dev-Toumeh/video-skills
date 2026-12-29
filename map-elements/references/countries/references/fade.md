# Fade in and out (the flag)

Part of [Countries](../COUNTRIES.md). How a country's flag appears on its word and disappears after.

**Made by:** the map app (the node already exists in every package comp). **Status:** app-made, keyed by hand.

## How

- Key **`<CC>_Flag_Masked_On_Working_Canvas.Blend`**: 0 = no flag, 1 = solid flag. It is a Merge of the flag over the
  transparent `<CC>_Canvas`, so Blend fades the picture; no new node is needed.
- Fade in over the ~10 frames before its word (or its first own element) and end on **0.75** on Esri satellite (user 2026-12-18), **1** on the flat Ivory Teal map (china sv usa).
- Fade out the same way, 1 → 0.

## What it does not fade

- Plain-colour mode (`<CC>_Flag_Color_Flag = 1`) bypasses this node.
- The border highlight has its own fade (`<CC>_Merge.Blend`), so flag and highlight can be timed separately.

## Older comps

gulf_trains used a hand-added `<CC>_Flag_Fade` (BrightnessContrast after the MultiMerge, fades everything including
the highlight). Keep it where it exists; don't add it to new comps.
