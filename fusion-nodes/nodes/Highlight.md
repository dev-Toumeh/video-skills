What it's for: generate highlights from bright image areas.
Purposes: Glow, light and shadow

## Highlight (video 045, 4:57)

From the video:
- Highlight creates **star-shaped highlights** from bright areas. The demo first connects a mask
  to the white input, then adjusts the luminance range and curve to reveal stars.
- The curve works on the midpoints of the selected luminance range; the speaker uses it with
  the low level to control which stars appear and how bright they are.
- The colour picker did not give a direct colour match in the demo. The RGB scales change the
  scale of the colour components, giving unexpected results; Alpha Scale changes alpha falloff.
- Demo fix: turn off **Merge Over**, blur the isolated highlights, and use them as the mask of
  a Background. Pick the colour on the Background, then merge it over the original footage.

For our comps:
- Untested: a brief star on a city dot or icon could mark an important moment. This is a sparkle
  effect; our existing border and track highlights use Glow for a different look.
