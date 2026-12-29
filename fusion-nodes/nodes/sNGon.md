What it's for: create regular vector polygons.
Purposes: Shapes and lines

## sNGon (video 192, 7:03)

From the video:
- Generates regular multi-sided shapes, including triangles, pentagons and octagons.
- A partial border has cap and end-style choices; the demo shows flat, rounded and flat-centred ends.
- The demo publishes an sEllipse's width and height and connects an ordinary Ellipse mask to them, so the soft alpha mask resizes with the shape.
- Their positions do not connect in the same simple way: shape offsets use zero at the centre, while the mask uses 0.5, 0.5.
- The same width/height link does not transfer correctly between the demonstrated rectangle shape and Rectangle mask because their proportions differ.
- This soft mask creates an alpha gradient, not a colour gradient inside the shape.

For our comps:
- Untested: use a regular polygon as a badge behind a city label.
- For a shape-plus-mask setup, check coordinate conventions and proportions before linking controls.
