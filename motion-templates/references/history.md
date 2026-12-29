# History: the stories behind the rules

Part of [motion-templates](../SKILL.md). The old `fusion` skill's pitfall notes, kept word for word (2026-11-28 rework).
Many are now enforced by the bridge (native AddTool/Paste/Delete/SetPos are blocked, layout is checked) or out of date
(stills before Resolve 21.2). The live rules moved to [resolve-bridge](../../resolve-bridge/SKILL.md) "When it misbehaves"
and to the Rules of [motion-templates](../SKILL.md). Read only when a rule seems odd.

## Viewer and scripting pitfalls

- **Everything white in a viewer** (every plane, even with inputs disconnected) while the renderer
  output is correct: the viewer is showing the **alpha channel** (key `A`; `C` returns to colour;
  or the channel button in the viewer toolbar). Not a comp problem: don't change nodes for it.
  (2026-10-26: cost several rounds of checks on Map_3D_Scene.)
- **Never add UserControls + `tool:Refresh()` from a script in Resolve 21's Fusion:** reading
  `tool.UserControls` errors, and Refresh rebuilds the tool; after an undo the tool vanished and the
  comp could no longer `CopySettings`/`Paste` until reopened (2026-10-26, two city label planes lost).
  `comp:CopySettings` still errored ("attempt to index a string value") after a reboot. To rebuild a
  tool, use `comp:AddTool(id, -32768, -32768)`, copy a sibling's unconnected Number/Point/FuID/Text
  inputs with `SetInput`, then rewire it and re-set its expressions. That worked for
  `UAE_City_AlGhuwaifat_Plane` (2026-10-26).
- **A Background/sRender added from a script uses the timeline format (2160×3840 here)**
  (2026-10-29, North track highlight): set `UseFrameFormatSettings=0` before Width/Height, as the
  user's own nodes have; otherwise the layer is portrait and the shape lands shrunk and shifted.
  Check new 2D layers with `node_still` (its width/height) before looking at the viewer.
  Line highlight = copy of `SAU_Border_Highlight_Group`: sRender of the line's shapes → white
  Background masked by it → inner (Blend 0.55, size 7) + outer (0.3, 22) Glow → merges → Merge
  over the tracks render with Blend keys (North: `SAU_North_HL_*`, 320→334→363→380).
- **Swap a group: paste the new one first, delete the old one only after the paste worked**
  (2026-10-29): `comp:Paste` started returning false for everything (even a one-tool Background)
  after a test ImagePlane3D was added inside an open group and `comp:Render` failed; the old group was
  already deleted. Check `Paste`'s return value; if false, the comp needs reopening before any paste.
- **`comp:AddTool` with a tool selected splices the new tool in after it** (2026-10-28): a temporary
  Saver landed between `Vector_Layers` and `MediaOut1`, and deleting it relinked `MediaOut1` to the
  Saver's source (`ARE_Canvas`): the map output vanished. Before adding any tool from a script, call
  `comp:SetActiveTool(nil)`, check the new tool's `Output:GetConnectedInputs()` is empty, and after a
  script edit compare `MediaOut1`'s source with what it was. A Saver also reads trailing digits in its
  file name as the frame field (`node_123.png` wrote `node_000000001830.png`): name it `..._0000.png`.

- **Text+ font without the glyph or style (2026-11-26):** Font `Arial` + Style `Black` made the whole render black
  from the frame the text appeared; `Damascus` has no `$` glyph (draws a box). Use `Arial`/`Bold` for `$`.
- **Native nodes only** (user, 2026-11-26): `DropShadow` is not a Fusion tool; build shadows from
  BrightnessContrast (Gain 0) -> Blur -> Merge. Check node IDs before generating a .setting.
