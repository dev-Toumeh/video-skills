# Performance, caching, pipeline, resolution and bit depth

Notes from the uploader's subtitles of the "Learn Fusion" course
(https://www.youtube.com/playlist?list=PLdfMG4rf-dDIsjpR73KKUFL0UgQUEJknb).
**From the video** = what the speaker said or showed. **For our comps** = a judgement for our map
comps, untested unless it says so. The speaker sometimes reports bugs of his own setup; they are
marked as his.

## Ep 03 - Fusion Settings and Preferences (28:30)

From the video:
- Many Fusion Settings changes only appear after **Fusion > Reset Composition** in the demo. Reset deletes the comp's nodes and leaves MediaOut; test defaults in an empty comp.
- Viewer, node editor, Spline and Keyframes context menus can override the matching Fusion Settings preferences. The speaker finds several preferences unreliable in Resolve.
- If **Render All Savers** stays grey despite a Saver being present, the demo fixes it by turning **Show Toolbar** off and on.
- In **3D View**, disabling **Grid Anti-aliasing** can reduce the load of displaying the grid.
- **3D View** also has near/far plane settings for the views, including orthographic views, plus grid spacing, units and scale defaults.
- **Defaults** lets number and point controls use different default animation modifiers. Leaving these at **None** keeps their normal defaults.
- Under **Auto Tools**, unchecking **Use Merge Only When Connecting Outputs Directly** makes dragging in multiple media items create a Merge automatically. The automatic tool can instead be set to Multi-Merge.
- Global range and frame-format defaults mainly concern Fusion standalone. Resolve takes its format from the timeline; the speaker says changing the default bit depth here does not change Resolve's 32-bit float processing.
- **General > Auto Clip Browse** controls whether adding a Loader immediately opens a file browser. The changed default needs a reset in the demo.
- Set proxy resolution through the viewer's context menu in Resolve; the speaker finds the Fusion Settings proxy preferences ineffective there.
- **Path Map** lists resource locations, including script paths. It can help find where a script belongs.
- The spline preferences can enable automatic smoothing for new polylines. The demo needs a reset before new points follow the changed default.
- Setting **Tracker Path** to **XY Splines** before tracking exposes separate X and Y curves. The demo deletes X keys and connects another control to the remaining Y tracking movement.
- Under **Tweaks > GPU Usage**, **Force Use Float 16 Textures** is offered when 32-bit float textures are too demanding.
- **Auto Control Hide** affects whether previously selected tools remain listed in the Inspector. The related close settings control which tool and modifier panels stay open.
- With **Auto Control Advance** on, entering a value and pressing Enter moves focus to the next field. Turn it off to keep focus in the current field.
- Turning off **Combined Color Wheel** shows the Color Corrector's master, shadow, midtone and highlight wheels together.

For our comps:
- Untested: try **Force Use Float 16 Textures** on a copy when GPU texture load is a problem; compare the image before keeping the change.
- Untested: turn off grid anti-aliasing when navigating the large 3D map scene feels slow. This is a viewer setting, not a demonstrated render-speed fix.
- Untested: keep several relevant tools visible in the Inspector when comparing country or label settings. Check preferences in an empty comp because resetting a working comp removes its nodes.
- Untested: check the viewer near/far settings if a plane disappears only while inspecting the 3D scene; this lesson does not establish a Renderer3D clipping fix.

## Ep 06 - Time Ruler & Transport Controls (11:22)

From the video:
- The initial Fusion time range follows the clip length. Extending a clip on Edit can leave the yellow render-range endpoint at the old length.
- Drag the yellow range handles, type the start/end fields, or **Control-drag** across the ruler to set a working range.
- Right-click **Auto Render Range** uses the original clip's global range; it can extend beyond the trimmed range you intended to work on.
- The current-time field accepts subframes, such as **12.4**. A key made there is placed between whole frames.
- **Space** toggles play/stop; **J** plays backwards, **K** stops and **L** plays forwards. Left/right arrows step one frame.
- **Shift+Left/Right Arrow** jumps to the global start/end. **Control+Left/Right Arrow** jumps to the render-range start/end.
- Right-click the loop control to choose **Ping Pong**, which alternates forward and backward playback.
- Right-click the play arrow to change **Playback Update** between **Auto**, **Fast** and **Full**, or change frame stepping. A step of **0.5** plays subframes; **4** skips to every fourth frame.
- Fusion playback is not guaranteed to be real time. The frame-rate display shows the actual rate, and a cached second pass can be faster.
- The playback-area context menu can disable **High Quality** to skip expensive sampling, anti-aliasing and interpolation during Fusion previews. The speaker says final MediaOut rendering retains those operations.
- The same menu can bypass **Motion Blur** for previews while leaving the nodes' final-render settings in place.
- **Auto Proxy** lowers preview detail while a control is being adjusted, then returns to a full render when the adjustment stops.
- The audio control's context menu lets you choose which media item's audio to monitor when several sources are present.

For our comps:
- Untested: preview only the current camera beat with a short render range, disable preview motion blur, and use Auto Proxy while adjusting it.
- Untested: use subframe keys for precise timing, but check the motion at the final frame rate as well.
- Untested: recheck the range after extending a long map comp on Edit; the Fusion endpoint may still reflect the old duration.

## Ep 07 - Fusion RAM Cache (9:30)

From the video:
- Fusion computes images live and stores processed playback frames in RAM for later replay.
- The green bar under the ruler marks cached frames for the viewed node. The full bar may not update until playback stops, and some nodes do not show it clearly.
- Cache status is node/viewer dependent. A cached Color Corrector upstream does not mean MediaOut after a heavy effect is also cached.
- The RAM percentage and megabyte readout show Fusion's use of its assigned memory, rather than all installed system memory.
- In the speaker's Resolve preferences, Resolve can use up to **75%** of system RAM and Fusion up to **75%** of that Resolve allocation. These are the limits shown in the demo, not a measured rule for our machine.
- Right-click the memory readout and select **Purge Cache** to discard cached frames. The demo then has to build them again.
- Right-click a node and choose **Cache to Disk** to enable a disk cache and select its folder. A small disk icon marks the enabled node.
- Changes upstream invalidate the example's disk cache. Enabling it does not preserve the old result through edits.
- **Our 4K comps: switch Cache to Disk off when done.** Two water nodes left on filled the disk with 103 GB in 3 hours (`DaVinci Resolve/Fusion/DiskCache/`, Egypt short 2026-12-04); split clips re-cache per copy.
- **Cache to Disk > Pre-render** computes the selected branch in advance. It does not also pre-cache a different node displayed in the other viewer.
- **Delete Cache** in the disk-cache dialog removes its files; the dialog reports how many files it will delete.
- Increase the playback frame step to inspect every eighth frame more quickly. Return the step to **1** to compute and review every frame.

For our comps:
- Untested: pre-render a settled heavy country branch to disk before reviewing its motion. Expect upstream edits to require a fresh cache.
- Untested: when playback stays slow, check the cache of the final viewed node; a green upstream branch does not prove Renderer3D or MediaOut is ready.
- Untested: use coarse frame stepping to inspect a long move early, then return to step 1 to judge easing and label readability.

## Ep 13 - Importing and Exporting Media (10:38)

From the video:
- Drag media from the Media Pool into the graph to create a MediaIn. Dragging footage from the file explorer into Fusion also adds it to the Media Pool.
- Dragging a layered PSD into Fusion keeps its layers available from the viewer's layer selector within one media node.
- **Fusion > Import > PSD** instead creates separate layer nodes and a Merge chain. The PSD demo's nodes named **Normal** are Merge tools.
- The speaker describes Resolve's Loader as EXR-only, unlike Fusion standalone. Treat this as his stated restriction in this lesson; it was not tested here against our PNG Loader workflow.
- For an EXR Loader, check **Format** and assign the channels correctly. Multilayer files can contain separate channels/layers to inspect.
- **uLoader** imports USD scenes. **Alembic Mesh 3D** imports Alembic meshes or scenes.
- **FBX Mesh 3D** can import FBX, OBJ, 3DS, DAE and DXF scene/model files in the lesson.
- **Fusion > Import > Alembic Scene** and **FBX Scene** break scenes into individual nodes rather than keeping everything inside one loader.
- The Import menu also accepts shapes, SVGs and tracks. Tracks exported from Fusion standalone can be imported into Resolve Fusion.
- **uExporter** exports USD scenes; **FBX Exporter** exports FBX scenes or models. These serve different purposes from MediaOut, which passes the comp back into Resolve.

For our comps:
- Untested: import a layered map graphic through the PSD menu when its layers need separate processing; use a single media node when layer selection is enough.
- Untested: compare a whole imported 3D scene with a mesh-loader approach when choosing how to organize new map icons or models.
- The lesson's Loader restriction conflicts with our stated PNG workflow. Do not use it as a reason to replace the working PNG-loop setup.

## Ep 18 - FX Pipeline Flow, Fusion Resolution & Fusion Bit Depth (28:05)

From the video:
- The demonstrated processing order is source media, raw debayering, Clip Attributes, Fusion, Edit/Cut adjustments, Edit/Cut effects, then Color effects.
- Project color management affects the raw footage entering Fusion. A Color-page grade does not feed back into Fusion's source image.
- Edit-page rotation and sizing normally happen after Fusion, so their results are absent from the Fusion source viewer.
- Lens Correction and the frame-rate conversion under Retime and Scaling are exceptions shown entering Fusion. This is different from changing clip speed.
- Creating a New Fusion Clip or compound clip brings the existing Edit adjustments into the nested source. The original controls are no longer directly available on the outer clip.
- On MediaOut, selecting Color instead of None lets the viewer show the timeline treatment. This does not apply that treatment to upstream nodes.
- A trimmed timeline source lacks the full clip's trim controls. Dragging the full clip from the Media Pool gives those controls; switching its source to Timeline hides them again.
- A new empty Fusion composition uses timeline resolution. Opening a raw timeline clip in Fusion instead uses that source clip's resolution.
- Creating a New Fusion Clip or compound clip on the timeline resizes the source to timeline resolution in the demo.
- Letterbox fits the image into a specified canvas with bars. Resize can distort the image when width and height are changed independently; Keep Frame Aspect changes the other dimension.
- For the demo's 4096×2160 source in a 3840×2160 timeline, the speaker uses Crop and adjusts Offset to choose the retained area.
- The demonstrated sizing order is Super Scale, Lens Correction, Fusion transforms, Edit/Cut transforms, then input/output sizing, including stabilization zoom.
- Fusion inside Resolve defaults to Float 32 even for a small JPEG. The speaker distinguishes this from Fusion standalone's project and per-image depth choices.
- Change Depth explicitly changes a branch to Integer 8, Integer 16, Float 16 or another available depth; the viewer reports the resulting depth.
- A Merge's background determines its output depth. Changing only the foreground to Integer 16 leaves a Float 32 background's merged result at Float 32.
- To change the completed result's depth, place Change Depth after the merges; alternatively change each contributing branch.

For our comps:
- Untested: check nesting and processing order when a map's Edit-page scale or effect differs from its Fusion viewer.
- Untested: compare a finished branch at lower depth for memory and playback cost, while checking glow, gradients and alpha. The episode does not measure a speed gain.
- Untested: inspect source and background resolution when a country stack unexpectedly changes canvas size.

## Ep 19 - Fusion Color Management (17:13)

From the video:
- The speaker's main rule is to bring footage and generated graphics into the same gamma space before combining them. His examples use log/BRAW footage with Fusion text.
- In his manual workflow, a conversion follows MediaIn, compositing happens between conversions, and a reverse conversion sits immediately before MediaOut.
- The Gamut example converts from DaVinci Wide Gamut to sRGB and unchecks Add Gamma. The return node goes from sRGB to DaVinci Wide Gamut and unchecks Remove Gamma.
- Gamut has no swap button in this demo, so the reverse settings are entered manually.
- His Color Space Transform example uses DaVinci Wide Gamut / DaVinci Intermediate as input and Rec.709 / Linear as output.
- The demo enables the inverse OTF option to lift the dark preview. This is the speaker's choice for this footage, rather than a setting for every source.
- Copy the Color Space Transform to the end and use Swap to reverse the conversion.
- Cineon Log is another option: choose the source log type, convert Log to Linear, then use a copied node set to Linear to Log at the end.
- A viewer LUT changes the display; it does not convert the image data in the node tree. Picking a matching text colour in that view does not by itself fix mixed gamma spaces.
- After changing the conversion, the speaker picks the text colour again and checks the result on the Edit page.
- Under project settings, Color Management, the demo switches from DaVinci YRGB to DaVinci color managed. The speaker shows that automatic management changes what enters Fusion too.
- When switching to project colour management, he resets his custom viewer LUT to No Change so it does not add an unwanted display change.
- He keeps final colour grading on the Color page; the Fusion conversions are for compositing and are reversed before that grade in his manual example.

For our comps:
- Untested: check source colour space and gamma before matching Arabic captions or graphics to archive footage; use paired conversions appropriate to that source.
- Untested: if a picked colour looks different on the Edit page, check the viewer LUT and image conversions separately.

## Ep 20 - Working with Channels (22:10)

From the video:
- A node's viewer Channels menu lists its output channels, not merely the channels supplied to its inputs.
- Settings > Process can restrict a Transform or Blur to selected RGBA channels. The demo rotates and scales red, green and blue separately.
- To rebuild those separate results, use Channel Booleans with Copy: take the desired channel from Foreground and set the other channels to Do Nothing. Repeat for each channel.
- A normal Merge layers foreground over background; the speaker uses Channel Booleans for explicit channel replacement instead.
- Inspect alpha separately: zero is transparent, one is opaque, and intermediate values give partial transparency. A black viewer background alone does not prove an image is opaque.
- The Edit viewer also has Viewer Background > Checkerboard, useful for checking whether transparency reaches the timeline.
- An Ellipse, Rectangle, Polygon or B-Spline creates a single-channel mask, distinct from an image carrying RGBA.
- Multi-layer EXR passes must be exported from the 3D program and assigned in the Loader's Format controls. The demo maps combined RGBA, depth Z, UV, normals, velocity and position.
- A Gamut node retains the demo's auxiliary channels, but the following Merge drops them. Check Channels at each stage when a downstream effect loses its data.
- Depth Blur uses the assigned Z channel; Sample lets the speaker click cubes to choose the focal distance. It fails to work correctly after the Merge that discarded Z.
- Vector Motion Blur uses the exported Vector X and Vector Y channels. Its Scale adjusts blur strength without rerendering the 3D source.
- The first rendered frame in the demo has no velocity. The speaker recommends rendering extra frames before the required range, then trimming, so the first used frame already has motion data.
- Reverse Velocity can help in some situations but may give incorrect blur. The speaker prefers the extra-frame approach.
- Gamut changes the demo's RGB image without changing the velocity pass values.
- Cryptomatte needs exported object data. The demo adds clothing and helmet selections, outputs them as alpha, and uses that alpha to mask a Background for recoloring.

For our comps:
- Untested: inspect channels before and after merges when adding depth blur or motion blur after a rendered map branch.
- Untested: use channel inspection and checkerboards to locate lost alpha before blaming Renderer3D sorting.
- Untested: if caching externally rendered icons as EXR, preserve and map the passes needed for later adjustments.
