What it's for: keep several editable masks and holdouts in one node.
Purposes: Masks and cut-outs

## MultiPoly (video 033, 11:14)

From the video:
- MultiPoly holds several Polygon and B-Spline masks in one node, avoiding long mask chains
  or a Multi-Merge full of separate masks.
- Unlike standalone Polygon/B-Spline nodes in the demo, a new MultiPoly shape does **not**
  animate automatically. Enable its keyframe button before changing it on another frame.
- Each shape has its own name and Paint Mode. Demo: subtract a nose shape from the glasses
  masks to create a holdout.
- Shapes can be duplicated and edited. The speaker duplicates one lip shape to make the other.
- **Split Here** moves a group of shapes into a separate node. The demo separates lips from
  glasses without redrawing them.
- Demo viewing trick: an empty Polygon with Roto Assist enabled shows the source while drawing.
  The speaker names it "viewer and delete" and disables it before splitting, then recreates
  the viewing helper where needed. Leaving it enabled caused viewing trouble after the split.

For our comps:
- Untested: keep related archive-footage masks and their holdouts together in one named list.
- Our railways use sPolygon/sOutline/sMerge/sRender. This demo concerns image masks; it does
  not show a replacement for that editable shape stack.
- Untested: when animating a MultiPoly cleanup mask, enable animation explicitly before
  spending time adjusting it across frames.
