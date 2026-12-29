What it's for: draw smooth masks or Polygon outlines for cut-outs and reveals.
Purposes: Transitions and reveals · Masks and cut-outs

## B-Spline and Polygon Mask (video 032, 21:22)

From the video:
- Polygon uses Bezier handles; B-Spline has no handles. Hold **W** to adjust the sharpness of
  selected B-Spline points.
- **Fill Method** changes how a self-crossing shape fills its overlapping areas.
- The finished/done button prevents accidental point edits. It is not a toggle: choose an edit
  mode again to resume editing. Modify Only also prevents accidental new points.
- **Reduce Points** is useful after drawing a spline freehand. It removes extra points while
  preserving the shape, so the result may keep more points than the number requested.
- Publishing a point exposes its position for other nodes and modifiers, including a tracker
  or Shake. The speaker could not find how to remove published points and replaced the node.
- Double-line mode lets you edit the border separately; **Tab** switches between the lines.
- Onion skinning can show previous and next shapes in different colours to help with animation.
- **Roto Assist is Polygon-only.** It finds nearby image edges, but does not track through time:
  the points still need animation. It works on the points, not their handles.

For our comps:
- Untested: Reduce Points could simplify a hand-drawn country outline before animating its reveal.
- Our moving-icon template already shares a published path. Untested: published mask points could
  provide extra attachment positions, but check their animation before using them.

### Map-comp lookup note (ideas untested unless marked)

- **Reduce Points** (Polygon/B-Spline) simplifies a freehand outline but keeps the shape.
