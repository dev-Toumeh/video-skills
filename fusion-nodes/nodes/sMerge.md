What it's for: combine vector shapes in connection order.
Purposes: Shapes and lines

## sMerge (video 188, 4:05)

From the video:
- Combines shape nodes before sRender; it is not a normal image Merge.
- The first connected shape is at the back. Later inputs stack above it, and one sMerge can accept many shapes.
- Reconnecting inputs changes the stacking order. The demo swaps shapes this way and warns that many connections can make the order confusing.
- The speaker suggests Override Axis for problems in large shape stacks, but cannot explain its exact operation or demonstrate a difference here. Treat that suggestion as unverified.

For our comps:
- Keep sleepers, rail edges, centres and running-light shapes in a deliberate order before sRender.
- Untested: for a confusing overlap, check the input order before changing the individual track shapes.

### Map-comp lookup note (ideas untested unless marked)

- **Shape nodes (our tracks):** sMerge stacks in *wire* order (first connected = back), unlike
  Multi-Merge's layer list. Overlapping semi-transparent sPolygons darken where they overlap;
  **Allow Combining** on both makes them one even colour (verified in the subtitles; worth testing at
  rail junctions). sOutline has no colour control and changes line thickness for everything
  after an sMerge; a short Length plus animated Position gives travelling fragments. Motion blur
  goes on sRender, not on each shape. sRender's Auto Resolution means the timeline size; turn it off for
  our fixed 3840×2160 track canvases. Shapes feed Extrude 3D directly (real 3D rails or markers).
  sDuplicate along a path could repeat sleepers or route dots. Shape offsets use 0 = centre, while
  masks use 0.5, 0.5: check this before linking a shape to a mask.
