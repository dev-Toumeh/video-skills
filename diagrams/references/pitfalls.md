# Pitfalls (each cost a round on china sv usa)

- **New clip for a diagram**: import a plain PNG (e.g. `ffmpeg -f lavfi -i color=c=0xD9D6D0:s=3840x2160 -frames:v 1`),
  `MediaPool.AppendToTimeline([{mediaPoolItem, startFrame, endFrame, trackIndex, recordFrame}])`, then
  `AddFusionComp()`. A still lands shorter than asked (120 f): extend with `SetRightOffset(GetRightOffset() - n)`.
  Extend an existing clip the same way (S1 board 93020 -> 93200); its loaders need HoldLastFrame 1000.
  **With handles** (plain Fusion clip, JOBS "Handles"): make it visible + 2 x handle long on a free track, build the visible
  content from comp frame `handle`, trim `handle` off each end (Left/Right offset), then `SetPosition` onto the visible range.
- **Paste "added nothing"** while the paper clip sits on V2: [adding-nodes.md](../../resolve-bridge/references/adding-nodes.md) "When it goes wrong".
- **Text+** in such a comp renders tiny in the centre unless Width 3840, Height 2160, UseFrameFormatSettings 0.
- **RectangleMask Height** is in image-height units; Width in image-width units.
- **Damascus** has no Latin letters, digits, brackets or dashes (boxes): Arial for those.
- A spline shared by several inputs in a .setting is duplicated on paste (`<Tool>_<Input>Blend` names): edit each.
- `c:BezierSpline({})` + SetKeyFrames leaves a stray key at the playhead: delete it or build the spline in a .setting.
- A paste cannot put a node **inside** an existing group: paste the whole group again.
- Journal `task` is limited to 120 characters (HTTP 400 "task exceeds 120 characters"); put the rest in `more`.
