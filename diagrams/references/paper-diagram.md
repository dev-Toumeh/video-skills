# Concept diagram on paper (White House, china sv usa V1 92327-92532, 2026-11-25)

Remake of a Canva animation: a cut-out in the centre, thin curved black lines going out to four rounded cards, one per
voice word. Clip `white_house_cutout.png` (a still with a Fusion comp), paper overlay on V2.

## Example assets
- **Cut-out** of the photo (`White House at Dusk.png` -> `white_house_cutout.png`): building, flag, trees and hedges
  only, clean decontaminated edges (no dark halo), original pixels, trimmed + 20 px margin, upscaled x2 (>= 3000 px).
- **Cards** `card_<name>.png` 1200x1200: one template for all four, dusty rose `#C9737A`, slightly torn hand-cut
  rounded edges, two pure black (#111) silhouette icons (upper-left and lower-right), no text.
- **Person peeking** (`trump_peek.png`): a real public-domain portrait (source URL + licence recorded), head and
  shoulders cut straight at the chest, colour-matched to the cut-out (cool dusk, a bit desaturated) - user: "should
  align with the White House design".

## Nodes (native)
- `Paper_BG` + `Paper_Vignette(_Mask)` -> `Paper_Merge` (Blend 0.45), values in SKILL.md.
- `WH_Merge`: cut-out centred, Size 0.47 -> 0.51 in 12 f (fade 0 -> 1 in 10 f), slow growth to 0.53 at the end.
- Lines: per card a `PolylineMask` (BorderWidth thin, Solid 0, `WriteLength` 0 -> 1 just before the card) on an ink
  `Background` -> Merge. Curves go from near the building edge to the card edge.
- Cards: Loader (HoldLastFrame 1000, Loop 0) -> Blur 12 -> 0 over 6 f -> Merge Size 0.30 -> 0.46 -> 0.433 (pop with
  overshoot, frames c0, c0+4, c0+7), Blend 0 -> 1 in 3 f. Corners at (0.86, 0.76), (0.14, 0.76), (0.86, 0.25), (0.14, 0.25).
- Labels: Text+ (Width 3840, Height 2160, UseFrameFormatSettings 0) Damascus Bold 0.042, ink 0.11, **under the card**
  at y - 0.165, Blend 0 -> 1 from c0+2 to c0+6.
- Peek gag: person Merge **behind** the building (Background chain: paper -> person -> building), Size 0.17, Y rises
  from behind the roof with a small overshoot, looks left/right (Angle 0 -> 7 -> -7 -> 0), ducks before the next card.
- `Camera_Move` (Transform) at the end of the chain: slow zoom/pan through the whole clip (always movement).

## Corrections from the user
- Elements on the wrong word ("weapons shown wrong timing"): re-time each card to its word.
- Movement between beats (92374-92442 was static): add the camera move.
- Sound: simple; a military sound for the weapons card; one effect per moment.
