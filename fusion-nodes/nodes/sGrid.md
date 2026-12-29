What it's for: arrange repeated shapes in a grid.
Purposes: Shapes and lines

## sGrid (video 199, 7:02)

From the video:
- Repeats an incoming shape along X and Y with independent counts and spacing.
- The input can be a merged or Boolean-built design, so each grid cell can contain a compound shape.
- Shape output can feed Extrude 3D directly; the demo removes sRender and sends sGrid into Extrude 3D, then Merge3D and Renderer3D.
- Changes in the upstream shape branch update the extruded geometry. The demo adds a Boolean shape and an animated sTransform before the extrusion.
- The final example enables lighting and shadows in Renderer3D and uses spotlight plus ambient light to show the depth.

For our comps:
- Untested: make repeated vector markers or a decorative data grid from one editable design.
- Untested: Extrude 3D offers a route from a shape graphic to actual geometry when an ImagePlane3D is too flat.
