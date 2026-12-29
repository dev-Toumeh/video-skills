# Animation: Keyframe Editor, Spline Editor, paths, retiming

Notes from the uploader's subtitles of the "Learn Fusion" course
(https://www.youtube.com/playlist?list=PLdfMG4rf-dDIsjpR73KKUFL0UgQUEJknb).
**From the video** = what the speaker said or showed. **For our comps** = a judgement for our map
comps, untested unless it says so. The speaker sometimes reports bugs of his own setup; they are
marked as his.

## Ep 14 - Keyframe Editor (31:51)

From the video:
- After enabling animation with a parameter's keyframe diamond, changing that parameter at another time creates another key. The arrows beside the diamond jump to its previous/next key.
- Some controls animate automatically. Drawing the demo's Polygon at frame 32 creates a key there; changing its shape at frame 1 then creates unwanted shape animation.
- The small key marks in the time ruler are indicators, not draggable keys in the demo. Open **Keyframes** to move them.
- Expand a tool to expose its individual animated controls. Select keys across control rows and drag them together to change their timing.
- **Control+mouse wheel** zooms around the pointer; **Alt+mouse wheel** moves left/right. The fit button shows the whole range, and the zoom tool lets you draw a smaller area.
- **Animated** filters the tree to tools with animation. Even a tool with only one key qualifies.
- Sort by hierarchy, name, type or start time. **Show Only Selected Tools** follows the tools selected in the node graph.
- **Show Tools at Current Time** hides tools outside their active range. It glitches in the demo; saving and restarting is the speaker's suggested recovery for broken editor behaviour.
- **Create/Edit Filters** makes reusable tool-type filters. The demo excludes MediaIn, MediaOut, Saver, Loader and Merge tools; after editing a filter, it must be deselected and selected again to refresh.
- **Show Values** adds value rows under controls. Expand/collapse commands can open or close all the control rows together.
- Dragging a tool's range edge changes when it appears; dragging the middle of its bar moves its timing. Small arrows at the ends indicate content beyond the visible/global range.
- The numeric time field moves selected keys to an exact frame. **Time Offset** moves them by an amount; **Time Scale** changes their spacing and returns to **1** after applying the operation, so another entry scales again.
- The **Spreadsheet** lists key times and values and can add keys directly. The demo successfully edits blur values, but some existing path-displacement values refuse edits.
- If the Spreadsheet is empty despite selecting animated controls, the speaker suggests saving and restarting the project.
- Select several keys, enable **Time Stretch**, and drag its box to change their spacing together. This changes animation timing rather than retiming source footage.
- **Auto Snap** can be **None**, **Frame**, **Field** or markers. Field snapping uses half-frame intervals; None allows keys between frames.
- Right-click **Show Control Items** exposes animatable settings beyond the main controls, including settings such as motion blur.
- **Reset Trim** restores a tool's original range after it has been trimmed in this editor.
- Add markers and edit their exact times/names in **Show Marker List**. Marker visibility can be chosen for Spline and Keyframes; markers also appear on Edit, and Edit markers appear in Fusion.
- The demo displays an audio waveform in the editor, enlarges it with **Line Size**, and places hue keys at its beats.

For our comps:
- Untested: select a country's related label/icon keys and use Time Offset or Time Stretch to move a whole beat while preserving its internal timing.
- Untested: use Animated plus a tool-type filter to find the camera and label keys in the large comp; check numeric times in the Spreadsheet.
- Untested: mark narration beats on Edit and snap Fusion keys to them. Inspect Polygon creation time before drawing to avoid accidental rail or mask morphing.
- Untested: use the audio waveform for impact or counter timing, then review a cached preview for the actual motion.

## Ep 15 - Spline Editor (54:37)

From the video:
- Keyframes mainly edits when keys occur; Spline also edits their interpolation. For a motion path, a key added only to the displacement spline need not add a spatial path point; adding/moving the position in the Inspector creates a path point in the demo.
- A path's **Displacement** uses relative progress from **0** to **1**, rather than actual X/Y coordinates. Ordinary controls such as Soft Edge use their actual parameter values on the vertical axis.
- Right-click the viewer path and choose its polyline's **Convert to XY Path** for separate X and Y curves. In the demo, a leftover XY key cannot be removed until **Convert to Poly Path** is used.
- **Control+mouse wheel** zooms around the pointer, **Alt+mouse wheel** scrolls horizontally, and middle-button drag pans. Horizontal and vertical sliders or axis drags adjust each zoom separately.
- Spline normally lists animated controls. **Show Only Selected Tool**, tool-type filters and the one-tool selection mode reduce clutter; **Expose All Controls** reveals other animatable settings.
- A white check makes a curve visible and editable. The dotted state displays it without allowing edits; the unchecked state hides it. Curves can be given different colours.
- A locked path-displacement key can move in time but resist value edits. On the viewer path, its polyline's **Lock Points** can unlock it; relocking in the demo returns it to its original path value.
- If tangent handles are missing, use **Show > Show Handles**. Drag handles to adjust easing; **Smooth** resets the selected keys to a smooth curve after awkward handle edits.
- Press **T** to show/hide numeric **Ease In/Ease Out** controls. Ease Out is leaving a key; Ease In is approaching one. Select several keys to apply these values together.
- **Options > Independent Handles** lets the two tangent handles move separately. With it off, adjusting one moves its partner too.
- **Animate** uses the configured default spline type. Explicit **Bezier Spline**, or **Modify With > B-Spline**, **Cubic Spline** and **Natural Cubic Spline**, choose other interpolation types; the cubic demos need **Smooth** applied after making their keys.
- **Step In/Step Out** create stepped changes, and **Reverse** reverses the selected animation. Right-click **Ease** offers presets and a dialog for choosing and editing an easing curve.
- **Set Loop**, **Set Relative** and **Ping Pong** repeat animation, accumulate its change, or alternate its direction. Moving the loop's end key changes its speed; **Set Pre-Loop** applies the corresponding behaviour before the first key.
- **Duplicate > Loop/Relative/Ping Pong** creates a specified number of repeats, unlike the ongoing loop mode. **Gradient Extrapolation** continues the endpoint's gradient beyond the keyed section.
- Select keys before using **Time Stretch** to spread/compress their timing. **Shape Box** can also change their value range, move them together or skew their arrangement.
- The numeric controls edit time/value directly or by offset/scale. **T Scale** uses the playhead as its pivot: a key at 60 scaled by **0.5** moves to 30 with the playhead at 0, or to 45 with it at 30.
- **Copy Points** and **Paste Points/Values** transfer value animation to another control. The speaker warns this is unreliable for displacement paths with locked keys. **Export** can save samples, key points or all points; **Import Spline** loads saved data.
- **Reduce Points** offers a reduction dialog for dense curves. **Set Key Equal To > Previous/Next** creates a key with a neighbour's value; **Modify Only** helps prevent accidental new points while editing.
- **Lock Point Selection** keeps a selected set together for edits. **Save Current Selection** names a set for later recall; the demo needs a save/restart before selection recall works correctly.
- For a B-Spline, **Change Point Weight** changes a control point's influence. Holding **W** while dragging also changes its weight; this control is specific to the B-Spline example.

For our comps:
- Untested: select matching camera keys and apply numeric Ease In/Ease Out together, then review the full move; independent handles could help tune arrival and departure separately.
- Untested: use T Scale around a narration marker to compress or expand a move while keeping that pivot fixed.
- Untested: use Shape Box or value offsets for coordinated curve changes. Check which curves are editable before applying a bulk operation.
- Untested: reduce dense imported curves on a copy and compare the motion before keeping them. Watch for changed timing or overshoot around close map zooms.

## Ep 16 - Path Animation (29:09)

From the video:
- Animating **Center** or a pivot creates a spatial motion path that can be reshaped in the viewer. Width, height, angle and colour normally animate as scalar values instead.
- To use a separately drawn Polygon as a route, first remove its automatically created shape animation in the Inspector, then **Publish** its polyline data.
- On the moving object's **Center**, right-click **Path** to create a modifier. In that modifier, remove the initial shape-animation key, then use **Connect To > [published polyline] > Value** for the path shape.
- Animate the Path modifier's **Displacement**, with **0** at the route's beginning and **1** at its end. Publishing and connecting a shape alone does not make the object travel.
- A B-Spline can be published and connected through the same workflow. Editing that source shape changes the connected route.
- Ellipse and Rectangle mask nodes are not used directly as paths in this lesson. Instead, with a Polygon selected, right-click the viewer and use **Polyline > Create > Ellipse/Rectangle/Arrow**.
- The created ellipse is centred where the right-click occurred. Set its size in the creation control, then select and move its points if the centre needs correcting.
- A circle's Displacement can be looped in Spline after keying one lap. Moving the end key changes the lap duration.
- The circle demo adds **Trails**, adjusts Blur Size and Gain, then offsets X/Y to make the trail appear to drift into the distance.
- **Center > Modify With > XY Path** gives independent X and Y curves. Fusion Settings' point-animation default can be set to XY Path for future point animation.
- A scalar parameter can follow a path's progress: the demo connects Color Corrector **Hue** to **Path 1 > Displacement** so colour changes with the moving ellipse.
- Animate the Path modifier's own **Size**, **Center** or rotations as well as Displacement to create compound animation: the object travels along a route that is itself moving or changing.
- For a hand-drawn Paint route, use **Single Stroke**, then **Stroke Controls > Make Editable**, and publish the stroke. Connect the moving object's Path shape to that stroke's polyline value.
- Connect the object's **Angle** to **Path 1 > Heading** to face along the route. **Heading Offset** changes that orientation and can itself be animated for a leaning effect around curves.
- Path editing modes include append modes, **Insert and Modify**, **Modify Only**, and **Done**. Modify Only prevents new points; Done prevents editing the path.
- The path's polyline menu can copy/paste path points, paste with offset, close the route or **Edit Point** with numeric coordinates.
- The speaker warns that converting a B-Spline back to Bezier can sometimes remove points in his demo environment.
- Select the points before using **Shape Box** to reshape the whole route. A path with vertical extent gives the box room to work; turn Shape Box off through the same menu.
- **Show Point Numbers** identifies the start/end and displacement positions. Path colours and handle visibility can be changed to make the route easier to inspect.
- **Settings > Save As** on the shape node saves a reusable **.setting** path. Load it into another shape node; the recent-settings menu does not persist when opening a new project.

For our comps:
- Untested: publish a 2D route for a train or travelling highlight, animate Displacement for timing, and connect Angle to Heading for direction. Our sPolygon railway shapes use a different node system, so direct reuse of their data needs checking.
- Untested: drive a highlight's colour or another matching scalar control from the same Displacement so it follows route progress without a second set of timing keys.
- Untested: save common circle or curved routes as .setting assets, then use compound animation to place and scale them for different cities.
- Untested: use Modify Only or Done after finishing a route to avoid accidental geometry changes while editing nearby controls.

## Ep 17 - Fusion Animation (25:49)

From the video:
- The clock demo uses a **12-second** comp at **30 fps**. If using a different frame rate, change the frame numbers used for each second rather than copying them unchanged.
- It builds three concentric paths with **Polyline > Create > Ellipse**, using sizes **0.25**, **0.3** and **0.35**. It removes each shape's initial animation, publishes the shapes, and gives the paths clear names.
- Moving dots follow published circles through Path modifiers. Displacement **1 to 0** makes the demo circles travel clockwise instead of the default direction.
- A locked displacement key causes failed slider edits and unexpected new keys in the demo. The speaker clears the unwanted keys and unchecks **Lock Points** and **Lock Point Pairs** on the path before keying again.
- For the faster dot, keys at frames **0** and **30** define one lap per second. Selecting its keys with **Control+A** and enabling Loop repeats the lap through the comp.
- The circles initially start at 9 o'clock. A **Transform** set to **-90** after each dot branch rotates the result so the dots start at 12 o'clock, without editing the circular routes.
- Text numbers use **Layout > Center > Path**, linked to the middle circle. Copies of the Text node keep that path connection; change the text and Displacement to place each number around it.
- Rename the repeated Text nodes before editing their animation, so the matching entries can be found in Spline and Keyframes.
- Add markers at each second through **Show Marker List**. Double-click markers to jump to them, and disable **Enable Marker Grab** to avoid moving markers while editing keys nearby.
- Each number's **Shading > Opacity** is dimmed to **0.2**, jumps to full opacity at its beat, then fades back to **0.2** over the next second. A dim key one frame before the beat keeps the turn-on abrupt.
- Hold **Control** to select only the full-opacity key and the later dim key for smoothing. Leaving the earlier dim key out preserves the sharp turn-on.
- Add a final dim key before turning 12 on again, so it does not begin changing early through interpolation.
- A larger text callout animates colour, opacity, size and spin together. Copy the animated node for later callouts instead of rebuilding those parameter keys.
- In Keyframes, shift the copied text animations to start at **90**, **180** and **270** for the 3-, 6- and 9-second events. Moving the whole animation keeps its internal parameter timing together.
- Trails on the moving dots add fading motion history. The demo adjusts **Gain**, **Blur Size** and **Scale** separately on the copied trails for different looks.

For our comps:
- Untested: build one animated city callout, copy it, and move the whole set of keys to each narration marker in Keyframes.
- Untested: use a dim hold key one frame before a route beat, followed by a bright key and smoothed fade, for sharp highlight starts with soft exits.
- Untested: place repeated 2D labels around a shared circular path for a graphic insert. This lesson does not demonstrate keeping 3D label size constant with camera distance.

## Ep 48 - Re Timing in Fusion (19:45)

From the video:
- A retimed Edit-page clip opens in Fusion at its original source speed in the demo, even when Media Source says Timeline.
- Create a New Fusion Clip after retiming on the Edit page to bring the changed speed into Fusion.
- For a simple speed ramp, the speaker prefers Edit-page Retime Controls: add speed points, change segment speeds, and ease their transitions before creating the Fusion clip.
- TimeStretcher creates its initial Source Time key at the current timeline frame. Adding it away from the beginning can leave an unexpected initial key there.
- To play source frames 128–262 at double speed, the demo calculates 134 source frames ÷ 2 = 67 output frames, then sets Source Time 262 at output frame 195.
- Add further source-time keys to play the remainder. The result stops advancing beyond the last specified source time.
- Use the Spline editor to ease Source Time keys for smoother transitions between speeds.
- TimeStretcher's Flow mode needs an upstream Optical Flow node to calculate motion vectors. The demo gets smoother interpolation but much slower playback.
- Time Speed uses one overall factor: 1 is normal, 0.5 is half speed, and 2 is double speed. The speed control is not animatable in this demo.
- Time Speed can also use Optical Flow, but this adds processing cost.
- The Resolve Speed Warp effect gives cleaner slow-motion edges than the demo's basic Time Speed result. It has Faster and Better modes and does not take the separate Optical Flow node in this workflow.
- The speaker recommends Speed Warp for a single overall speed change in his comparison; it is also not animated as a speed ramp here.
- Stop Motion repeats frames to create stepped movement. Frame Repeat can be animated to change how strongly the shot steps over time.

For our comps:
- Untested: retime imported footage on the Edit page and nest it as a Fusion clip when Fusion optical flow makes the big comp too slow.
- Untested: inspect the initial TimeStretcher key's timeline position when a newly added PNG-loop retime starts at the wrong point.
- Untested: use Source Time easing for deliberate speed ramps, while checking loop boundaries for interpolation artifacts.