- **Stills are stale after a paste**: identical frames come back for different times. Nudge an input
  (set and reset a Background's TopLeftAlpha) before exporting stills, then compare frames that must differ.
- **A flag vanished = its Loader stopped at frame 0 (2026-11-26, china sv usa):** `USA_Flag_Loader` had clip
  Start/End 0..0 after edits, so it output nothing after frame 0 and the whole flag disappeared. I wrongly told the
  user they had switched it off. Before blaming anyone, read the chain's outputs (`tool.Output:GetValue(t)` per node);
  fix with `HoldLastFrame = 1000` on **every** Loader after pasting or extending a clip.
- **Always pass `item` to `fusion_run`/`fusion_paste`:** without it they act on the clip under the playhead, and the
  user may be working elsewhere in the timeline.
- `Switch.Which` reads back 1 through the API whatever you set (1-based?); judge a switch by a still, not by GetInput.
- **Keep the app's node layout (user, 2026-11-26: "messy, not acceptable, I can't read it"):** pasting country stacks
  from another app comp lands them at offset positions, and nodes added by script pile up. After any paste, set every
  app node to its position in the app-generated comp (the reference is a tidy app comp such as syria-railway's
  `scene_v001_3d.comp`), then put additions in clear spots: border chains stacked under their map loader, extra planes
  in the plane row, `<CC>_Flag_Fade` just above its country row between MultiMerge and Plane, overlay groups beside
  `Map_3D_Scene`. FlowView units here: file X = 55 + 110*gx, file Y = 16.2 + 33*gy (check on one known node).
  Verify by exporting the comp and drawing node boxes; never "sort" blind.
- **fusion_run code must be one `function(ctx) ... end` (2026-11-26):** the bridge pastes it into a Lua table; plain
  statements make the request a syntax error, nothing answers, and the call waits its full 300 s timeout. Use
  `ctx.comp`, not a global `comp`.
- **A semi-transparent full-frame plane in a 3D comp (paper texture) must have `MtlStdInputs.Diffuse.Opacity` < 1**
  (2026-11-26): with opacity 1 and the transparency only in its image, the renderer draws it as solid, first, and
  its depth hides the map: the render shows the texture over black. Recipe: memory `paper-overlay`.
- **`still` with `item` lands on the wrong frame for clips whose `GetLeftOffset()` is 86400** (Fusion comps on
  china sv usa): pass the absolute timeline frame (`frame = timeline frame - start frame`) without `item`.
- **New carrier clip under an overlay (2026-11-26, Money S4):** `Comp:Paste` returns false on a fresh `AddFusionComp()`
  comp unless the Fusion page shows that comp; with a clip above it (paper on V2) the page shows the top clip. Disable
  the upper track, open the Fusion page at the clip, paste, then restore page/track/playhead.
- Text+ without Width/Height 3840x2160 (UseFrameFormatSettings 0) rendered tiny in the frame centre in such a comp.
- RectangleMask Height is in image-HEIGHT units (bars came out short when scaled by H/W).
- Damascus Regular has no Latin glyphs (boxes for "20%" / "SWIFT"): use Arial for mixed Arabic/Latin lines.

## Light map comps and live pitfalls (china sv usa, Military, 2026-11-26)
- **Never build map graphics as Background+mask layers merged on 5760x3240 canvases** (100+ full-frame merges per
  frame made the comp unusable). Put each element (or a baked batch of markers) as a small texture on its own
  ImagePlane3D; the OpenGL Renderer3D places it nearly free. Measure with `comp:Render` + `TOOLN_LastFrameTime`.
- **ImagePlane3D textures of different pixel sizes came out at different scales** (Europe pins 1x/1.5x/3x with
  465/1049/2467 px textures, same math). Give every texture the same pixel size (1920x1080) and draw the content
  proportionally; give re-baked files a new name (Resolve caches stills by path).
- **Paste needs the Fusion page with a visible node editor and an unlocked comp.** A script that errors after
  `comp:Lock()` leaves the comp locked: pastes then add nothing and the UI drags. Unlock in a loop before work.
- **ImportFusionComp of a hand-edited comp leaves plain Loaders unlinked** (they render nothing; relinking them by
  script hung Resolve). Deploy by paste, which links Loaders into the media pool.
- **Stills can lag one request** (the frame of the previous call). Move the playhead, wait ~2 s, take 3 exposures,
  keep the last (`military/grab.py` pattern); delete stills after looking (they filled 19 GB).
- A full disk (render cache in ~/Movies/CacheClip reached 51 GB) froze Resolve's scripting.

## Live Fusion templates: preservation and verification

### User's carousel/template conventions

- Treat the existing working design as the baseline. Replicate its native stack when asked for the opposite side; do not invent a different architecture, phase offset, or duration. Inspect fresh live state because the user edits paths and controls manually.
- The user explicitly rejected custom nodes/controls for these stacks after persistence/editability problems. Use directly editable native tools; do not solve this by hiding the graph in a macro.
- Keep screen-left stacks on the graph's left and screen-right stacks on its right. Align equivalent nodes on the same rows, use compact regular spacing, and keep final MultiMerge and MediaOut below. Each card retains its own background/film sources where requested. Do not leave experimental nodes interleaved with active stacks.
- A request to align is positions-only, not permission to delete nodes, rename controls, change wiring, or retime animation. Separate retained original branches from active stacks without removing them unless cleanup is requested and dependencies checked.
- Use neutral reusable labels for new template content, not subject/religion-specific names. Preserve existing expression-referenced names unless a coordinated rename is explicitly needed.

### Canvas and branch ownership

- Main MultiMerge Background is a dedicated transparent native Background, not a card stack or a completed branch.
- Composite left/right card-and-blur branches through foreground slots. Do not borrow the other side's card background (notably Background2 belonged to the original right stack in the inspected experiment).
- Blur the complete card, including film artwork, when that is the reference design. Keep independent sharp and blurred placement paths.
- Closed-path displacement is a spatial phase, not a time delay. Check evaluated Center positions and visibility during the actual keyframe range. For the inspected two-sided experiment, right phase = corresponding left phase − 0.50 correctly mirrored its curves and existing timing. This is specific to those curves; do not apply that constant to unrelated paths.

### Native scripting pitfalls verified in this workspace

- Free/Lite Resolve: use native Workspace → Scripts runners. External Resolve Python access was unavailable in this installation. Reuse an existing guarded runner rather than repeatedly installing more menus; keep one task-specific implementation and fresh backup.
- New MediaIn tools can default to Timeline. Set and verify MediaSource=MediaPool and the actual MediaID; a serialized filename or thumbnail is insufficient proof of a usable source.
- AddTool may auto-insert into selected connections. Clear selection/active tool first and verify original wiring afterward.
- FlowView SetPos uses grid coordinates; exported ViewInfo positions use different units (110 horizontally, 33 vertically in this installation). Do not pass raw exported coordinates directly to SetPos.
- Main MultiMerge settings must include owned modifiers when reloaded. Loading only the main tool can lose its attached paths/splines. Plain-table SetInput of LayerOrder serialized an empty ScriptVal in this experiment; preserve full native settings and verify order.
- A reloaded path expression may serialize correctly but evaluate nil. If confirmed, clear with SetExpression(nil), restore it, then evaluate numeric results at several frames. Merely writing the same expression again did not repair the binding here.
- Native tool deletion used tool:Delete(), not comp:DeleteTool(). Back up first and limit deletion to confirmed task-created extras. Do not delete just to tidy an alignment request.

### Evidence required before claiming fixed

- Export fresh before/after compositions and save the native project. For layout-only work, compare every tool and its inputs, keys, and connections, allowing only ViewInfo/editor metadata changes. Do not use a test that ignores newly added nodes when validating their rendering.
- View the actual final composite at entrance, hold, and second-row frames. A correct displacement expression or local image preview does not prove the sharp image appears in final output.
- Check viewer assignment before treating a blank viewer as a failed render. In this experiment, assigning the final MultiMerge to viewer 2 restored the picture without any graph change. Do not claim this explains every black-output failure.
- Recheck after the last mutation, including cleanup. Visual success before deleting extra tools is not post-cleanup verification. State separately whether save/reopen and full-render tests were performed.

- **Never add tools at AddTool's default position from a script** (`comp:AddTool(id, -32768, -32768)`)
  while something may be selected: Fusion then wires the new tool to the selected one, as a
  toolbar click does, and for a MediaIn also creates a Merge. On 2026-10-25 this silently
  re-fed `SAU_Haramain_Track_Plane` from the new Landbridge colour node and added a stray
  `Merge1`. Add at real coordinates (then `FlowView:SetPos`), and count the comp's tools
  before and after to catch any extra changes.
- **Lay out every node a script adds; never leave them piled up** (user, 2026-10-25: "make sure to
  sort the nodes … not just throw them"). Follow the comp's existing pattern. In gulf_trains each
  map line is one horizontal row, left to right `Track_Image → Track_Color → Track_Plane → Merge3D`,
  columns aligned with the other line rows (x ≈ 15.5 / 16.8 / 18.1 / 19.5), rows stacked
  vertically, all feeding `Merge3D1` on the right. Read the neighbours' `FlowView:GetPos`, place
  the new row on the first free band, then take a window screenshot of the Nodes panel to check.


## Creating a map-animation project (old fusion reference; live rules now in jobs/new-project.md)

## Generate the base through the app

We can use the app to generate the maps, countries, and movement keyframes. It also generates close-up images at the points where we zoom in to keep the map sharp.

For new projects in this workspace, generate the base Fusion composition through the map-animation app before adding story-specific nodes. Exporting map assets alone does not generate the composition.

Use the app's Fusion export workflow, which calls `app/fusion/generator.py::generate`. The current API is `POST /api/animation/<package-name>/fusion`, with the animation configuration and `fusion_mode` set explicitly to `3d` or `2d`. When working programmatically, use the same app generator with normalized animation data rather than writing a replacement composition from scratch. Inspect the current app implementation before using its API.

Use **Esri World Imagery** as the default map source for this user's projects, including wide maps and zoom close-ups. Select it explicitly when working with an older app version whose default may still be Google. Keep the map assets, metadata, animation configuration, and generated composition together in the export package. Save the app-generated base before extending it so the original structure can be inspected.

## Extend the generated structure

Use labels for cities, not countries. Countries are identified by their flag fills; do not add country-name labels.

Do not show every country highlight from the beginning. Reveal each country’s flag fill and highlight when that country is mentioned in the narration; keep countries not yet mentioned unhighlighted on the satellite map. Time each reveal to its mention.

Story captions are added manually by the user as subtitles in Resolve. Do not generate `Story_Caption` nodes for them in Fusion. Keep city labels in the Fusion composition.

Preserve the app's node organization, country groups, camera setup, map registration, and existing `ViewInfo` positions. Add the story's labels, routes, icons, and captions to that generated graph using the current saved templates where appropriate. Inspect templates before adapting them because the user updates them manually.

Give each added visible node an intentional `ViewInfo = OperatorInfo { Pos = { x, y } }` position; use `GroupInfo` for groups. Arrange connected stages with readable spacing and place related nodes together. Do not omit positions or put every node at the same point. Preserve readable internal layouts when adding groups.

Place map-anchored graphics in the map's registered coordinates and connect their 3D output to the scene, using an ImagePlane3D for 2D graphics as needed. Composite screen-fixed captions after Renderer3D. Prefer editable saved node groups; disclose any rasterized fallback and its editing limitations.

## Check and deliver

Check syntax, SourceOp links, asset paths, frame ranges, and node positions before importing. Use supported Resolve import/scripting workflows; preserve existing timelines and back up an existing project before modifying it. Check the node layout and rendered result inside Resolve when access is available.

State which stages actually ran: app asset export, app composition generation, story-specific extensions, Resolve import, and native preview. If access is blocked, identify the unfinished stage. A separately rendered software preview does not establish that the native Fusion composition works.

The Kuwait opening exposed the distinction: assets were exported through the app, but a separately authored composition bypassed its generator and omitted node positions. Future projects must start from the app-generated composition and retain its structure.

## Why the comp-size budget exists

Military (2026-11-27) put 5 scenes, 744 markers and 15 scene inputs in one comp; Fusion refused pastes and every fix cost a lot.
