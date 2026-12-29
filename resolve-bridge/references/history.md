# resolve-bridge history (dated stories behind the rules; read only when a rule needs its background)


### Operations

`timeline` (in any op's args) picks a timeline by name or 1-based index;
default is the current one.

| op | args | returns |
| --- | --- | --- |
| `ping` | | `{pong, time}` |
| `info` | | product, version, project, timelineCount, current timeline (name, start/end frame, start timecode, playhead, frameRate, width, height, track counts) |
| `projects` | | projects in the project manager's current folder, current one |
| `timelines` | | `[{index, name, current, startTimecode}]` |
| `tracks` | `timeline` | per type (video/audio/subtitle): `[{index, name, items}]` |
| `clips` | `type` ("video"), `track` (1), `timeline` | `{count, items: [{index, name, start, end, duration, sourceStart, sourceEnd, enabled, color, file, media}]}` (timeline frames; max 2000) |
| `markers` | `timeline` | `[{frame, color, name, note, duration, customData}]` |
| `media` | `depth` (3) | media pool tree: `{name, clips: [{name, file, duration}], folders: [...]}` |
| `settings` | `name` (optional) | one project setting, or all of them |

Fusion compositions are picked by `item` (a timeline item's name, or its
index on `type`/`track`, default video 1) and `comp` (name or index, default
1). Without `item`, the composition open on the Fusion page is used.

| op | args | does |
| --- | --- | --- |
| `fusion_comps` | `item` | `{item, count, names}` |
| `fusion_tools` | `item`, `comp` | every tool: `{name, type, group, links: [{input, from}]}` |
| `fusion_export` | `item`, `comp`, `name` | Resolve's `ExportFusionComp` writes `export_<name>.comp` (the whole composition, readable as a .comp); returns `{path}` |
| `fusion_paste` | `item`, `comp`, `settings` (.setting text), `label` | `comp:Paste()`, **one undo step**. Works since 2026-10-25: the bridge parses the text itself (see below) |
| `fusion_run` | `item`, `comp`, `run` (Lua `function(ctx)`), `label` | runs `run(ctx)` with `ctx.comp`, `fusion`, `resolve`, `project`, `timeline`, `item`, `args`, inside `StartUndo`/`EndUndo` and `Lock`/`Unlock`: **one undo step**; returns what `run` returns (plain values) |

Anything else answers `unknown op`.

### Editing compositions

The user asked for real Fusion access (2026-10-24). Edits go through
`fusion_paste` and `fusion_run` only:

- Each is one named undo step (`label`): Cmd+Z in Fusion takes it back.
- Before the first edit in 30 minutes, the client copies the open project's
  `Project.db` (Resolve's last saved state) to `resolve-bridge/bridge/backups/`.
- Inspect first (`fusion_export` or `fusion_tools`): the user edits by hand
  too, and the saved state may differ from what you remember.
- Pass code and node files with the client's file values: `"@lua:<file>"`
  inserts Lua code (the `run` function), `"@text:<file>"` a file's text (a
  `.setting` for `settings`). Strings are sent as Lua long strings, so
  Arabic and any other text arrive verbatim.

```sh
# Set one input on a tool of the "main" composition.
cat > /tmp/edit.lua <<'LUA'
function(ctx)
  local t = ctx.comp:FindTool("Map_Wide")
  t:SetInput("Blend", 0.5)
  return { ok = true }
end
LUA
python3 claude_bridge_client.py fusion_run '{"item": "main", "label": "Claude: map blend", "run": "@lua:/tmp/edit.lua"}'
```

## Adding nodes and keys by script

**Adding nodes: paste a table parsed in Lua (works, 2026-10-25).** Only
Fusion's *text parser* is broken here: `bmd.readstring` errors with "attempt
to index a string value", but `comp:Paste(table)` works. A .setting is a Lua
table, so read it with `loadstring` in an environment where every unknown
name is a constructor: `Name{...}` → that table with `__ctor = "Name"`, and
`ordered()` → the table. The bridge's `fusion_paste` does this now
(`readsetting`); inside a `fusion_run`, copy it (see
`resolve-bridge/generators/stroke_tracks/build.lua`, which pastes 24 shape tools
with expressions and an instanced tool in one step). Paste keeps names, inputs,
expressions, `SourceOp` instances, groups (nested too) and their published
inputs/outputs, **but not links to another group's outputs**. **Clear the selection first**
(`FlowView:Select()`): pasting a 3D node while another 3D node is selected makes
Fusion add a Merge3D joining them (a stray `Merge3D4` on 2026-10-25), like `AddTool`
at the default position. Connect links to group outputs with `ConnectInput`
after the paste (`FindTool` and `ConnectInput` work across group borders). Set
positions afterwards with
`FlowView:SetPos`. Check every expected name exists and the tool count grew by
exactly that many; delete what arrived if not.
**Grouping loose nodes after the fact (2026-10-27, both Saudi counters):** Fusion can't move
nodes into a group by script, so export the comp, cut the nodes' blocks out of the text, wrap them
in a `GroupOperator` (drop inner `Input`s whose `SourceOp` is outside; publish image inputs and
controls as `InstanceInput`s), then in one `fusion_run` delete the loose nodes, paste the group and
reconnect the outside links to the inner tools with `ConnectInput`. Keyframes, splines and modifiers
come along. Tool: `resolve-bridge/generators/counter/group_counter.py` + `group_counter.lua`.
`fusion_run` hands the request's own fields to `ctx.args` (put extra args at the top level, not in
an `args` object).
**MCP tools fail with "'NoneType' object is not callable" while Resolve answers** (2026-10-29): the
MCP server process is stale; call the same ops from Python instead: `cd resolve-bridge/bridge &&
python3 -c "import claude_bridge_client as c; print(c.call('fusion_run', {'run':'@lua:/path.lua'}, 60))"`
(also `fusion_paste`, `c.snap()`); `/mcp` reconnect fixes the MCP itself.
**Paste refused for everything, even one Background (2026-10-29, again):** `comp:Paste` returned
false with no leftover lock and the page switch Edit->Fusion didn't help; closing and reopening the
project in the Project Manager fixed it. Test with a one-tool paste before pasting real groups.
**`fusion_paste` can answer `pasted: true` and add nothing** (UAE_Train, 2026-10-26; the
same paste worked on retry). Always look the names up right after, and retry once. Separately,
`comp:CopySettings`, `tool:SaveSettings()` (no path) and `comp:Paste` of `bmd.readstring` output
still fail in the bridge ("attempt to index a string value") while they work in the Console and by
hand: a limit of menu scripts in free 21.1, not a broken comp.

