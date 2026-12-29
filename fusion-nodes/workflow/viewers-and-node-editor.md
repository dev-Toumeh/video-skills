# Viewers and the node editor

Notes from the uploader's subtitles of the "Learn Fusion" course
(https://www.youtube.com/playlist?list=PLdfMG4rf-dDIsjpR73KKUFL0UgQUEJknb).
**From the video** = what the speaker said or showed. **For our comps** = a judgement for our map
comps, untested unless it says so. The speaker sometimes reports bugs of his own setup; they are
marked as his.

## Ep 04 - The 2D Viewer (28:47)

From the video:
- **Workspace > Layout Presets > Fusion Presets** offers vertical node flows and stacked viewers, including **Left Flow Vertical**.
- **Region of Interest (ROI)** limits the pixels processed for the viewer without changing the final output. The demo's ROI display sometimes flickers between the region and the whole image.
- ROI **Auto** follows the visible viewer area as you zoom. **Set** lets you draw a region, **Reset** clears it, and **Lock** prevents accidental changes.
- Each viewer has independent **A** and **B** buffers. Choose a buffer before loading a node, then switch buffers or use the split wipe to compare results.
- Dragging the wipe away from its centre rotates it; dragging the dividing line moves the split.
- Select a node and press **1** or **2** to load or unload it in that viewer. In the demo's single-view layout, viewer 2 remains visible.
- Press the key to the left of **1**, described as the squiggly-line key, while in a viewer to clear it.
- Pan with the middle mouse button, or **Shift+Control** and a left drag. Zoom with the mouse wheel, **-** and **=**, or a left-and-middle-button drag.
- **Control+1** gives 100% zoom, **Control+2** gives 200%, and **Control+F** fits the image.
- Viewer LUTs and **Gain/Gamma** change the display only. They do not carry the displayed correction through MediaOut.
- Inspect alpha and raise viewer **Gain/Gamma** to find faint leftover pixels when checking a key.
- **Guides > Add Resolve Guide** accepts pixel or percentage positions. Resolve guides are shared with the Edit page but do not render on the Deliver page.
- **Snap to Guides** makes viewer controls snap to guides. A guide can be edited, removed or locked through its context menu.
- **Options > Show Pixel Grid** adds pixel boundaries when zoomed in closely. **Alpha Overlay** can use a chosen overlay colour.
- Right-click **Load** can display a reference image without importing it to the Media Pool. Playback or another update replaces that temporary image.
- Right-click **Save Image** saves the displayed frame. Viewer **Settings** can save a new display setup or reset defaults.

For our comps:
- Untested: use ROI around a city label or rail junction while tuning a heavy branch, then inspect the full frame before finishing.
- Untested: compare icon edges or glow variants in A/B buffers; inspect alpha with viewer gain to find faint unwanted pixels.
- Untested: shared Resolve guides could keep title placement consistent between Fusion and Edit.

## Ep 05 - The 3D Viewer (17:31)

From the video:
- Viewing a 3D node gives a navigable scene; viewing Renderer3D gives the 2D image. The 3D viewer is not bounded by the output image dimensions.
- Use **Quad View** for simultaneous scene angles. Right-click **Camera** in an individual view to choose top, front, left, right or perspective.
- **Views > Layouts** changes the quad arrangement; the demo shows **Four Way**, **Bottom Three** and **Right Three**.
- Middle-button drag moves the view. **Control+mouse wheel**, or a left-and-middle-button drag, zooms it. **Alt+middle-button drag** or middle-and-right-button drag turns the view around the scene.
- **Controls > Pinned > None** removes persistent controls even when Show Controls is on. Select an object to make its pin option available again.
- **Show Active Tool Only** reduces visible gizmos to the selected tool. **Auto Fade** fades controls when they are not being used.
- The Controls menu can reduce control opacity, making the scene easier to inspect behind its gizmos.
- **3D Options** can hide cameras, lights, point clouds and the grid independently. It also offers wireframe, vertex normals and UV tangents for inspection.
- **Show Texture Memory** displays a memory readout at the top of the viewer; the dropdown can initially cover it.
- Viewer **Overscan** changes scene display only. The demo shows no corresponding change in Renderer3D's output.
- Viewer **Transparency** can preview different sorting modes. It is separate from choosing transparency settings in Renderer3D.
- **Camera** can look through a scene camera or a light. Navigating while looking through the camera or spotlight changes that object's position, rather than just the free perspective view.
- The move, rotate and scale gizmo buttons switch which transformation the viewer handles perform.

For our comps:
- Untested: inspect country planes from the side in Quad View to check small Z offsets and overlapping layers.
- Untested: compare transparency previews with Renderer3D when investigating cut-out holes; a viewer preview alone does not establish the final render's sorting.
- Untested: monitor texture memory while adding map plates. Hide unused gizmos to keep the large scene readable, and use Perspective for inspection to avoid moving the animation camera.

## Ep 09 - Effects Panel (14:11)

From the video:
- Double-click a supplied template to inspect its internal node tree and learn how the effect was built; the demo opens titles, transitions, particles and shaders.
- The animated subtitle titles shown under Edit are mainly intended for subtitle tracks on the Edit page.
- Transition templates such as Crash Zoom need both a background and a foreground image.
- For more control over a supplied lens flare, run it on a separate branch and Merge it over the footage.
- The flare template in the demo needs an input to produce an image. Feed it a Background with its alpha lowered to make the background transparent.
- Put a Blur after the flare to soften it beyond the template's own controls. The demo also tries Screen on the Merge and lowers Blend.
- A generated Color Wheel can sit in a second viewer as a colour source for another node's picker.
- The How To templates contain working node trees, rather than step-by-step tutorials. Find the final output node to view the result, then inspect the construction.
- The demo's How To examples include ambient occlusion and light wrap.

For our comps:
- Untested: inspect a supplied radar or particle template for reusable map accents before building a new effect.
- Untested: keep a flare on its own transparent branch to control its blur and strength over archive train footage.

## Ep 10 - How to Add, Connect & Instance Nodes (16:55)

From the video:
- **Shift+Space** opens the node Select Tool. **Control+Shift+Space** searches a wider set of Fusion items, including the Console.
- Hover a socket to see its input name in a tooltip and in the bottom status area. Different tools have different input types.
- Dropping an output onto a node automatically chooses an input. A mask normally chooses the effect-mask input; connect directly to a socket to override that choice.
- Hold **Alt** while dropping an output onto a node to choose an input from a menu. Occupied inputs have dots; some inputs are absent from this menu and need direct wiring.
- Adding a tool with a node selected connects it downstream. With nothing selected, it is added without that automatic connection.
- **Shift-drag** a node onto a wire, wait for the wire to highlight, and release to insert it. Shift-drag it away to remove it from the chain.
- Click the downstream side of a wire once, or the upstream side twice, to disconnect it.
- Right-click **Select > Upstream** or **Downstream** selects the connected nodes in that direction.
- Right-click **Replace Tool** swaps a tool after a confirmation. **Insert Tool** adds one to the chain.
- **Control+C**, then **Control+V** with a node selected, pastes a copy after it. Right-click **Paste** on a node instead offers to replace that node.
- Effect order changes the result: the demo's Color Corrector before Analog Damage looks different from Color Corrector after it.
- Copy a node, then **Paste Instance** to create linked settings. A green link and the instance name identify the relationship.
- Editing either the original or an instance changes the others. **Deinstance** makes that node independently editable.
- **Options > Show Instance Links** hides or reveals the green links without removing the relationship.
- Any node can be viewed inside Fusion without MediaOut connected. MediaOut must be connected for the result to appear on Edit and the other Resolve pages.

For our comps:
- Untested: instance repeated style tools when country branches should share settings; deinstance a copy before giving it a unique look.
- Untested: use Alt-drop and explicit socket names when wiring complex merges to avoid sending a label into the wrong input.
- Untested: use upstream/downstream selection when copying a whole country branch, then check the selected boundaries before pasting.

## Ep 11 - The Node Editor (25:05)

From the video:
- Node-editor bookmarks store views of the graph. Add them at useful locations, jump between them, and use **Manage Bookmarks** to rename or remove them.
- **V** shows or hides the Navigator. **Options > Auto Navigator** displays it when some nodes fall outside the visible area.
- Drag the Navigator's box to move around the whole graph. Middle-button drag pans the editor; **Control+mouse wheel** zooms it.
- **Options > Pipes Always Visible** draws wires over nodes so they do not disappear behind tiles. **Show Hidden Pipes** exposes otherwise hidden connections.
- **Auto Remove Routers** removes routers when their connected input or output is deleted; with it off, routers can remain behind.
- **Build Flow Horizontally/Vertically** changes the preferred socket layout and insertion direction. It does not change what existing connections mean.
- **Arrange Tools > To Grid** snaps positions to the grid. **To Connected** aligns a moving node with connected neighbours, horizontally or vertically.
- **Auto Arrange** moves existing nodes aside when adding a node. **Line Up All Tools to Grid** aligns existing positions to the grid.
- **Control+F** opens Find to locate a named node in a large graph.
- **Force Active Tile Pictures** displays thumbnails for selected tools; source-only, mask-only and all-tool options are also available. A thumbnail may need the node to be viewed or played before it appears.
- **Show Modes/Options** controls status icons such as the disk-cache icon. Hiding an icon does not turn off its mode.
- **Create/Play Preview On** builds a preview in a chosen viewer. Its playback runs separately from the timeline; double-click starts or stops it, and **1** or **2** returns that viewer to normal node viewing.
- **Paste Settings** copies a tool's settings into an existing tool, rather than adding another node.
- General editor display options can override a node's own thumbnail and mode-icon visibility options.
- **F2** renames a node. Spaces are removed, so use underscores where word separation matters.
- **Modes > Locked** prevents parameter edits. **Pass Through** bypasses processing, like the Inspector's enable/disable control.
- Turn off **Modes > Update** to hold the last result while making several changes without repeated renders. Turn it back on to update and rebuild the cache.
- **Modes > Force Cache** gives a node priority for caching; the demo marks it with a star.
- A node's **Set Render Range** restores the example's Fusion clip range after it was shortened for playback.
- **Settings > Save As** saves tool settings; **Load** restores them into a later tool. Defaults can also be saved, loaded or reset.

For our comps:
- Untested: bookmark each country branch and the final camera/render stack, then use named-node Find for precise jumps.
- Untested: pause Update on a costly result while changing several parameters, then restore it before judging the output.
- Untested: give the branch being reviewed cache priority and use a generated preview to judge motion without live frame-rate drops.
- Untested: combine grid alignment with visible pipes to make country wiring easier to trace.

## Ep 12 - Node Organization (13:10)

From the video:
- For a one-up viewer, **Create/Play Preview On > Right View** targets the visible viewer, viewer 2. The demo uses this to review a dissolve without its live frame-rate drop.
- Press **2** on the desired node to return that viewer from generated-preview playback to normal viewing.
- Choose source names that describe the footage, rather than relying only on MediaIn numbers. The demo names sources after the people shown.
- A pipe router can also act as an output connection point, letting another branch connect there.
- If an underlay and its contents are all selected, **F2** asks to rename each selected tool in turn. **Alt-click** the underlay first to select only the underlay for renaming.
- **Control+G** groups the selected tools and creates sockets for their external connections. Double-click the group to open it and edit the tools inside.
- Groups can contain other groups. The demo groups each person's effects, then groups the later effects separately to make the main graph easier to read.
- Before making a wireless connection, identify and rename the actual final output tool inside its group.
- With the Wireless Link selected, drag that output tool into its Inspector input to choose the source. Rename the receiving link as well so both ends are understandable.

For our comps:
- Untested: use nested groups for each country's label, icon and track effects while leaving clear inputs and outputs on the main country group.
- Untested: name both ends of any wireless country connection so another editor can follow it without tracing a long hidden dependency.
- Untested: use Alt-click before renaming an underlay to avoid a long series of rename dialogs for its contents.
