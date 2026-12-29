What it's for: set an image's pixel dimensions.
Purposes: Movement and transform

## Resize (video 106, 4:44)

From the video:
- A new Resize defaults to the timeline resolution. Inserting it on the smaller input fixes
  the demo's mismatch without guessing a Transform scale.
- **Auto Resolution** restores the timeline dimensions after manual changes.
- **Keep Frame Aspect** preserves the original frame proportions while resizing.
- The speaker advises against animating Resize because it changes the actual image resolution.
  Use Transform to animate the image's apparent size instead.

For our comps:
- Untested: normalize archive-footage dimensions before a Merge or Dissolve.
- Our track renders use explicit canvases, sometimes different from the portrait timeline.
  Untested: check the target dimensions before accepting Resize's timeline default.

### Map-comp lookup note (ideas untested unless marked)

- **Resize/Scale change real resolution; Transform doesn't.** Never animate Resize. A Crop on a
  Merge's *background* changes the whole merge output size.
