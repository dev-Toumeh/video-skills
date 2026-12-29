# Z order, show/hide and write-on keys

## Z order and show/hide

- Drop-in effect (optional): parked under the map at Z −1 until its frame, then falls from its layer Z + 1.6 over 10 frames.
- Read the highest base-plane Z (paper and borders) in the comp first and place elements above it; Military has `Paper_Plane` at 0.006, so elements start at about 0.0068; anything with soft edges (glow, shadow, wake) instead goes through its own renderer (map-elements Rules).
- With a drop-in, no scale pop on top of it (`label.py` drops the pop when `drop=True`).
- Layer order low to high: plate, close-ups, country flags, borders/outlines, tracks/lines, dots, icons, labels; keep each layer above what is under it to avoid z-fighting. Gap at least 0.0004 between overlapping planes: 0.00001 between two countries made their border flash in the final render (0.00125 / 0.00185 fixed it).
- Example only, gulf_trains: satellite 0, detail 0.00025, close-ups 0.0005, flags about 0.00102–0.00107, lines 0.0019–0.002, dots 0.00207, trains 0.0025, labels 0.01; adapt values to the comp.
- To fade an element, put its picture in a Merge over a transparent Background and key Blend, never the plane's `MtlStdInputs.Diffuse.Opacity`.
- A country flag fades with its own Merge Blend (`<CC>_Flag_Masked_On_Working_Canvas`, [fade](../countries/references/fade.md)); for holes and halos follow [transparency sorting](../countries/COUNTRIES.md).
- **Circle under a moving group** (fleets): a circle PNG (30% fill, solid ring) on a plane inside the group, Z just under its
  items, so it moves with it; the group renders on its own renderer merged after the map; fade the circle picture with a
  Merge Blend linked to the group's fade; frame the shot so every circle is whole. Source: [history](references/history.md).
- A texture on its own `ImagePlane3D` is sized by its pixel width against 3840: a 1200-px tag canvas needs Scale × 3840/1200 for the planned width (Energy E2's tag first came out a third of the size).

## Write-on keys

- A rail reveal keys `<CC>_<Line>_Rail_Edge_<i>.WriteLength` with exactly two keys, 0 → 1, flat handles one third of the span; each branch starts and finishes on its own frames.
- To retime, map each branch's start/end to the new range, replace all keys in one call using the [keyframe API](../../../resolve-bridge/references/keyframes.md), then check there are two keys and about 0.5 at the midpoint.
