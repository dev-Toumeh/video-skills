# Labels: history

Background for [Labels](../LABELS.md): old methods, legacy code, older variants and open work. Not needed to build a label.

## Older variants

- Whole-country guide (old): Size .12 on 1920×1080 for one line; two lines at .075 were unreadable. Its Damascus Bold .12 ivory outline differs from the built `outline` (Arial Bold .16).
- Legacy Z entrances: hidden=40, drop from layer Z+1.6 over 10 frames; finish/remove an inherited scale pop before adding a drop.
- The app flag fade is a separate exception to "no fade nodes".
- `screen_links` is an old alias of `links(cfg)`.

## Leader: source history

Source extras, for maintenance only: optional shadow offset (6,−8), opacity .45, blur 6;
pop f−6:0 / f:1.15 / f+4:1; optional Size pop-out g:1 / g+3:1.1 / g+6:0 leaves dot visible;
reappear repeats the pop. These shadow/out/reappear options are not `label.py` inputs.
Original planes: scale .22537751; label Z=.01, dot Z=.00207; camera roll drives label XY and rotation.
Optional follow-camera factor scales planes and offsets, with label Z=`.00207+.00793*factor^2`.
Those two-plane workflows are source history; `label.py` level/screen behaviours have their own tested implementation.

## Old native Gulf groups (maintenance only)

For old native Gulf groups only, maintenance helpers remain
`resolve-bridge/generators/stroke_tracks/place_city_labels.lua`,
`resolve-bridge/generators/stroke_tracks/read_city_labels.lua`,
and frames/labels.py (`resolve-bridge/frames/labels.py`) (`ask --data`, then `get`).
Their side/gap interface measures ring-to-edge gap (old default 8 px); it is not the centre-to-edge gap used in `label.py`.
The old builder uses numpy via `map-generator/.venv/bin/python`, hard-codes Camera3D1 and plate conversion
`station_detail_px=[(wx/2+.5)*3840,(.5−wy/1.125)*2160]`; adapt these only when maintaining old groups.
`resolve-bridge/generators/stroke_tracks/rebuild_labels.py`
is not a live replacement route; the retired swapper lives under `generators/stroke_tracks/label_swap.lua`.

## Open work

Still open: play pops at speed, check pill Round3 at other sizes, a live render check of the
shadow renderer wiring, switch E1/E2 build scripts to `tag()`, and tidy the Labels test comp.

## Old label pages (moved here 2026-11-29)

The pages below were in `map-elements/references/` before every look became a style in `label.py`. Kept word for word; links re-pointed.

### city-labels.md (the four old methods)

> Moving to [labels/LABELS.md](../LABELS.md): start there. This file stays until every look below is rebuilt and tested.

Part of the [map-elements skill](../../../SKILL.md); use this order of preference.

- Within one project keep the method already used there (china sv usa uses method 2); the order applies to new projects.

