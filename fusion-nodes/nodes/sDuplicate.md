What it's for: repeat shapes with offsets or along a path.
Purposes: Shapes and lines

## sDuplicate (video 198, 8:59)

From the video:
- The opening correction shows that Boolean operations on separately outlined shapes do not produce the desired outside outline. The demo starts from the original Boolean shape, feeds that into the outline branches, then combines their results.
- It merges that outline result over the original fill, keeping fill colour and outline treatment separate. Both outline branches need matching length and position changes.
- Use sDuplicate before sRender. The regular Duplicate works on the rendered image, not directly inside a shape branch.
- Duplicate Along Path distributes copies on a drawn curve, with Scaled, Absolute and Points path modes.
- Per-copy transforms accumulate. In the demo, the first copy rotates slowly while later copies rotate progressively faster.
- Axis Mode changes the rotation reference. Absolute exposes a pivot; the demonstrated Progressive setting sends copies far out of the shot.
- Animating path displacement moves the repeated shapes along the curve.

For our comps:
- Untested: test path duplication for evenly repeated sleepers or route dots before replacing existing railway geometry.
- Keep an eye on cumulative rotation and scale when a long set of copies drifts or spins unexpectedly.
- Untested: combine a filled badge first, then build its outside outline from that combined shape.
