# Tracking, stabilising and repairing footage (archive material)

Notes from the uploader's subtitles of the "Learn Fusion" course
(https://www.youtube.com/playlist?list=PLdfMG4rf-dDIsjpR73KKUFL0UgQUEJknb).
**From the video** = what the speaker said or showed. **For our comps** = a judgement for our map
comps, untested unless it says so. The speaker sometimes reports bugs of his own setup; they are
marked as his.

## Ep 21 - Tracking with Point Tracker and IntelliTracker (27:53)

From the video:
- The Studio demo starts with IntelliTrack. The point tracker lets you resize the search area; IntelliTrack handles that search automatically.
- A completed track creates an editable polyline. Show its points to adjust individual positions or change the curve behaviour.
- Inspect an occlusion frame by frame. A track may continue without reporting an error and still slide; move the wrong points by hand.
- With Operation set to Match Move and foreground merged over background, the foreground follows the tracked movement but may need a Transform to line up with the feature.
- Alternatively, right-click a Merge's Center, use Connect To, and choose the track's position. The Tracker can stay disconnected from the image chain when only its data is used.
- If the target leaves the frame, track a nearby feature on the same plane, move the track's Offset onto the target, and connect Center to Offset Position.
- In the offset demo, using Match Move alone does not hold the replacement on the intended offset as well as connecting the Merge to Offset Position.
- For a small repair, make a Single Stroke clone in Paint, Alt-click the source, select the stroke and group it.
- On that group's Center, choose Modify With > Tracker Position. In Modifiers, drag the original media into the track source and track there; Paint can hold its own tracker.
- For stabilization, the demo uses Operation > Match Move with Background Only, then a Transform to enlarge the result and hide exposed edges.
- More tracked features can support a steadier result, but remove a feature if a person covers it and spoils its track.
- The demo also connects a Merge to Unsteady Position to put movement onto text; its poor tracks give a visibly weak result.
- For Corner Positioning, track four corners and assign Top Left, Top Right, Bottom Left and Bottom Right to the correct tracks. Crossed assignments flip the image and make an X-shaped overlay.
- Feed replacement footage into the Tracker's foreground input for the corner replacement. These image operations need the Tracker in the image chain.
- For a repair, Perspective Positioning first extracts the tracked painting into a steady rectangle. Paint on it, then copy the Tracker and change the copy to Corner Positioning to put it back over the original background.
- Track coordinates depend on image resolution. Connecting a small logo's Transform to a track made from larger footage gives a wrong position in the demo.
- Before that Transform, use Crop to make the logo canvas match the tracked footage; enable Keep Centered. The demo matches a 660 × 627 logo canvas to 3840 × 2160 footage.

For our comps:
- Untested: attach a station label or arrow to a visible feature in archive footage. Check occlusions and repair slipping points before judging the label.
- Untested: track a nearby wall detail and use Offset Position when the actual label location goes off screen.
- Untested: use Paint's tracker modifier for a small moving blemish; match the canvas resolution when a PNG icon lands in the wrong place.

## Ep 22 - Tracking with the Planar Tracker (14:42)

From the video:
- Start in Track mode before using the other operations. Draw a region around the surface to follow.
- The demo compares Point with Hybrid Point Area; the latter uses information across the selected area.
- Avoid a person or other object moving differently inside the region. Mask it out or redraw the region on the surface you need.
- Choose Motion Type from the actual movement. The demo uses Affine TRS plus shear for translation, rotation, scale and shear.
- For Stabilize, enable the components to smooth, including Scale if needed, then click Compute Stabilization.
- Add a Transform after stabilization and enlarge the image to cover exposed edges.
- For a paint repair, set the Reference frame with Set, track the surface, then change the operation to Steady.
- Paint the unwanted detail out in that steady view. Copy the Planar Tracker after Paint and enable Invert Steady Transform on the copy to restore movement.
- The restored image can look wrong by itself. Merge it as foreground over the original footage to see the repaired result correctly.
- The demo adds a separate Planar Tracker after that repair Merge to stabilize the finished shot.
- For a direct replacement, connect the replacement image and select Corner Pin, then position its corners on the surface.
- The speaker prefers Create Planar Transform for more freedom. Return to Track mode and click that button to make a separate node carrying the track data.
- Put the replacement through the Planar Transform before merging it over the original. Use Crop and Transform nodes ahead of it to adjust content, canvas and placement.

For our comps:
- Untested: track a station wall or sign as a plane to attach a caption or replace a surface detail in old train footage.
- Untested: use Steady > Paint > copied tracker with Invert Steady Transform for a moving surface repair, then stabilize the repaired shot separately if needed.

## Ep 24 - Tracking with the Camera Tracker Part 1 (28:50)

From the video:
- A camera solve gives a 3D camera and point cloud, allowing inserted objects to share the footage's parallax.
- Before tracking, exclude objects that move independently: the demo masks vehicles, birds and reflections in windows.
- Reflections and details seen through rails can slide or appear to move differently from the solid scene; inspect these even when the shot looks simple.
- To combine several exclusion masks, the demo connects them to Multi-Merge layer inputs, then feeds that result through a Bitmap into the Camera Tracker's tracking mask input.
- A Multi-Merge or Matte Control cannot connect directly to that tracking mask input in the demo.
- White in the tracking mask means track this area; black means ignore it. The demo inverts the Bitmap after building masks around unwanted objects.
- Check mask connections: dragging a Rectangle can connect it to the Multi-Merge's effect mask instead of a layer input.
- Animate the exclusion masks through the shot. Preserve useful stationary details while covering the moving material.
- Turn off the track trails in Options to make dense results easier to inspect.
- Lowering Detection Threshold and Minimum Feature Separation adds more tracks. The demo tries a threshold around 1–1.25 and separation 0.005; these are its example values.
- Enter known lens information in Camera. For the unknown stock drone footage, the speaker leaves the camera settings for the solver to estimate.
- Solve progress can reach 100%, return to zero and repeat. Wait for a completion or failure message rather than assuming that restart is a failure.
- The first solve error is 0.2539. The speaker aims around 0.2 or 0.1 for more demanding placement, while describing below one as usable for his purposes.
- Review track colours: green is good in the demo, with yellow, orange and red indicating poorer tracks. Select bad tracks and Delete, then Solve again.
- Check several frames: deleting a selected track removes it across its life, but other tracks appear on other frames. Play the shot to spot sliding tracks too.
- Removing poor and sliding tracks, then solving again, brings the demo error down to about 0.21.
- In Export, select Unaligned, pick one point for Origin and use Set From Selection. Select ground points for Orientation and use Set From Selection, then select Aligned.
- Export creates a 3D camera, point cloud, ground plane and Renderer3D. The generated ground plane may sit away from the selected points; its size and connection can be changed.
- Switch the 3D view to Perspective to inspect the cloud as scene geometry. The demo changes crosses to smaller points and uses the cloud to place a sphere on the ground.
- In the speaker's shadow test, hiding the receiving plane from the camera also hides its shadow. He suggests rendering separate shadows in another 3D program; this is a limitation of his demonstrated setup.

For our comps:
- Untested: use a camera solve for labels or 3D markers in moving station footage when parallax makes a simple 2D track insufficient.
- Untested: exclude moving trains, people, reflections and sky traffic before solving archive footage, then inspect tracks for sliding.
- Untested: keep the solved footage camera in its own shot setup; it supplies the photographed camera move rather than our designed map move.

## Ep 52 - Repair Footage, Replace Frames and Object Removal (30:00)

From the video:
- The speaker identifies the demonstrated Resolve repair effects as mainly Studio tools, while Repair Frame, Paint and Tween are Fusion tools available in the free version.
- Automatic Dirt Removal cleans the simulated film dirt as soon as it is connected. Adjust Repair Strength for the remaining marks; the speaker also uses it for small bugs crossing a shot.
- Chromatic Aberration Removal is demonstrated on coloured lens fringes. Adjust its colour controls while zoomed in to judge the edge repair.
- In Dead Pixel Fixer, draw a patch around a sensor defect. The demo uses an ellipse and Spatial patch type; several patches can cover several bad pixels.
- Deband reduces bands in the sky but softens detail, including clouds. Use its effect mask to limit it to the affected area rather than softening the whole shot.
- The Deband demo adjusts Threshold and tries Post Refine to recover detail, while warning that the result still becomes softer.
- Deflicker offers Time Lapse and Fluorescent Lights choices plus advanced controls. The demo's Fluorescent Lights setting reduces the smaller light flicker but does not remove the large changes.
- Dust Buster repairs a local problem on one frame: draw a rectangle over the defect and compare playback with the node disabled.
- With Frame Replacer, go to the damaged frame and enable Replace This Frame. Its selected method creates the replacement and the surrounding keys automatically.
- The Frame Replacer demo blends surrounding frames. The speaker also tries it deliberately on good footage to create an unusual transition effect.
- Noise Reduction's Threshold is raised to reduce visible noise in the example.
- Patch Replacer has a target to cover and a source to copy. A moving subject needs both positions to follow it.
- For Patch Replacer, the speaker prefers a separate Tracker made from the original footage; he reports unreliable positioning with the built-in Tracker Position modifier in this use.
- Connect Target Position directly to the completed track. On Source Position, add Modify With > Offset Position; in that modifier, connect Position to the same track, then adjust the offset to a clean neighbouring area.
- Repair Frame needs manual keys, unlike the automatic setup of Frame Replacer. Without them it keeps warping between neighbouring frames across the shot.
- At the bad frame, key the previous/next settings. One frame before it, disable Next so the bad frame is not sampled; one frame after it, disable Previous for the same reason.
- The Repair Frame example also enables Clamp Edges to fix warped image borders.
- For Tween, isolate the good frame before and after the defect as separate one-frame compound clips. Replace the damaged frame with a one-frame Fusion composition.
- Bring those two good frames into that composition and connect them to Tween's Image 0 and Image 1. Inspect the generated middle frame, use Clamp Edges for its border problems, and connect it to MediaOut.
- For Object Removal, connect footage and a mask covering the object; the demo tracks a plane, connects an Ellipse's Center to that track, chooses an Internal clean plate, checks Show Mask Overlay, then runs Scene Analysis. An External plate can instead enter the pink clean plate input; complex removals need more work than this small object against sky.

For our comps:
- Untested: try Automatic Dirt Removal, Deflicker and Noise Reduction on short archive samples, and mask Deband to skies so station and track detail stays sharp.
- Untested: use Frame Replacer for isolated damaged frames; compare its motion and edges with the surrounding train movement before accepting it.
- Untested: use tracked Patch Replacer or Object Removal for a small distracting defect, choosing a source or clean plate that matches the actual background.
- Untested: use manual Paint when an object is briefly hidden by grass or other foreground detail and a tracked repair does not hold.

## Ep 54 - Stabilizing Footage (18:53)

From the video:
- For one simple label, stabilization may be unnecessary: connect Text+'s Layout position to the track, then use its Transform X and Y to offset the text.
- For many graphics, the speaker builds them in a steady image, then restores the original movement to the complete result.
- One point track supplies X/Y stabilization. Two or more allow rotation and size changes to be handled too, including small zooms or focus breathing.
- Spread tracking features around the frame. Avoid moving leaves, a person's path, glare and changing shadows.
- Inspect the tracks and retrack a bad one with the other tracks unchecked, so the good tracks are left alone.
- A direct stabilization uses Tracker > Operation > Match Move > Background Only.
- For the two-Transform workflow, return the Tracker operation to None. Keep its original footage input connected even though it sits outside the main output chain.
- On the first Transform, connect Center to the Tracker's overall Steady Position, Angle to Steady Angle and Size to Steady Size.
- Choose the overall outputs without an individual track name; those combine the node's tracks.
- Build the graphics after that Transform. After all graphics, add another Transform connected to Unsteady Position, Unsteady Angle and Unsteady Size to restore movement to the combined image.
- For a planar solution, draw the surface region and make an animated exclusion mask over the moving person and her shadow.
- Connect that mask to the Planar Tracker's white Occlusion Mask input. The area inside it is excluded while tracking.
- The planar demo uses Hybrid Point Area and TRS plus shear, then checks that no track points appear inside the occlusion.
- The speaker distinguishes Steady, which tries to hold the surface still, from Stabilize, which smooths small jitters while retaining larger camera movements such as a pan or zoom.
- For the steady workspace, use Steady, build the graphics, then copy the Planar Tracker after them. Keep the copy in Steady and enable Invert Steady Transform to restore the original movement.

For our comps:
- Untested: build several station labels or repair overlays between steady and unsteady nodes, so they share one motion setup.
- Untested: exclude a passing train, people and their shadows from a planar track intended to follow a station wall or platform.
- Untested: try Stabilize for a calmer archive shot that keeps its pan; use Steady plus the inverse copy when the goal is a temporary workspace for compositing.
