# Composite image (one picture for a big shape)

Part of [Countries](../COUNTRIES.md). For big composite shapes (the EU) where the app's stack is too heavy.

**Made by:** hand (Codex renders the PNG, `money_eu_image.py` builds the nodes; china sv usa, 2026-11-26).
**Status:** hand-made, one use.

- Why: the app's EU stack had 676 nodes and a blobby coast ("horrible, we can't work with it").
- One flag PNG cut to the full geometry (6144 px, `main/Aj+/maps/money/eu_flag/`) → 6 native nodes:
  Loader (`PostMultiplyByAlpha = 1`, else blue floods out) → BrightnessContrast Gain 0 (black) → ErodeDilate (Filter 3
  circle, **the one outline width control**) → flag over grown black → fade Merge → plane on the PNG's Mercator box.
- Follow the [texture limit](../../../SKILL.md#Rules).