| # | Method | Looks like | Good for | Known weak spot | Details |
|---|---|---|---|---|---|
| 1 | **gulf_trains labels** (preferred) | A label box beside the city's dot, with a thin **leader line** from the dot to the box | Cities on a route or a network; the leader line makes the link to the exact spot clear | The line isn't always wanted; leave it off when the label sits right next to its dot | [z-order-and-write-on.md](../../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md) (one builder: `kit/city_label.py`, side + gap placement, frames page to adjust) |
| 2 | **Text+ on a plane** (china sv usa) | Bold Damascus text with an ivory outline, on its own 3D plane on the map | A few places named by the voice, icons with a short label under them | No dot or line; reads as a caption, not a pin | [map-elements history](../../history.md) |
| 3 | **Labels that follow the map** (syria-railway) | Labels drawn in 2D that track their city as the camera moves, so they stay sharp | Long camera moves over many cities | When the camera zooms out they don't grow as much as they should: make them a bit bigger than the default | [map-route-overlay.md](../../map-route-overlay/MAP-ROUTE-OVERLAY.md) → labels that follow the map |
| 4 | **2D reference label** (the oldest template) | A 2D label made for flat, non-3D compositions | Old 2D projects; a quick label on a flat shot | 2D only: it sits after the renderer, not on the map | [arabic-city-label.md](#old-label-pages-moved-here-2026-11-29), template [city_label.setting](../assets/city_label.setting) |

All four: Arabic text in Damascus Bold; any Latin letters or digits use Arial Bold.

### Method 1 in another comp

- Copy the Riyadh group from `shorts/gulf_trains_lines/kit/uae_codex_20261026/live_sau_template.comp`.
- Run [kit/city_label.py](../../../../../resolve-bridge/kit/city_label.py) with `map-generator/.venv/bin/python` because its imports need numpy.
- Replace the builder's hard-coded `Camera3D1` in the returned setting with the comp's scene camera, e.g. `Map_3D_Camera`.
- For a plate other than the gulf_trains Scale-2 plate, convert lon/lat to that comp's world `(wx, wy)` using [map-generator coordinates](../../../../map-generator/SKILL.md), then pass `station_detail_px=[(wx/2+0.5)*3840, (0.5-wy/1.125)*2160]` to invert the builder's fixed conversion.
- Put the label and dot planes above the comp's own paper and borders using [z-order-and-write-on.md](../../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md).
- Name curves `<Tool><Input>`; rename the builder's `<group>_LabelSize` and its SourceOp references to `<group>_PopSize` for `<group>_Pop.Size`.
- Set `colour_control` to an existing tool exposing `Red`, `Green`, `Blue`; the builder uses `<colour_control>.<channel>` expressions on the dot ring, so replace those expressions with values if no such tool exists.
- Finish the builder's pop (`appear+4`) before the Z drop begins, or remove it, following [z-order-and-write-on.md](../../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md).

### arabic-city-label.md (Damascus 2D template, now `marker-box`)

- Source: the user's Damascus (`دمشق`) reference template; its originating project is not recorded in the available notes or asset, so do not assign it to a project by inference.
- Compare [gulf_trains plane labels](../../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md), [syria-railway Locator3D labels](../../map-route-overlay/MAP-ROUTE-OVERLAY.md) and [china sv usa graphic labels](../../history.md); the user chooses the method.
- Inspect [city_label.setting](../assets/city_label.setting) before reuse because the user updates it manually; keep the Arabic script and saved look unless asked to change them.
- Write an instance `.setting` with the needed output plane or 2D merge and paste with `fusion_place_paste(item="<clip>", settings="@text:/path/city.setting", connect=["<destination>.<input>=<instance_output>"])` using the [bridge workflow](../../../../resolve-bridge/references/adding-nodes.md).
- `MacroTool1` is an editable GroupOperator; its image output is `MultiMerge7_1_1_1.Output`, text is `text_1_1`, marker mask is `circle_1_1`, and backing mask is `Bacground_shape_1_1` (keep the spelling).
- Change `text_1_1.StyledText`, retain the saved font/style and verify Arabic shaping; use the [font rule](../LABELS.md#Placement%20(all%20styles)) for mixed labels.
- Keep circle, text and backing aligned on the 1920×1080 canvas; transform the complete output or containing MultiMerge layer to move it, and adjust backing width locally for a longer name.
- Use its 2D image on its own ImagePlane3D for map-scene placement, or connect to the existing 2D stack after the renderer when that method is chosen; follow [map placement](../../../SKILL.md).
- Inspect and retime inherited colour keys intentionally with the [keyframe API](../../../../resolve-bridge/references/keyframes.md); they are not a saved fade-in.

### z-order-and-write-on.md: Label methods (old Gulf tools, now `leader`)

- For the gulf_trains plane-label method (Riyadh style), follow the preference order and reuse checklist in [city-labels.md](#old-label-pages-moved-here-2026-11-29).
- Keep `_Pop.Center` at 0.5/0.5, `_Box` at 1000×600, text Size 0.11 and read the base plane scale from the template/comp you copy (the Riyadh template uses 0.2254); moving internal 2D nodes beyond the canvas clips the label.
- Place a label beside its dot with `placement={"side":"n|s|e|w|ne|nw|se|sw","gap":8}`; measure the gap from the box edge or corner to the dot ring, not from box centre.
- Adjust existing plane labels with `generators/stroke_tracks/place_city_labels.lua` via `fusion_run`, args `labels={{group,side,gap}}`; it reads the box size, updates plane expressions and resets moved internal controls.
- For frames-page placement, read with `generators/stroke_tracks/read_city_labels.lua` via `fusion_run` (`groups`, `frame`), then `python3 frames/labels.py ask --data <read.json>` and `python3 frames/labels.py get <id> > answer.json`.
- Build replacement text offline with `kit/city_label.py` → `build_city_label(spec, template_text)` and write the returned setting text to a `.setting`; do not run the old live-swap path in `rebuild_labels.py`.
- Record the old merge input, paste the new group under a new name with `fusion_place_paste(item="<clip>", settings="@text:/path/label.setting", connect=["<country_merge>.SceneInputN=<label_group>"])`, check it, then remove the old one with `fusion_delete`; [retired builders](../../map-route-overlay/MAP-ROUTE-OVERLAY.md) cannot swap it.
- For close tilted shots, reduce the label's height toward its dot with `Z = 0.00207 + 0.00793 * factor^2` in this gulf_trains style and check parallax in one still.

### country-overview-graphics.md: Labels (old .12 outline)

- These graphic labels come from china sv usa; follow the preference order in [city-labels.md](#old-label-pages-moved-here-2026-11-29).
- Use Text+ Damascus Bold with an ivory outline (`Enabled2`, `Thickness2=0.12`) over water.
- Any label containing Latin letters or digits uses Arial Bold.
- At whole-country framing use one short line, Text+ Size 0.12 on a 1920×1080 canvas; two lines at 0.075 are unreadable.

### map-route-overlay.md: Locator3D labels (old Syria method, now `screen-flat`)

- This method comes from syria-railway; compare [gulf_trains plane labels](../../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md), the [Arabic reference label](#old-label-pages-moved-here-2026-11-29) and [china sv usa graphic labels](../../history.md); the user chooses the method.
- A city canvas feeds a MultiMerge after the map renderer; a Locator3D at the city position takes the map camera and renderer dimensions, and its `Position` drives that layer's Center.
- Write the MultiMerge's `LayerNameN` entries into the `.setting` before pasting; `mm['Layer1.Center']:ConnectTo(loc.Position)` is allowed wiring in `fusion_run`, which blocks node creation, removal and moves only.
- Locator labels keep screen size but do not roll with the map, draw over everything and can collide in wide shots.
- Scripts under a project-specific source, including `tracks/mkflex.py` and `cities/mkcities.py`, are project-only, not general generators.

## Older stories (from map-elements history)

### From arabic-city-label.md (2026-11-27 cleanup)

Historical snapshot; commands, paths and advice below may be retired or superseded by the current rule pages.

Arabic city reference label

Template: [city_label.setting](../assets/city_label.setting). Use the name `city_label.setting` for this city-reference template.

Use it when placing a reference marker for a city or capital on the map, with the city name in Arabic. Keep Arabic script and the saved visual style when adapting it, unless the user requests another language or design. Inspect the current file first because the user updates templates manually.

### Saved structure inspected on 2026-10-06

- `MacroTool1` is an editable `GroupOperator`, despite its name. Its 2D image output is `MultiMerge7_1_1_1.Output`.
- `text_1_1` is TextPlus, currently displaying `دمشق` (Damascus) in font `Damascus`, style `Bold`, size 0.0351. The label is light gray.
- `circle_1_1` is an EllipseMask for the city marker, feeding `Background3_2_1_1_2_1_3_1_1`.
- `Bacground_shape_1_1` is a RectangleMask for the label's gray backing, feeding `Background10_1_2_1_1_1`. Preserve the actual node spelling.
- MultiMerge composites the circle on Layer1 and Arabic text on Layer2 over the masked backing. Dimensions are saved at 1920×1080 with frame-format settings enabled.
- The marker Background's RGB channels have saved keys at frames 765 (0) and 781 (1), changing from black to white. Alpha is 1 at frame 765. This is a color animation, not a saved fade-in; retain or retime it intentionally.

### Using the marker

1. Drag the setting into empty Node Editor space and open the group.
2. Change `text_1_1.StyledText` to the desired Arabic city name. Keep the saved font/style; verify Arabic shaping and readability in Resolve. If the font is unavailable, use an Arabic-capable replacement and check the result visually.
3. Place the marker at the city's actual map location and keep the circle, text, and backing aligned. Their saved positions are separate internal Center values, not one published location control. To move the complete label together, transform the group output or position its containing MultiMerge layer. Adjust the text/backing locally when the new name needs more space.
4. Connect the group output to a 2D Merge foreground or a local MultiMerge layer. For use inside a 3D scene, put the image on an ImagePlane3D first, or composite it in 2D after the scene Renderer3D, according to the existing map layout.
5. If retaining the marker color animation at another time, shift the relevant RGB spline keys together. Imported nodes do not automatically reload when the saved template changes.

This documentation update inspected the saved structure only; it did not perform a new Resolve render or change the template.
