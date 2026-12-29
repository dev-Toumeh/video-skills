# Speed, preview and cache shortcuts

Preserved from the former skill index. Ideas are untested unless marked. Read the relevant topic file for the full course notes.

- **Faster playback while working:** Control-drag on the time ruler sets a short render range
  (one camera beat). The playback area's right-click menu can turn off **High Quality** and
  **Motion Blur** for previews only (final render keeps them). **Auto Proxy** lowers detail
  while dragging a control. Frame step 4 or 8 for a quick look, back to 1 to judge easing.
  Fusion Settings ▸ Tweaks ▸ **Force Use Float 16 Textures** if the GPU struggles; 3D View ▸ grid
  anti-aliasing off. Soft shadows are expensive: refine them last. → performance-and-pipeline
- **Force Cache:** node context menu ▸ Modes ▸ Force Cache gives that node priority for RAM caching (star icon); see [node editor notes](viewers-and-node-editor.md).
- **Built-in disk cache (better than a Saver → Loader by hand):** right-click a node ▸ **Cache
  to Disk** ▸ Pre-render computes that branch once; any upstream change drops the cache by itself.
  The green bar under the ruler is the cache of the *viewed* node only: a green upstream node
  doesn't mean Renderer3D or MediaOut is cached. Right-click the memory readout ▸ Purge Cache.
  → performance-and-pipeline
- **Moving many keys (Keyframe Editor):** select keys across tools, then type **Time Offset**
  (move by N frames) or **Time Scale** (it resets to 1 after each use), or drag a **Time Stretch**
  box. The **Spreadsheet** shows and edits exact key times and values. Markers are shared between
  Edit and Fusion, and the editor can show the **audio waveform**: snap keys to voice-over beats.
  → keyframes-and-splines
- **Easing (Spline Editor):** press **T** for numeric Ease In / Ease Out on all selected keys
  (Ease Out = leaving a key). **T Scale** pivots on the playhead (key 60 × 0.5 → 30 with the
  playhead at 0, → 45 with it at 30). **Shape Box** scales or skews a group of keys. **Smooth**
  resets messed-up handles. **Independent Handles** splits the two handles. Set Loop / Ping
  Pong / Relative repeat animation; Gradient Extrapolation keeps going past the last key.
  → keyframes-and-splines
- **Paths:** a Path modifier's Displacement runs 0 → 1 along the route; connect **Angle** to
  **Path ▸ Heading** to face along it (a train or icon). Any number (for example a highlight colour)
  can follow the same Displacement, so there's no second set of keys. → keyframes-and-splines
- **Node editor:** **Paste Instance** makes linked copies (one edit changes all; Deinstance to
  break the link): shared glow or style settings across countries. Right-click ▸ Select ▸
  Upstream/Downstream picks a whole branch. **Bookmarks** jump around a big graph. Shift-drag a
  node onto a wire to insert it. → viewers-and-node-editor
- **Expressions:** use the pick whip to get the real (case-sensitive) control name, because visible
  labels differ (Text+ Line Spacing, Tracking). Publish a Polygon's two end points and link them to
  two dots: a leader line that stays attached. Many expressions are evaluated every frame and can
  slow a big comp. → expressions-modifiers-macros
- **Macros:** every internal node needs a valid input, or the macro breaks when an optional input
  is empty (fix: Merge with a transparent Background in front). Test with each optional input
  disconnected. In the saved text, MainInput entries show which input is which. Add Page / Add
  Nest organise the exposed controls. → expressions-modifiers-macros
- **Bit depth and channels:** a Merge's *background* sets its output bit depth. A Merge drops aux
  channels (Z, vectors), so Depth Blur after that Merge fails. Check the viewer's Channels menu
  at each step. → performance-and-pipeline

- **Archive footage and photos:** a label on moving footage: connect Text+ Layout position to a
  Tracker, then offset it with Text+ Transform (no stabilising needed for one label). Many graphics:
  Transform ▸ Steady Position/Angle/Size, build the graphics, then Transform ▸ Unsteady to
  restore the motion. Planar Tracker: Steady keeps a surface still, Stabilize only smooths jitter
  and keeps a pan. Mask out trains, people and shadows before tracking. A track made on 3840×2160
  footage puts a smaller PNG in the wrong place: Crop the PNG canvas to the footage size first.
  Repair: Frame Replacer for single damaged frames; Automatic Dirt Removal, Deflicker, Noise
  Reduction, Patch Replacer and Object Removal (all Studio, which we have). Cut-outs: try Magic Mask first,
  then hand roto with sparse keys and the tracked movement on a Transform after the mask.
  → tracking-and-footage, masks-and-compositing

