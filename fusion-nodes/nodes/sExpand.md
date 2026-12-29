What it's for: expand or contract vector shapes.
Purposes: Shapes and lines

## sExpand (video 200, 3:52)

From the video:
- Expands or contracts incoming shapes, including a merged set.
- The source shape's corner style still matters. Changing the expansion's corner style does not undo corners already rounded upstream.
- To retain sharp rectangular corners, the demo uses matching miter styles on the source and sExpand and raises the miter limit. A lower limit cuts the corners off.
- Bevel treatment at both stages can produce additional, unexpected bevels; check the source and expansion together.

For our comps:
- Untested: grow a vector silhouette for an outer edge or highlight before sRender.
- Check sharp railway bends if expansion changes their corners.
