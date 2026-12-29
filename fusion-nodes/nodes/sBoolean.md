What it's for: combine vector shapes with boolean operations.
Purposes: Shapes and lines

## sBoolean (video 196, 5:32)

From the video:
- Uses background as the primary shape and foreground as the secondary shape. Subtract removes foreground from background, so input order matters.
- Intersect keeps the overlap; Union combines the shapes; XOR removes overlapping regions. The demo checks alpha to show the actual cut-outs.
- Style Mode Keep preserves input styling; Replace uses the Boolean node's own style.
- The input shapes can keep animating while the Boolean result updates. Further sBoolean nodes can cut or combine that result again before sRender.

For our comps:
- Untested: construct a badge or cut-out marker from several editable vector shapes.
- Untested: combine overlapping route decoration into a silhouette before rendering.
