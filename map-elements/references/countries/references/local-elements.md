# Local elements

Part of [Countries](../COUNTRIES.md). Node `<CC>_Local_Elements_MultiMerge`.

**Made by:** the map generator. **Status:** app-made.

A MultiMerge just before the country's plane (`<CC>_Plane`). Background = the country ([flag or colour](flag-or-colour.md)).
Anything added here sits **inside the country**: it moves and scales with its plane.

- Layer 1 = the [border highlight](border-highlight.md).
- Add more layers for things that belong to this country only (a label, an icon, a pattern). The country name on its flag
  goes here as a plain 2D Text+ that fades with the flag ([labels](../../labels/LABELS.md) → Placement).
- Things that belong to the whole map go in the 3D merge (`Map_3D_Scene`) instead.
