# Expressions, modifiers and macros

Notes from the uploader's subtitles of the "Learn Fusion" course
(https://www.youtube.com/playlist?list=PLdfMG4rf-dDIsjpR73KKUFL0UgQUEJknb).
**From the video** = what the speaker said or showed. **For our comps** = a judgement for our map
comps, untested unless it says so. The speaker sometimes reports bugs of his own setup; they are
marked as his.

## Ep 49 - Expressions (25:36)

From the video:
- Enter a simple expression directly in a numeric field with an initial equals sign, or right-click the control and select Expression. The separate expression field does not need that equals sign.
- Remove Expression clears an expression. Double-clicking a control to reset it can also remove existing keyframes, so use care when clearing a control.
- Modify With > Expression opens a larger modifier with separate expression controls, similar to Custom Tool; the episode mainly uses simple expressions instead.
- `time` means the current frame number. Dividing it by the desired frame span turns a large frame number into a useful normalized position.
- A point expression contains X and Y components. The demo uses time divided by 300 for X and time divided by 600 for Y to move diagonally at different rates.
- Node and attribute names are case sensitive. Use the expression pick whip to discover the actual attribute name instead of guessing from the visible label.
- Text's Line Spacing and Tracking labels do not directly match their internal attribute names in this example. Read the generated expression before reusing a name.
- Pin one node's Inspector and pick whip another node's Center to it. The generated reference links the second node's motion to the first.
- Publish both endpoints of a Polygon line, then pick whip each published point to a different dot's Center. The line stays connected as either dot moves.
- An expression on Styled Text can display the selected font name. The demo expands it to include sample text, the font value and the style value.
- Lua string concatenation uses `..`; a quoted `\n` adds a line break. The font/style readout uses the attributes' `.Value` values.
- For a complete turn over 300 frames, the demo calculates 360 ÷ 300 = 1.2 and multiplies time by 1.2. Double that rate for two turns or make it negative to reverse direction.
- Sine and cosine on the two position components create orbiting motion. Scale their range and add a center offset to keep the object inside the canvas.
- Equal normalized X and Y amplitudes look elliptical on a widescreen canvas. The speaker switches to a square canvas to make the demonstrated path look circular.
- Changing that canvas aspect also breaks the apparent alignment of the earlier expression-linked line; check coordinate spaces when linking graphics.
- The speaker warns that many expressions are evaluated every frame and can bog down a comp. He recommends simple keys or shared transforms when those are sufficient; he gives no timing benchmark.

For our comps:
- Untested: publish leader-line endpoints and link them to city dots and labels instead of manually matching their animation.
- Untested: review repeated expressions as one possible source of big-comp slowdown, then compare a keyed or shared-transform version.
- Untested: use pick-whipped names when scripting label controls, especially controls whose visible and internal names differ.
- Untested: keep canvas aspect consistent when expression-linked dots, labels and lines use normalized coordinates.

## Ep 51 - Modifiers (42:11)

From the video:
- Modifier choices depend on the control type: points, numeric values and text have different menus.
- Animating Center creates a Path modifier. The visible movement is Displacement along that path, rather than separate X/Y curves by default.
- Animate, Path and the Center keyframe button create the same kind of path setup in the demo. Connect its path to a Polygon's Polyline to travel along a drawn route.
- Publish exposes a point or value for another control's Connect To menu. Offset Position adds a separate correction and flip options to a connected position.
- Perturb supplies motion without manual keys, controlled by Strength, Speed and Wobble. Shake similarly supplies automatic motion with its own limits and Smoothness.
- A point Switch stores several positions. Animate its input selection to jump between those positions; add inputs when more locations are needed.
- A Tracker Position modifier on the same Transform that moves the tracked footage can produce confusing feedback in the displayed position. The speaker recommends a separate Tracker node for ordinary footage tracking.
- If a Center already has animation, the demo adds a second Transform before applying another position modifier.
- Vector Result uses a base position, Distance and Angle to make an object orbit another point without manually drawing the orbit.
- XY Path exposes separate X and Y animation curves in the Spline editor when independent axis timing is wanted.
- Numeric animation can use Bezier, B-Spline, Cubic or Natural Cubic splines. These appear as animation curves rather than extra visible Inspector modifiers in the demo.
- Anim Curves creates automatic animation over the comp. Change Scale and offset inside the modifier to control its range; choose easing such as Exponential, Elastic or Bounce for the motion shape.
- Calculation animates a result through two operands and an operation such as Add or Multiply. Coordinate Transform Position instead uses a dragged-in 3D Target Object; the demo drives 2D size from its position.
- Fairlight Animator is demonstrated on Size: drag the music from the Media Pool into its analysis source, then adjust scaling, offset and the Low Pass Filter to emphasize bass.
- The speaker finds Fairlight Animator/audio playback glitchy in Fusion. The Edit-page playback shows the intended beat-driven size animation more clearly; purging audio or RAM does not reliably clear his playback issue.
- Gradient Color can drive a numeric value over time. Set End Time to the actual range, then add black/white gradient stops to make the value shrink and grow.
- Probe samples an image channel to drive another value. Drag in the source image, choose the channel, and use either one pixel or a rectangle evaluated by Average, Minimum or Maximum.
- Resolve Parameter exposes a value for use in a macro's Edit/Cut-page controls. Text Scramble can limit its random letters to an entered character set.
- Text Timer can count down through keyed Seconds or display a timer/clock. Time Code has Drop Frames enabled by default in the demo; disable it when inappropriate for the project.
- For a clip-local Time Code readout, offset it by the clip's timeline start in frames; right-click the timeline counter and select Frame Number to find that value. For one continuous review readout, the speaker uses a Fusion composition spanning the whole project.

For our comps:
- Untested: use XY Path when camera-related 2D moves need independent axis curves, or Vector Result for a simple orbiting marker.
- Untested: try Anim Curves for reusable label entrances with bounce or elastic easing before hand-editing many similar keys.
- Untested: keep an Offset Position correction separate from tracked motion so later adjustments do not require rewriting the track.
- Untested: Fairlight Animator could drive a small highlight pulse from music; verify it on the Edit page as well as in Fusion.

## Ep 53 - Creating Your Own Fusion Nodes with Macros (19:10)

From the video:
- A macro packages several nodes into one reusable tool with selected Inspector controls, instead of exposing every internal setting.
- In the demo, arranging the source nodes left to right changes their order in Macro > Create Macro. The speaker uses this to control which exposed input comes first.
- Rename the macro before saving; that name is what the speaker later searches for with Shift Space.
- Select the external inputs that users need and rename them meaningfully, such as Input Key and Input Color.
- Do not expose every internal output. The demo leaves the Delta Keyer's already-connected output internal to the macro.
- Select individual controls to expose. The example includes the keyer's Background RGB picker and the Color Corrector's Hue and Saturation.
- Add Page creates a separate Inspector tab and lets it be renamed. Select the intended page before adding controls to it.
- Add Nest groups controls under a heading on the same page. Separators and spaces can also organize that page.
- Closing the macro editor prompts to save. Save in the offered Macros folder if the tool must appear in Shift Space searches; the transcript does not give the full filesystem path.
- The first macro fails when only its keying input is connected because its Color Corrector has no source image. Required internal nodes still need valid inputs even if only another branch is being viewed.
- The repaired version gives the Color Corrector a permanent input through a Merge with a transparent Background, then exposes that Merge's Foreground as Input Color.
- Test the macro with just Input Key connected before adding the color source. The repaired macro can show the key independently, then accept the second image for recoloring.
- A saved macro can be inspected as text. Main Input entries identify the connected source node and source input, helping diagnose incorrect input order.
- The speaker shows optional-input and minimum-value edits in the saved text as possible adjustments, but closes without saving that example. Treat those edits as unverified in this demonstration.

For our comps:
- Untested: expose a small set of label/counter controls under named nests to make reusable tools easier to operate.
- Untested: test each optional input disconnected before saving a template; a missing source deep inside the group can break the whole macro.
- Untested: check exposed input order and names when a reusable country tool connects to the wrong source.
