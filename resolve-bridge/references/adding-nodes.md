# Adding nodes

Part of the [bridge skill](../SKILL.md). The rules every result must meet: [layout-rules.md](layout-rules.md).

Nodes are added only with `fusion_place_paste`; removed only with `fusion_delete`; an existing merge and everything
feeding it is laid out or grouped with `fusion_stack`. Native `Paste`, `AddTool`, `Delete` and `SetPos` are refused.

## Adding a new element or section

1. **Write the nodes as `.setting` text** in a file: usually one group named after the section (e.g. `S3_Bases`), every
   node inside prefixed the same way.
2. **Name animation curves `<Tool><Input>`** (e.g. `S3_Dot_PlaneZOffset` for `S3_Dot_Plane`'s Z): Fusion renames a curve
   on paste otherwise; a curve on a user control is named after the control's label. Find a curve with
   `tool.Input:GetConnectedOutput():GetTool()`, never by its written name.
   Media in a section that will be packed: MediaIn (media pool), never Loader (`pack_section` re-imports the comp and
   Loaders come back empty).
3. **Check the file first:** `python3 skills/resolve-bridge/assets/check_layout.py <file.setting>`: the
   bridge arranges the comp around the group, not the nodes inside it, so overlaps inside a group stay.
4. **Paste and wire in one call:**
   ```
   fusion_place_paste(item="Military_map.png", settings="@text:/path/S3_Bases.setting",
                      connect=["Map_3D_Scene.SceneInput16=S3_Bases"])
   ```
   The nodes land next to what they connect to, are wired, and the comp is arranged by its saved plan.
5. **Check:** `check_comp.lua` with the section's prefix (wiring, show/hide frames).

## When it goes wrong

- **Refused with a layout rule** (`stacked`, `far`, `hidden`, `group`): nothing was changed; see [layout-rules.md](layout-rules.md).
- **A curve or block copied out of an exported comp** (`fusion_export`, CopySettings): every line before a closing `}` needs a trailing comma, or the paste drops it.
- **"paste incomplete" for a curve:** it was pasted under another name; name it `<Tool><Input>` (step 2).
- **Every paste refused, even a single node** (Resolve side): most often a group is open in Fusion's node editor (2026-12-02); close it so the top level shows. Pastes open the Fusion page themselves; other causes are a
  clip on a higher track taking the Fusion page (disable that track, paste, restore it), a comp left locked by a crashed
  script (`comp:Unlock()` in a loop until it is free), or a very heavy comp: close and reopen the project.
- **"refused … nothing was changed" after a paste:** check with `fusion_tools` before pasting again: the nodes may be in
  and only the tidy refused (always on a fresh comp, which has no lane plan yet: arrange it once with `fusion_stack`).
- **A post group after the renderer** (cards, attribution) pastes unwired even when its input is published: `connect=`
  wires group outputs only; wire its input with `fusion_run` (`grp.<Input>:ConnectTo(renderer.Output)`), then check.
- **`connect=` to a Merge3D `SceneInputN` that doesn't exist yet** reports "connected" but wires nothing: use a free
  existing input, or `tool:ConnectInput("SceneInputN", group)` in `fusion_run`, and read the wiring back.
- **A fresh Fusion clip** holds `MediaIn1` plus `Left`/`Right` audio tools: remove them with `fusion_delete`, then give
  the comp its plan once with `fusion_tidy(lane, stacks)` ([functions.md](functions.md) example).
- **Copying nodes from an export:** `fusion_export` writes a MediaIn as `Loader { ... MediaID ... }`; turn it back into
  a MediaIn before pasting into a section that will be packed.
- **Replacing a group:** paste the new one first (under a new name), check it, then `fusion_delete` the old one.
- **New media for a node:** import it with `ctx.project:GetMediaPool():ImportMedia({path})` in `fusion_run`, then set the
  MediaIn's `MediaID` to the new clip's id (and `MediaSource` = MediaPool: a new MediaIn defaults to Timeline).
- **Deploy by paste, never `ImportFusionComp`** of a hand-edited comp: its plain Loaders stay unlinked and render nothing.

How the engine does all this (paste shifts, group views, ports): [updating-the-bridge.md](updating-the-bridge.md).
