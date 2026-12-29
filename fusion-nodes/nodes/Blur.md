What it's for: soften image detail and edges.
Purposes: Blur and sharpen

## Blur (video 051, 4:39)

From the video:
- **Fast Gaussian** is the default filter. The demo's Box blur gives visible lines around hair;
  Bartlett looks smoother than Box.
- **Multi-Box** has a pass count. More passes smooth the result; fewer look more like Box.
- The default clipping mode is **Frame**, setting the output domain of definition to the full
  image. Domain respects upstream domains of definition when applying the blur.
- Demo trick: mask the Blur with a Rectangle, then invert and soften the mask to keep the eye
  area sharp while blurring the rest.

For our comps:
- Untested: compare Multi-Box with the current blur on a 2D icon or counter shadow if it shows
  hard bands. Keep the separate 3D shadow plane in the masked-icon template.
- Untested: check clipping mode when a soft shadow or glow gets cut off at a layer edge.

### Map-comp lookup note (ideas untested unless marked)

- **Blur clipping mode:** Frame (default) makes the output fill the frame; Domain respects
  upstream DoD. Check it when a soft shadow or glow is cut off at a layer edge.
