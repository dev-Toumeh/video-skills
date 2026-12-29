# Bridge functions

Part of the [bridge skill](../SKILL.md). Every function Claude can call on the open Resolve project: what it does, what
it takes, what it gives back. They appear as `mcp__resolve-bridge__<name>`; load them with ToolSearch first.

## Picking the target

- **`timeline`**: a timeline by name or number. Leave it out to use the current one.
- **`item`**: the clip on the timeline whose Fusion comp you mean (its name, e.g. `Military_map.png`). Always pass it;
  without it the function uses whatever comp is open on the Fusion page.
- **`comp`**: which comp of that clip (almost always the first; leave it out).

## Read the project

Long replies come back short (dropped wires, layout issues, samples, big listings): `<field>_total` gives the real count and
`full_reply` the path of the complete JSON. Search that file (`grep`, `jq`) for the rows you need; don't read it whole.

| Function | Takes | Gives back |
|---|---|---|
| `bridge_status` | | whether Resolve is reachable |
| `info` | | project, timeline, playhead, frame rate, start frame |
| `projects`, `timelines` | | the lists |
| `tracks`, `clips`, `markers`, `media`, `settings` | `timeline`, `type`, `track` | what is on the timeline (in timeline frames) |
| `fusion_comps`, `fusion_tools` | `item` | the clip's comps; every node with its links |
| `read_values`, `sample`, `links` | `tool`, `ids` / `input_id`, `start`, `end` | a node's values, one value over a frame range, a node's wires |
| `keys` | `item`, `prefix` | animated inputs `{tool,input,keys:[[frame,value],...]}` in `inputs`; caps 200 inputs / 2000 keys, `truncated` marks the cap |
| `fusion_export` | `item`, `name` | the whole comp saved as a file (`bridge/snaps/export_<name>.comp`) |

Examples:
```
info()
clips(type="video", track=1, start=93678, end=94492, brief=true)
read_values(item="Military_map.png", tool="Map_3D_Camera", ids=["Transform3DOp.Translate.Z"])
fusion_export(item="Military_map.png", name="before_change")
```

`clips` filters overlapping clips in absolute record frames `[start, end)`.
Either bound may be omitted. `count` counts matches; `truncated` marks the 2000-row cap.
`brief=true` returns only name, track, start, end, type for each clip.

## Snapshots and rollback

Before `fusion_run`, `set_keys`, `fusion_delete`, `fusion_place_paste`, `fusion_tidy`, or `fusion_stack` with an
`item`, the Python client snapshots the item's active comp at most once per 10 minutes per timeline/item.
`quiet=True` skips this. A failed snapshot returns `snapshot_warning` and the edit continues.
Snapshots live in `bridge/snapshots/<project>/<timeline>/<item>/`; names are sanitized and only the newest 20 are kept.
For an item with multiple comps, open its active comp in Fusion if the bridge cannot identify it.

- `fusion_snapshot(item, label="manual", timeline="")`: export the active comp; returns `path`, `item`, `comp_name`.
- `fusion_snapshots(item, timeline="")`: list snapshots newest first, with `file`, `time` (YYYYmmdd-HHMMSS), `label`, `bytes`.
- `fusion_rollback(item, snapshot="latest", timeline="")`: load `latest` or a listed filename; returns `mode`, `loaded`,
  `kept_snapshot`, `comps`.

A rollback first saves the current state as `<time>_before-rollback.comp` (so it can be rolled back too); it never
deletes a comp. In Resolve 21.2 the import replaces the active comp in place (`mode: "replaced"`, live 2026-11-28);
if a version adds a comp instead (`mode: "added"`), the old one is kept, renamed `before rollback <time>`.
If import or load fails, the bridge restores the previous active comp and reports the error.

```python
fusion_snapshot(item="Military_map.png", label="before_change")
fusion_snapshots(item="Military_map.png")
fusion_rollback(item="Military_map.png", snapshot="latest")
```

## Change values, wiring and keys: `fusion_run`

Runs Lua inside the clip's comp, as one undo step.
- **Takes:** `item`, `run`, `label` (the undo name), and any extra values in `args` (read them as `args.x` or `ctx.args.x`). Names `comp`, `item`, `timeline`, `track`, `type`, `label`, `run` are refused in `args`: they select the clip/comp (use e.g. `path`).
- **`ctx` holds:** `comp`, `fusion`, `resolve`, `project`, `timeline`, `item`, `args`, `set_keys`. Without `item` it works on the comp
  open on the Fusion page (use that for project-level work: timelines, media pool).
