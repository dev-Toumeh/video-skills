What it's for: move, rotate and scale content on a fixed canvas.
Purposes: Movement and transform

## Transform XF (video 108, 7:31)

From the video:
- Transform changes the content's size and position without changing the image resolution,
  unlike Resize and Scale. The speaker uses it for animation on a fixed canvas.
- **Reference Size** only changes the units shown for centre and pivot. It does not resize
  the image. Auto Resolution makes those references match the timeline dimensions.
- Place the pivot before rotating: a corner pivot makes the image turn around that corner,
  while a centred pivot rotates around the middle.
- Turning off **Use Size and Aspect** exposes separate X and Y size controls.
- Horizontal/vertical flips act on the image content; the centred rectangle demo initially
  gives no visible indication of the flip.
- **Invert Transform** inverts the combined transform, including centre, pivot, size and angle.
- **Flatten Transform** prevents the transform information from affecting later transforms
  in the chain.

For our comps:
- Our label templates depend on a fixed canvas and a centred internal pop transform. Untested:
  check Reference Size before treating an unfamiliar centre value as a real placement change.
- Untested: use a corner pivot for a 2D label entrance that opens from its attachment point.
- Untested: check transform concatenation before adding Flatten Transform to a template;
  keep the current sharpness and downstream movement in the comparison.
