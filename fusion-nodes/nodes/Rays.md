What it's for: cast rays from bright areas of an image.
Purposes: Glow, light and shadow

## Rays (video 048, 11:37)

From the video:
- Rays behaves like a modified zoom blur, radiating from a chosen centre to create light shafts.
- **Decay** sets ray length, but pushing it too far made the rays disappear. Adjust it together
  with Weight to find a usable length and falloff.
- Turn off **Merge Over** to isolate the rays. The node has no colour control in the demo;
  use the rays as a Background mask to colour them, then blur and merge them over the footage.
- Demo trick: a soft spline mask on the Merge keeps rays inside the curtain opening instead
  of spilling across the whole image.
- The speaker adds dust footage with Screen, slows it to match the slow-motion shot, and uses
  the same spline mask for the dust and rays. Lowering their blends keeps the effect subtle.

For our comps:
- Untested: isolated rays could accent an icon reveal after the map render. Use a mask to keep
  them away from nearby labels and counters.

### Map-comp lookup note (ideas untested unless marked)

- **Rays / Highlight have no colour control:** turn off Merge Over, use the result as a
  Background's mask, and colour the Background.
