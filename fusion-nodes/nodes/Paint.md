What it's for: paint, clone and repair image details.
Purposes: Masks and cut-outs

## Paint - Part 1 (video 336, 21:21)

From the video:
- MultiStroke is the default. Many strokes share one modifier and are not individually editable; regular Stroke creates separate editable modifiers and can use much more memory.
- MultiStroke lasts one frame by default. Set Stroke Duration before painting to keep new strokes longer; the demo cannot change that duration on an already painted MultiStroke.
- Regular Stroke defaults to all frames. Limited Duration changes its span; typed values can exceed the slider. To animate its path, use Make Editable and then Animate so it appears in the animation editors.
- Clone MultiStroke uses Alt-click to choose a source. Clone polyline, ellipse and rectangle strokes remain editable, and Show Source exposes the sampled region.
- Freehand Draw Append can create hundreds of points. Reduce Points simplifies them while roughly preserving the curve. Done locks a polyline against edits; choosing a modify mode unlocks it again.
- Publishing a selected polyline point to IntelliTracker creates a tracker for that point. The demo leaves the footage connected to the tracker; disconnecting it stops the point following the track.
- Make Points Follow lets extra points follow nearby published points. Roto Assist helps draw a shape on the current frame but does not track it automatically.
- Grouping strokes lets them move, rotate or scale together and gives a way to attach otherwise non-animatable MultiStrokes to a tracker.

For our comps:
- Untested: clone out a distracting feature in source footage or a map plate before placing it in the comp.
- Keep railway routes in editable shape nodes; Paint's default one-frame, non-editable strokes are a poor match for reusable track paths.
- Untested: use editable strokes for a hand-drawn annotation, setting its lifetime deliberately before rendering.
