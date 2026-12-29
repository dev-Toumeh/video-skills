What it's for: combine mattes and clean up cut-out edges.
Purposes: Masks and cut-outs

## Matte Control (video 063, 13:07)

From the video:
- Demo problem: a red dress against orange leaves could not be isolated with one clean key.
  A hue-based Luma Keyer supplied most of the mask; a Chroma Keyer filled darker dress areas.
- Matte Control combines channels and lets you clean up the combined matte. The default
  **Combine Op is Copy**, copying foreground to background; use Add to add the two channels.
- Unlike simply combining images with Merge or Channel Booleans, Matte Control also has
  **Solid Matte** and **Garbage Matte** inputs, plus matte contraction/expansion and cleanup.
- **Post Multiply Image** needs care: the demo's two keyers already post-multiplied their
  outputs, so the speaker leaves this off rather than multiplying again.
- **Fringe Gamma** can change the colour image without an obvious change in the alpha viewer.
  Check the colour output before leaving a seemingly ineffective value in place.
- The combined matte masks a Color Corrector on the original footage. An animated Ellipse on
  a later Merge then controls the fade between the original and recoloured dress.
- The speaker treats this as a proof of concept first. The original footage has a halo around
  the dress, and the rough result still needs edge and skin cleanup.

For our comps:
- Untested: combine several masks for a difficult archive-footage cutout, then clean the result
  in one node before placing it in the map video.
- Untested: if an icon edge changes unexpectedly, check the colour image as well as alpha and
  avoid a second post-multiply after an upstream keyer.