**Keyframes by script:** `spline:SetKeyFrames({ [f] = { v, LH = {...}, RH = {...} } }, true)`
takes the handles **relative to the key** (frames, value), unlike the absolute handles in
.comp/.setting text (which a paste takes as written). Absolute values there make each
segment bulge and jump at the next key (see camera-moves.md). Read back per frame.
**Moving keys in time:** in Studio 21.1.2 (checked 2026-10-29) `GetKeyFrames()` returns handles
already **relative** to their key (Doha pop: `RH = {2, 0}`), the same form `SetKeyFrames` takes, so copy
them unchanged; subtracting the key frame broke the Kuwait label curves. (Older note, free 21.1:
`GetKeyFrames()` returned handles as absolute `{frame, value}`;
`SetKeyFrames` reads them as relative.) Copying keys unchanged works, but shifting a key by `d`
and adding `d` to its handles sends them `d` frames away (2026-10-27: Oman pops became a 0 → 1.15
jump in one frame). To move keys, write fresh relative handles (pop: `[f-6]={0,RH={2,0}}`,
`[f]={1.15,LH={-2,0},RH={1.33,0}}`, `[f+4]={1,LH={-1.33,0}}`), then sample the curve.
`DeleteKeyFrames(-1e6, 1e6)` deletes nothing; use the real frame range. `DeleteKeyFrames(lo, hi)`
keeps the key at `lo`: delete one key with `(f - 0.5, f + 0.5)`.
**`SetKeyFrames(keys, true)` replaces every key on the spline** (2026-10-29, flag fades: a second call
for the fade-in wiped the fade-out, and vice versa). Write all keys in one call. After `AddModifier`,
that one call also removes the stray playhead key.
**Animating a static input:** `tool:AddModifier(id, "BezierSpline")` also adds a key **at the playhead**
with the old value; `SetKeyFrames` then merges with it (2026-10-27: Saudi lines turned green, then
back to red at the playhead key 1674). Delete every key you didn't set, then sample a frame after
the last key. A `GetInput(id, f)` in the same run can read stale values; check in a new run.

New media goes into the pool from `fusion_run` with `ctx.project:GetMediaPool():ImportMedia({ path })`; `item:GetMediaId()` gives the id; a MediaIn needs `t:SetInput("MediaID", id)`.

Inside `run`, use Fusion's object API (`comp:FindTool`, `comp:AddTool`,
`tool:SetInput`, `tool:ConnectInput`, `tool.Input = other.Output`, keyframes
via a `BezierSpline` modifier); see the `davinci-resolve-fusion` skill.

### Reading a whole composition without the bridge

`Project.db` in the project folder (above) is SQLite. Table
`Sm2TiCompositionTable`, column `CompositionBA`: 4-byte big-endian size +
zlib → a Qt map whose `0_data` value is a header text (`Composition { … ,
Compressed = true, }`), a NUL, a 4-byte little-endian size and a second zlib
stream: the tools table (`{ ToolName = Type { … }, … }`, with a trailing
NUL). Copy the database first; this is the last *saved* state.

