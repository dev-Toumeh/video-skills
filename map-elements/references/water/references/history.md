# Water history

Part of [water](../WATER.md).

- **2026-11-30, Egypt short:** hand-built `S1_Nasser`, `S1_Lake98`, `S1_Canal` (mask erosion, bright spillway). See [legacy](legacy.md).
- **2026-12-02, WaterRig v1 (Codex, gpt-6.2-sol):** NASA 2002/2012/2021 traces registered to the Esri plate; shapes
  morphed between dated distance fields. Review found: lakes grew as blobs from their middle, a seam where the
  western lake was split in two, image-fraction coordinates, flat overlay only, thin canal, Nasser rise invisible.
  It also crashed Resolve reading node images (now blocked by the bridge).
- **2026-12-02, flood-blue (Claude):** kept Codex's traces and controls; new engine: arrival fields from the inlet,
  one tool per lake group, lon/lat config, 3D plane, dry patch, rim. Fixes on the way: Loader paths must be absolute;
  the preview Merge links the group's inner `_Layers` tool; picture Loaders premultiplied; a lake node must not share
  the group's name; Codex's western split merged back (a split lake shows a straight shoreline). The blurry patch
  in the dry state is in Esri's own tile, not the rig.
