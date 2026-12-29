What it's for: generate a 2D shadow from alpha.
Purposes: Glow, light and shadow

## Shadow (video 049, 9:50)

From the video:
- 2D drop shadow made from the **alpha** of the input image. Optional second input: a depth map
  that bends the shadow across a surface.
- Shadow Offset (move it), Softness, Colour, Alpha.
- **Light Position does nothing until Light Distance is above 0.** Its viewer gizmo shows up late
  (only after moving the values around a bit). Light Distance then scales the shadow like a
  point light (perspective shadow instead of a parallel offset).
- Z Map Channel: use the depth input's Z, or its R, G, B, A or **luma** as height. Luma of real
  footage works badly (dark eyes/lips read as "far"); a proper depth map (Depth Map node, near/far
  limits set) follows the shape much better.
- Output option **Shadow Only** shows just the shadow, to composite yourself.
- Demo trick: an inverted Rectangle on a Background as the caster gives a "barn door" light slit;
  blur the far part (Blur masked by a Bitmap from the depth map's luma, inverted) so light gets
  softer with distance; then lower the Shadow's own Softness so the near edge stays sharp.
  A Box blur looked better than Gaussian for this.

For our comps:
- For a 2D icon, label or counter text, one Shadow node (offset + softness, maybe Shadow Only into
  its own Merge) may replace a hand-built shadow branch (copy → colour → blur → offset Transform).
  The 3D masked-icon template uses its own shadow plane on purpose (it falls on the map in 3D);
  don't swap that one.
- To keep a template simple (see `keep-templates-simple`), prefer Shadow over a 3–4 node branch
  only after a side-by-side snapshot against the current look.

### Map-comp lookup note (ideas untested unless marked)

- **Shadow node** makes a 2D drop shadow from alpha. Light Position does nothing until Light
  Distance > 0. It could replace a hand-made shadow branch on 2D icons and labels; keep the 3D
  shadow plane in the masked-icon template.