## Don't freeze Resolve

- **`fusion_run` from a file:** pass the plain path or `@lua:/path.lua`, never `@/path` (2026-11-24: that call sat for minutes and never ran). Scripts using `comp.CurrentFrame.FlowView` need the Fusion page open (`OpenPage('fusion')`, then back); on Edit it is nil.

- **Resolve freezes (deadlock) during a request**: the beat stops and Resolve
  sits at a few % CPU. Seen 2026-10-25: a probe called `tool:GetInput(id)` on
  *every* input of `Map_3D_Renderer` and the Merge3D tools, including image and
  3D-scene inputs. `sample <pid>` showed the main thread stuck in
  `Input::GetSourceTagList` → `MsgPort::Wait` for good: it never recovers, so
  force quit. **Only `GetInput` inputs whose `INPS_DataType` is Number, Point,
  Text or FuID**; to see what feeds an image/scene input use
  `inp:GetConnectedOutput()`, never its value.

## Getting a frame image (2026-10-25)

- **Never call `Save` on a Fusion image object** (`output:GetValue(t):Save(path)`):
  it exists, but it crashed free Resolve 21.1.1 (wrote a 0-byte PNG, then Resolve quit,
  and again on every bridge restart until the request was removed).
- A temporary Saver + `comp:Render{Start=t, End=t, Tool=saver, Wait=true}` returns
  false and writes nothing; Savers don't render from scripts here.
- **Full-resolution frame: the `still` op** (2026-10-25, verified):
  `claude_bridge_client.py still '{"frame": 420, "item": "main"}'`. It switches to the
  Color page (stills and playhead moves only work there), reads the playhead *there*
  (on the Fusion page timecode calls don't reflect it), moves, exports the whole
  timeline frame (all tracks), then restores playhead and page (~3 s flick). `frame`
  counts from the timeline start, or with `item` from that clip's start in comp frames;
  no `frame` = where the playhead is. The client moves the PNG to `resolve-bridge/bridge/snaps/`
  and adds a 1600 px JPEG (`preview`) to look at. Replaces `examples/gulf_trains_east/still.lua`.
- **What the user sees**: a macOS screenshot of the Resolve window only,
  `resolve-bridge/bridge/snap_window.sh` (iTerm2 needs Screen Recording permission); no change in Resolve.

## Extending the bridge

- Add an operation as a function in the `OPS` table of `claude_bridge.lua`.
  Wrap API calls that can fail per item in `safe(...)`, return plain tables
  (no Resolve objects; they can't be serialized), and keep answers small:
  everything goes into `Fusion.prefs`.
- Fusion edits exist (`fusion_paste`, `fusion_run`, see above). Other
  operations that change the project (add markers, move/trim clips, import
  media) are not there on purpose: add them one at a time, only with the
  user's explicit OK, and say what each changes.
- An MCP server that imports `DaVinciResolveScript` wrote a `__pycache__` into the app bundle and broke its signature: run such servers with `PYTHONDONTWRITEBYTECODE=1`.

## Did Resolve crash? (crash_check.py)

`python3 resolve-bridge/bridge/crash_check.py` lists Resolve crashes since its last run
(`--all`: every one still in Resolve's logs), with the Fusion/Lua/Qt frames of the crashing stack.
Run it at the start of a session. A crash in `PrefsChanged`, `CustomColor`, `PrintF` or a script
thread while the bridge ran points at the bridge; anything else is probably Resolve itself.

**No Console print per request (2026-10-27).** Resolve crashed (signal 10) in
`FusionDoc::PrintF` → `ObtainMutex` from the bridge's script thread: it printed one Console line per
answered request, and after hundreds of requests a print collided with Fusion's own work. The bridge
now prints only once at start and once at stop. Don't add per-request `print`s back (the answer is
in the prefs, and `claude_bridge_client.py status` shows the progress). A separate crash the same day,
signal 11 in `CopyImageToGTexture` (a GPU texture upload), happened while large 3840×2160 RGBA
textures (the Bahrain close-up, extra track renders) were on screen. Watch for it if it comes back.

**After building nodes by AddTool instead of paste (paste refused), check every element is wired** (2026-11-27,
Military factories: 17 nodes created, but `S1Fa_Missiles_Plane`/`_Label_Plane` never reached `S1Fa_Merge3D`, so the
missile icon was simply missing). List the Merge3D's connected inputs and compare with the expected planes.
**`still` fails with "Resolve refused seek" / "refused to restore playhead"** when the Fusion page is open and
`GetCurrentTimecode()` returns None: `OpenPage('edit')` first, then call `still` (frame = timeline frame - 86400).

## Old mailbox mode (free Resolve, before Studio)
A stuck mailbox loop was freed with `fu.SetPrefs("Global.ClaudeBridge.Instance", "x")` from Python. Studio uses direct calls.
