# Emblem flag (emblem on a solid field)

Part of [Countries](../COUNTRIES.md). For flags with an emblem on one colour: China, Vietnam, Turkey...

**Made by:** the map app (fixed 2026-11-26, china sv usa). **Status:** app-made, not a function yet.

- The emblem keeps its natural **small** size in the upper-left, fully inside the shape; the field colour fills the rest.
- Nodes: `<CC>_Flag_Field` (Background) → `<CC>_Flag_On_Field` (Merge) → `<CC>_Flag_Masked_On_Working_Canvas`, Center 0.5/0.5, Size 1.
- Why: stretching the flag over the whole box put China's stars in the Xinjiang tip. China: Size 0.64 × the old cover
  size, most upper-left spot inside the shape eroded ~6 px.
