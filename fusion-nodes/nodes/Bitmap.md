What it's for: extract an image channel as a mask.
Purposes: Masks and cut-outs

## Bitmap Mask (video 027, 14:55)

From the video:
- Bitmap outputs an **actual alpha mask**, not a black-and-white picture. An opaque source looks
  fully white with the default Alpha channel; choose a channel with useful image information.
- Demo trick: suppress reds and greens with Hue Curves before a saturation-based Bitmap to isolate
  blue clothing. The mask also catches blue reflections in glasses, which need the same recolour.
- A shape connected to Bitmap's mask input did not simply cut the head out in the demo; it added
  alpha instead. Do not assume this input behaves like a normal effect restriction.
- A flat Background merged through the clothing mask looked unrealistic. Channel Booleans with
  signed add kept more detail, but adding red to the original blue made purple: the original
  colour limits the result. A masked Color Corrector gave a closer colour match.
- Bitmap masks can be stacked. Connecting another mask exposes **Paint Mode**, allowing the
  masks to be added together.
- Demo trick: combine a red-channel mask and a softened luminance mask, merge the result with
  another copy of the footage, then offset that copy by a few frames for a doubled, washed-out look.
- A Bitmap wire automatically connects to a Merge's mask input. In the effect demo the speaker
  moved it to the foreground input instead.

For our comps:
- Untested: extract a mask from an icon's luminance when its source has no useful alpha.
- Untested: isolate bright map details for an effect without drawing a separate mask by hand.
