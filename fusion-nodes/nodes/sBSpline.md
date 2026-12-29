What it's for: draw smooth vector shapes with spline points.
Purposes: Shapes and lines

## sBSpline (video 190, 4:23)

From the video:
- Uses one control point to influence the surrounding curve, instead of sPolygon's separate Bezier handles.
- It shares sPolygon's shape styling and border tools, but its output is a shape, not a mask. Render it through sRender.
- The demo checks the alpha channel to show the difference between Alpha and Opacity: Alpha changes the exported alpha alone; Opacity changes colour and alpha together.
- Alternate and Non-Zero fill methods help choose the filled regions of a self-crossing shape.

For our comps:
- Untested: useful for a smoothly drawn decorative route; retain sPolygon where exact rail bends already work.
- Check both colour and alpha when diagnosing a translucent shape.