- **Split clips:** a bladed Fusion clip = separate comp copies with the same name; address a piece with `item="#<n>"` + `track` (n-th item on the track; transitions don't count) and edit every copy. A still Loader needs `GlobalIn/GlobalOut` over its frames (0-0 = empty after frame 0).
- **Inner comps:** all comp tools accept inner names or `Compound/Inner` only when
  Resolve exposes the nested timeline through media-pool `GetTimeline()`.
  Names alone must be unique. Nested placement assumes normal speed.
- **Resolve 21.2 compound limit (live checked 2026-11-28):** `GetTimeline()` returns
  nil for `Military S3-S5` and `Tech S1_Top10`; `GetSubTimeline` is unavailable.
  `fusion_run`, `keys`, `sample`, `still`, `fusion_export`, and `fusion_tools`
  report this limit for their inner clips. No ownership or placement is guessed.
- Unique loaded `COMPS_Name` / file basenames remain a fallback for unqualified
  comp names. They can be stale; blank/generic names cannot identify inner clips.
  Loaded-only comps cannot supply `still` placement. Exports use `comp:Save`.
- **Write the code as one function:**
  ```lua
  function(ctx)
    local t = ctx.comp:FindTool("S1Fa_Merge3D")
    t:SetInput("Blend", 0.5)
    return { ok = true }
  end
  ```
- **Long code:** save it in a file and pass `run = "@lua:/absolute/path.lua"`.
- **Gives back:** whatever the function returns (plain numbers, text, tables).
- **Refused:** adding, removing or moving nodes (`Paste`, `AddTool`, `Delete`, `SetPos`); use the node functions below.
- **All or nothing:** when the run errors (syntax or at run time), its partial changes are undone and the error says so.
- Keys inside a run: `ctx.set_keys(spline, keys)` (relative handles; removes stray keys): [keyframes.md](keyframes.md).

## Add, remove and arrange nodes

These are the only way to change which nodes exist and where they sit. Each one is one undo step, and each refuses a
result that breaks the [layout rules](layout-rules.md).

| Function | Takes | Does |
|---|---|---|
| `fusion_place_paste` | `item`, `settings` (a .setting text or `@text:/path`), `connect` | adds the nodes next to what they connect to; `connect=["Map_3D_Scene.SceneInput16=MyGroup"]` also wires them and re-arranges the comp by its plan |
| `fusion_delete` | `item`, `names` | removes the nodes and any empty merge Fusion leaves behind; reports the wires that were cut |
| `fusion_tidy` | `item`, and the first time `lane` + `stacks` | arranges the whole comp by its plan; the first `lane`/`stacks` given are saved as the comp's plan |
| `fusion_stack` | `item`, `merge`, `group`, `name` | takes a merge and everything feeding it, lays it out; `group=true` packs it into one group |

Examples:
```
fusion_place_paste(item="Military_map.png", settings="@text:/path/TEST_Washington.setting",
                   connect=["Map_3D_Scene.SceneInput16=TEST_Washington"])
fusion_delete(item="Military_map.png", names=["TEST_Washington"])
fusion_tidy(item="Military_map.png")
fusion_tidy(item="S3_new.png", lane=["Map_3D_Camera","Map_3D_Scene","Map_3D_Renderer","S3_Cards","MediaOut1"],
           stacks={"world":["Map_World_BG","Map_3D_World_BG"], "paper":["Paper_","MediaIn2"], "s3":["S3_"]})  # names or prefixes
# a new post node after the renderer: pass the lane again with it; saved plans: resolve-bridge/bridge/layouts/<clip>.json
fusion_stack(item="Military_map.png", merge="S1Fa_Merge3D", group=true, name="S1_Factories")
```

`fusion_place_paste` reports `pasted, tidy refused: <rule>` plus pasted names after a layout refusal; empty pastes hint at higher-track Fusion ownership.

## Screenshots

Three kinds. Every picture costs a lot for Claude to read: take one only when numbers can't answer the question.

**A frame of the video** (`still`): exactly what the render shows at one frame, full size, plus a small preview.
```
still(item="Military_map.png", frame=120, name="dc_marker")
still(item="Military_map.png", frame=120, max_dimension=800, roi=[0.55, 0.30, 0.20, 0.20])   # small, cropped
```
With `item`, `frame` is a frame of that comp (frame 120 of the Military comp). Without `item`, it counts from the start of
the timeline. The picture lands in `resolve-bridge/bridge/snaps/`. More: [screenshots.md](screenshots.md).

**Several frames side by side** (`stills`): one sheet with a small picture of each frame, to compare beats at a glance.
```
stills(item="Military_map.png", frames=[100, 170, 182, 733])
```

`stills` without item uses timeline frames; bare sheet names go in `bridge/snaps/`, and missing extensions become `.jpg`.

**The Resolve window** (`snap`): a screenshot of the whole app as the user sees it (node editor, viewer, panels). Use it
to judge the node layout. `page="fusion"` switches to the Fusion page for the picture and back afterwards.
```
snap(page="fusion")
```

## Timeline (Edit page)

**Working inside a component (compound clip)** (live 2026-11-28): the user opens it (media pool double-click or
Open in Timeline), so its comps are loaded. Target a comp with `item="tool:<node only it has>"` (e.g. `tool:S4_China`;
refused if 0 or several comps match). For a paste, first make that comp current with a `fusion_run` on the same item
running `ctx.resolve:OpenPage("fusion")`; any call with another item makes that clip current again.
**Reading** a compound (read-only): `python3 resolve-bridge/bridge/tools/compound_comps.py <name>` exports the timeline (DRT) and writes each inner comp as a `.setting`.
No script can open a compound (21.2: no API call; the Clip menu by osascript and a click on its tab both failed); a
comp loads only after its clip has been shown once. Snapshots for `tool:` items use `comp:Save`; restore them by hand by opening the saved `.comp` in Fusion (automatic rollback is unsupported). Never
`OpenPage("fusion")` with a compound under the playhead: Resolve adds an empty comp to the compound that the API can't delete.
`still` of a compound: frame = record - clip start + its handle (20 at 24 fps). A stack copied
with `comp:CopySettings` + `bmd.writestring` needs a trailing comma on every line before pasting.

**Reusing groups from another comp** (`fusion_export`, then paste into a new clip): turn Loaders into MediaIn, move an
outside Loader into the group, shift keys and `time - N` expressions by the frame offset, raise Text+ GlobalOut.

**Wiring by script:** `ConnectTo(group.Output)` fails silently on group outputs; use `tool:ConnectInput("Input", group)`.

**Splitting a section clip** (one Fusion clip per scene): there is no split function and `CopyAttributes` with
`fusionEffects` copies no comp. Build the new scene in a **new** clip with a copied base, and before trimming the old
clip (`SetRightOffset(right + n, false, false)`), `fusion_export` the groups of the part you trim away. Never trim away
content you haven't exported or rebuilt. **After a trim, set `HoldLastFrame` = 1200 on every Loader**: a trimmed copy
ended with Loaders at `GlobalEnd = 0` and the flag vanished after frame 0 (2026-11-28).
**Copying a comp to another clip:** export it and load it with `fusion_rollback(item, snapshot=<file>)` after copying the
file into that clip's snapshot folder; in 21.2 the import keeps Loaders and replaces the active comp (checked by still).

**Decompose (21.2):** `TimelineItem:DecomposeInPlace()` exists but returns false on a "Render in Place" clip (tried 2026-12-23); "Decompose to Original" has no script command, the user right-clicks the clip. It returns true on compounds and nested timelines, so a Fusion clip can be copied by script: `CreateCompoundClip` on a duplicate timeline, append its pool item where needed, `DecomposeInPlace()` (keeps the comp). `SetKeyFrames(keys,false)` can change the LH of the next existing key: read it back.

**Fusion-composition clips (21.2):** Get/SetLeftOffset and RightOffset fail; trim with `SetStart(frame)` / `SetEnd(frame)`. `InsertFusionCompositionIntoTimeline()` ripples every track (voice split and pushed): undo with `SetPosition` of each later clip, then check the voice frames.

`timeline_use(name="Timeline 1 - test")` makes it current and returns `{previous, current}`; missing names error.

Clips can be moved with `TimelineItem:SetPosition({startFrame=..., trackIndex=...}, false)` or
`Timeline:MoveItems(items, {startFrame=..., trackIndex=...}, false)` (absolute timeline frames).
New plain Fusion clip with handles: [diagrams pitfalls](../../diagrams/references/pitfalls.md) "New clip" → "With handles".
Both move linked audio by default; pass `moveLinkedItems = false` (the second / third positional argument above) to leave it in place.

| Function | Takes | Does |
|---|---|---|
| `timeline_focus` | `keep` (clip names) | switches off every other video clip so Resolve processes only that section; remembers which clips it switched off (audio stays on) |
| `timeline_unfocus` | | switches back on exactly those clips; clips that were already off stay off |

Example (rule "Focus the timeline"):
```
timeline_focus(keep=["Military_map.png"])
timeline_unfocus()
```
A second `timeline_focus` before `timeline_unfocus` is refused, so the record of what was switched off is never lost.

| `pack_section` | `timeline`, `start`, `end`, `name`, `handles` (20), `brief` | packs every video clip inside [start, end) into one compound clip with hidden handles; audio stays outside |

Example (rules "One section = one compound clip" and "Handles on every component"):
```
pack_section(timeline="Timeline 1", start=93183, end=93322, name="Yuan section", brief=true)
```
- Handles come from unused footage, otherwise from a held still of the first/last visible frame (imported into the
  media pool bin "pack handles"). The visible range and every clip setting stay the same; three frames are compared
  before and after.
- Refused before any change: a clip or transition crossing the range edge, a title or Solid Color inside ("pack by
  hand"), clips partly on and partly off, a locked track.
- Actual Loader tools refuse before edits, listing names: use MediaIn (re-import empties Loaders); exported MediaIn text may resemble a Loader.
- Each compared frame reports `percent_differing_pixels` and `bbox`; on "VISUAL MISMATCH" it leaves the compound in place: compare the before/after frames by numbers first: the middle frame identical and ≤0.5% of pixels
  different in plate detail = filtering, keep it; anything missing (flags, plates) = undo by hand (delete it, put the
  clips back) before anything else.
- **Placing a clip** (voice, PNG) at a record frame: `MediaPool:ImportMedia`, then
  `AppendToTimeline({{mediaPoolItem=, startFrame=, endFrame=, trackIndex=, recordFrame=, mediaType=2}})` (2 = audio;
  `endFrame` is exclusive: `startFrame + length`, not `- 1`);
  check the track is empty there first.
- Pass `timeline=` on every `fusion_run` / `clips` call: the current timeline switched back to Timeline 1 between calls (2026-11-29). Placing a video file: `AppendToTimeline` with `mediaType = 1`, `endFrame = length`.
- **Only timelines ending `- test` are accepted** (e.g. "Timeline 1 - test", a copy of the real timeline).

`pack_section` puts status, warnings and `still_comparison` first.
`brief=true` returns those plus verified, manifest, and refusal reasons if present.
The manifest retains the full details, including clips and frame comparisons.

## When the functions themselves fail

**Python and MCP:** extra `fusion_run` values in `args` arrive as `ctx.args.X`.
`ctx.args.args.X` remains available for older scripts. Extra values win over
same-named outer values. `stills` exists only in MCP; with Python, loop `still`.

If a function answers with old rules or lacks a documented argument (`pack_section` refusing "- test", `still` without
`max_dimension`/`roi`), or every call answers "'NoneType' object is not callable", the tool server is stale: type `/mcp` and reconnect
`resolve-bridge`. Meanwhile the same functions work from Python:

```sh
cd resolve-bridge/bridge
../.venv/bin/python -c "import claude_bridge_client as c; print(c.call('info', {}, 30))"
```

## Offline helpers

- `check_comp.lua` adds `comp_type` (2D/3D), `merges2d` missing Background/Foreground inputs, and `dangling` outputs; 3D fields stay unchanged.
- `journal_add` validation errors name the field and rule, e.g. `task: 125 > 120 characters`.
- `voice_timing.py audio clips.json --out DIR` defaults json/csv to the audio folder; `--json`/`--csv` override paths; clips is an audio `clips` list with
  file/start/end/sourceStart/sourceEnd. Only clips with the same resolved source
  path as audio receive words (including split/trimmed uses). Missing `file` or
  unrelated sources are ignored; no matching clips is an error. Keep brief=false.
