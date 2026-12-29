What it's for: move, rotate and scale vector shapes.
Purposes: Shapes and lines

## sTransform (video 195, 3:43)

From the video:
- Goes before sRender and can transform one shape or a merged collection of shapes.
- The demo first animates two rectangles spinning individually, then adds sTransform after sMerge to rotate the pair together as well.
- Transform Axis is enabled by default. The speaker suggests disabling it if animation has axis problems, but does not demonstrate a fault or explain the behaviour further.
- Motion blur is enabled on sRender after the shape animation, rather than added to each rectangle.

For our comps:
- Untested: move or rotate a complete vector track decoration after sMerge while preserving its internal spacing.
- Untested: try sRender motion blur for fast animated shape graphics.
