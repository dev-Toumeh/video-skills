# Masks, mattes, compositing and vector graphics

Notes from the uploader's subtitles of the "Learn Fusion" course
(https://www.youtube.com/playlist?list=PLdfMG4rf-dDIsjpR73KKUFL0UgQUEJknb).
**From the video** = what the speaker said or showed. **For our comps** = a judgement for our map
comps, untested unless it says so. The speaker sometimes reports bugs of his own setup; they are
marked as his.

## Ep 29 - Working with Mattes (13:23)

From the video:
- The speaker treats mattes and masks as alpha sources; Fusion's category names do not limit what an input can accept.
- Stock footage can include alpha. For still images, use a format supporting alpha and explicitly export it from the source application.
- Viewer Options > Checker Underlay reveals transparency that otherwise appears against black.
- Delta Keyer creates alpha from a selected screen color; Magic Mask creates a tracked subject matte from a selection.
- Bitmap can derive a matte from a chosen image channel. The demo selects Saturation and adjusts Low and High to isolate an area.
- An Effect Mask input accepts an alpha source regardless of whether it came from a drawn mask, keyer or Magic Mask. The demo limits a Color Corrector this way.
- To combine mattes with Channel Booleans, use Add, set RGB to Do Nothing, and add Alpha Foreground to Alpha Background. Repeat with another node for a third matte.
- Matte Control can also combine them: enable Combine Alpha and select Add instead of Copy.
- Combining in Matte Control lets one set of blur, Contract/Expand, Gamma and Threshold adjustments affect both mattes together.
- MediaOut passes the resulting alpha to the Edit page; delivery still needs a format supporting alpha and the correct export settings.

For our comps:
- Untested: combine several highlight mattes before one shared edge adjustment to reduce repeated controls in a country branch.
- Untested: use Bitmap's channel choice when an icon or overlay arrives without useful alpha.

## Ep 30 - Working with Masks (21:25)

From the video:
- Moving a mask between a source image and a Merge can change its apparent shape when their resolutions differ. The demo crops a 4096-wide source to match the 3840×2160 background first.
- Channel Booleans can subtract one mask from another. In this demo, the speaker checks Subtract and Negative to get the desired result rather than assuming either always matches.
- In Matte Control, Combine Alpha > Subtract removes the foreground mask from the background mask.
- Text can feed an Effect Mask input. The demo types “smoke” to reveal footage inside letters, then inverts the mask in the receiving node's Settings.
- For a tracked garbage matte, track visible subject details and place each track's Offset Position outside the subject where the mask point should sit.
- The speaker keys the track offsets at the beginning and end because their behavior can be finicky.
- Publish a selected polygon point through Polyline > Publish > Publish Points. The speaker publishes points individually to keep their order clear.
- Connect each published point with Connect To > the tracker > the relevant track > Offset Position.
- On first playback after connecting the points, tracker data is written on every frame. Untracked points also acquire per-frame animation data in this demo.
- Animate points that must remain manually controlled before publishing and connecting the tracked points. Otherwise later corrections may require editing every frame.
- Multi-Poly paths do not animate by default. A red path is unanimated; right-click its control and choose Animate, after which it turns green and can be keyed.
- Each new path inside Multi-Poly needs its own Animate step. Use separate named Multi-Poly nodes for garbage and solid mattes; F2 renames the node.
- The solid-matte example draws paths over unwanted transparent holes inside the subject, while the garbage matte removes unwanted outside areas.

For our comps:
- Untested: match mask and image resolution before diagnosing a shifted country highlight or icon cutout.
- Untested: use one named Multi-Poly for several animated cleanup areas to keep the graph smaller.
- Untested: the warning about per-frame tracker data matters when editing many keys; finish manual mask-point animation before connecting tracked points.

## Ep 32 - Compositing (12:59)

From the video:
- Plan the foreground shoot around the intended background lighting. The speaker's mismatched stock clips need extra correction because they were not shot together.
- The demo starts with a Delta Keyer result and a Polygon garbage matte, then layers the subject over the background with Merge.
- Warm the subject's midtones and highlights to match the environment; zoom in to compare contrast between foreground and background details.
- Mask the Color Corrector to the subject when increasing contrast would otherwise affect unwanted areas.
- Resize a dust clip to the composition first, then Transform it to place it and hide its lower edge.
- Use Merge's Apply Mode > Screen for dust footage on black, then lower Blend so the dust stays subtle.
- Place separate dust passes behind and in front of the subject to create depth. The demo also gives a foreground dust pass a brown tint.
- After matching individual elements, apply a final Color Corrector to the whole composite for a shared look.
- The demo finishes with Cine Focus and Film Look Creator, reducing their strength where the default treatment is too strong.

For our comps:
- Untested: match imported icon colors and contrast to the satellite plate before applying a shared final grade.
- Untested: a restrained dust or haze layer behind and in front of map elements could add depth on an atmospheric sequence.

## Ep 37 - Vector Graphics (15:13)

From the video:
- Shape tools cannot feed an ordinary Merge or Background mask directly. Convert them with sRender, then use the rendered output as an image or mask.
- The vector viewer stays clean when zoomed, but sRender rasterizes the result, so pixel aliasing returns at its output resolution.
- The speaker says the shape system uses less RAM and runs faster than building equivalent graphics from masks and Background nodes; no measured benchmark is given.
- sBoolean is different from Channel Booleans: the demo subtracts an ngon from a star to punch a hole in vector geometry.
- After sBoolean, the result uses that node's Style color, rather than retaining the star's original color. Set the color on sBoolean itself.
- Change Style can recolor a single branch; placing it after the shape merge recolors everything upstream together.
- In the duplication demo, Time Offset jitter gives copies different animation timing, while X and Y jitter randomize their locations.
- sGrid instances the animated design across a grid; the demo remains fast with many copies. Adjust source size and offsets to fit the cells.
- The separate sJitter can offset individual components of a merged design. Its Random Jitter behavior can pull the actual vector points apart.
- A hole made with a second animated shape needs matching animation if it should rotate with the outer shape.

For our comps:
- Untested: keep repeated route graphics as vectors until their final sRender, then compare memory and playback with raster alternatives.
- Untested: use sBoolean's own Style controls when a cutout highlight unexpectedly becomes white.

## Ep 47 - Paint Nodes (17:00)

From the video:
- Paint requires an image to paint on and outputs that image with the strokes. Mask Paint creates only a mask and works with alpha.
- Multi-Stroke is the default in the demo. Strokes start at the current playhead frame and last for their Stroke Duration; a stroke made halfway through the clip will not appear at its beginning.
- Set Multi-Stroke's duration and brush controls before drawing. Changing them afterwards does not change the existing strokes in the demo.
- Multi-Stroke's existing strokes cannot be edited through the modifier controls in the same way as Single Stroke.
- The speaker sometimes replaces a Paint node when clearing strokes and modifiers leaves glitches; refreshing it does not always clear them in his demo.
- For a quick moving repair, set a short Multi-Stroke duration, select Clone, Alt-click a clean source and paint the target.
- The handle-removal example uses two-frame strokes. Step forward twice with the arrow keys, paint again, and continue through the required range.
- For a tracked repair, use Single Stroke, clone the detail out, and track the original footage with a separate Tracker.
- In Paint's Modifiers, find the stroke and connect its Center to the tracked position. Adjust the connected position's offset there to put the stroke back over the target.
- Each repair stroke can follow a different track. Disable completed tracks before tracking another detail so they are not recalculated.
- Single Stroke defaults to All Frames in the demonstrated stroke controls. Limited Duration creates an editable end key.
- Select that stroke in Modifiers to change its duration later; the end key moves when the duration changes.
- Single Stroke also allows later changes to brush size, softness, type and colour, plus animated Write On and Write Off.
- A Blur after Paint blurs the original footage too, because Paint outputs the full image. Merging that branch does not isolate the strokes.
- To process only a drawn mark, draw it in Mask Paint, use it to mask a coloured Background, and blur that separate branch before merging.

For our comps:
- Untested: use short Multi-Stroke clones for brief defects in archive shots, and tracked Single Strokes for a persistent moving blemish.
- Untested: if a repair appears only briefly or starts late, check stroke mode, creation frame and duration before investigating the track.
- Untested: draw an annotation with Mask Paint on a separate Background branch so its blur or glow can be adjusted without softening the train footage.

## Ep 55 - Fixing Mattes and Masks (16:40)

From the video:
- Inspect the alpha channel when comparing extraction methods. The demo tries Bitmap Luminance, Luma Keyer and Magic Mask on the same face.
- Even Magic Mask leaves small eye holes and flickering in the example; an automatic extraction still needs a cleanup pass.
- Build a compound matte by taking the keyer's result as a Multi-Merge background and adding shapes over missing opaque areas.
- Work from large, easy defects toward smaller ones. The speaker starts with the mouth, then nose and eye details.
- Name each track for its feature before tracking, because the cleanup will contain several tracks.
- Connect an Ellipse's Center to the relevant track's Position, then size it to cover the defect.
- A track on the upper lip does not put the patch at the mouth center. Add a Transform and Modify With > Offset Position for a separate correction.
- Pin the offset modifier while viewing the shape or combined matte, then key corrections where the tracked patch starts slipping.
- Inspect large movements first, then refine smaller gaps. The correction need not make attractive motion as long as the patch remains hidden inside the final opaque matte.
- A second nose patch needs little or no offset animation when its track and size already cover the missing area.
- For eye cleanup, track a stable corner rather than the eyeball: blinking and eye movement can lose the track.
- Use additional small patches for eyelashes, eyebrows or ears left outside the first patch. Check the combined alpha during playback for remaining holes.
- Rename cleanup shapes as well as tracks so each patch remains identifiable as the matte grows.

For our comps:
- Untested: repair holes in an extracted icon or moving overlay with small local patches rather than changing the entire extraction.
- Untested: keep patch correction keys in a separate Transform and name each patch by purpose to make the graph easier to maintain.

## Ep 56 - Rotoscoping (31:15)

From the video:
- The speaker treats hand rotoscoping as a last resort because precise masks can require many corrections. His transparent-cape example needed a separate body outline when a normal key could not preserve the cape correctly.
- Try Magic Mask first where it fits. In the bridge example, he selects Better instead of Faster, tracks forward, then inspects alpha closely and finds areas still needing repair.
- Match the working image size before making masks and tracks. The bridge demo uses Resize to 3840 × 2160; its Tracker takes that resized image rather than the original.
- For hand work, show a coloured Background with reduced alpha over the footage as a clear mask preview.
- Start on the intended first frame: creating a Polyline adds a shape key at the current frame.
- Add points outside the image and close the mask outside the frame, leaving room for the outline to move on and off screen.
- For simple motion, shape the mask at the beginning and end, then correct near the middle. Keep halving the intervals that still need correction.
- Play the result and add keys only where needed, rather than starting with a correction on every frame. Hide handles temporarily to reduce visual clutter.
- A track can catch on a repeated line instead of the intended feature; the demo abandons one bad bridge track rather than using it to drive the mask.
- Publishing a Polyline point and connecting it directly to a track writes keys on every frame in the demonstration, affecting later editing of the whole outline.
- With those dense shape keys, correcting another point on one frame leaves the next frame unchanged. Automation can therefore create more hand work than a sparse manual animation.
- Roto Assist uses the image to find nearby edges and helps place points onto them. Its distance is adjustable; the demo shows four pixels.
- For the eye example, track the eye corners, which follow the head, rather than a detail that moves independently during a blink. Name the left and right tracks clearly.
- Use enough mask points to describe the shape, but remember that every extra point adds work when animating it.
- Instead of connecting the mask's own Center to the track, add a Transform after the mask and connect that Transform's Center to the track position.
- Add a second Transform to offset the tracked mask back over the eye. Hold Control for small positioning movements in the demo.
- This lets the track carry overall position while the Polyline keeps sparse keys for the changing eye shape.
- Before altering a blink, add Shape Animation keys just before it starts and after it finishes. These hold the open-eye shape outside the blink.
- Set the closed-eye shape, then correct between the keys as needed. The speaker suggests opacity or blend animation to remove the mask fully when the eye closes.
- Hold Control while moving a curve handle to move one handle independently. Feed the finished transformed mask into the Merge's effect input for the replacement effect.

For our comps:
- Untested: try Magic Mask for a train, person or station cutout, inspect its alpha, then hand-correct the areas it misses.
- Untested: for archive cutouts, track overall movement through a Transform after the mask and keep shape keys sparse for wheels, people or other changing outlines.
- Untested: use the halving workflow for moving masks around war damage or foreground objects; begin with the main poses and refine only the intervals that fail.
