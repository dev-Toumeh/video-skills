---
name: resolve-bridge
description: Live scripting connection to the open DaVinci Resolve project - what the bridge is, how it works (functions, organized comps, checks, backups), its rules (names, freezes, one session, organized comps), and what to do when it misbehaves. Use before any live work in Resolve.
---

# The bridge

Part of [JOBS.md](../JOBS.md).

## What it is

The bridge (`resolve-bridge`) lets a connected agent read and change the **open Resolve project** without clicking.
Each request sends a small Lua script into Resolve and reads the answer back (~0.15 s; a still ~4 s). Nothing needs
starting: Resolve Studio only has to be open. Every edit is one undo step in Fusion (Cmd+Z takes it back).

## How it works

| Piece | What it does | More |
|---|---|---|
| **Functions** | MCP calls (`mcp__resolve-bridge__*`) to read and change the open project; each call runs inside Resolve and answers back | [functions.md](references/functions.md) |
| **Snapshots** | Automatic comp snapshots before edits (every 10 min per clip); one-call rollback, which saves the current state first | [Snapshots and rollback](references/functions.md#snapshots-and-rollback) |
| **Organized comps** | Nodes are added, removed and arranged only through the node functions, following each comp's saved lane and stacks; a messy result is refused | [layout-rules.md](references/layout-rules.md) |
| **Adding nodes** | How to add an element or a section (write it, paste and wire it in one call, check it) and what to do when it goes wrong | [adding-nodes.md](references/adding-nodes.md) |
| **Keyframes** | Setting and moving animation keys by script without breaking the curves | [keyframes.md](references/keyframes.md) |
| **Screenshots** | Getting a picture of a frame, several frames, or the Resolve window, and when it's worth the cost | [screenshots.md](references/screenshots.md) |
| **Checks** | Two scripts that check a comp without a screenshot: `check_comp.lua` says whether every element is connected and on which frames it appears and disappears; `check_layout.py` says whether nodes overlap, sit far from their stack, or hide inside groups | [check_comp.lua](assets/check_comp.lua), [check_layout.py](assets/check_layout.py) |
| **Safety** | What freezes or crashes Resolve, and how to check after a crash | [freezes-and-crashes.md](references/freezes-and-crashes.md) |
| **Backups** | Before a supported mutation in Resolve (at most once every 30 minutes), the bridge copies the whole project as Resolve last saved it. It keeps the newest 10 copies per project; to recover, put a copy back in the project library with Resolve closed | `resolve-bridge/bridge/backups/` |
| **Media** | Why a clip shows "Media Offline", how to recognise the cause, and how to point it back at its file | [offline-media.md](references/offline-media.md) |
| **History** | The bridge's old notes and the stories behind today's rules (much of it outdated: Resolve 21.1 era, old screenshot method). Read only when a rule seems odd | [history.md](references/history.md) |

## Start

1. Load the tools with ToolSearch (only their names are known at the start).
2. `bridge_status` → `info` (project, timeline) → `clips` (the clip's name is the `item` for every comp tool).
3. Work: values, wiring and keys with `fusion_run`; nodes with the wrappers.

## Rules

### General

- **Check names first.** Project and timeline before any change; always pass `item`.
- **Never read an image or 3D input or output** (`GetInput`, `Output:GetValue`): it freezes or crashes Resolve; the bridge blocks output reads. More: [freezes-and-crashes.md](references/freezes-and-crashes.md).
- **One session at a time.** "bridge busy" means another session holds it: wait or ask.
- **Render only with the user's OK.** No clicking in the Resolve window without asking.
- **After every DaVinci Resolve update, run the update check** before any other work (see [updating-the-bridge.md](references/updating-the-bridge.md)).

### Nodes and layout

- **The comp stays organized.** Nodes only through the wrappers; anything else is refused. Rules: [layout-rules.md](references/layout-rules.md).
- **Keys by script follow the key rules** (relative handles, all keys in one call). More: [keyframes.md](references/keyframes.md).

### Checking

- **Numbers before images.** `check_comp.lua` after every change; a still only when a picture is needed. More: [screenshots.md](references/screenshots.md).

## When it misbehaves

| Symptom | Fix |
|---|---|
| "Resolve Studio is not running" | Ask the user to open Resolve. |
| "bridge busy (used by pid ...)" | Wait, or ask the user to close the other session. |
| A call runs for minutes, later calls stall | Old bridge code loaded: `/mcp` → reconnect `resolve-bridge`. |
| "'NoneType' object is not callable", old rules, a documented argument missing | Stale tool server: `/mcp` reconnect, or the Python way in [functions.md](references/functions.md). |
| "native node changes are blocked" / "... refused: it breaks the layout rules" | Use the wrappers; see [layout-rules.md](references/layout-rules.md). |
| `still` fails: "refused seek" / "seek mismatch" | [screenshots.md](references/screenshots.md) (with `item`, `frame` is a comp frame). |
| Paste refused, even one node | [adding-nodes.md](references/adding-nodes.md). |
| "Media Offline" | [offline-media.md](references/offline-media.md). |
| Resolve froze or quit | [freezes-and-crashes.md](references/freezes-and-crashes.md). |
| An element vanished after a paste or a longer clip | Export a still (`still`) and check wiring with `links`, never `Output:GetValue` (blocked: crashes Resolve); usually a Loader stopped at frame 0: set `HoldLastFrame` = 1000 on every Loader. |
| Render shows a texture over black | A see-through full-frame plane needs `MtlStdInputs.Diffuse.Opacity` < 1 (memory `paper-overlay`). |
| A Switch's `Which` reads back 1 | It always does through the API: judge it by a still. |
| Comp lags or scrubbing stalls with nothing else to blame | Replace the Renderer3D with a fresh one (an old node can go bad with no wrong setting); set the new one to `RendererOpenGL`, never leave the default Software. |
| Map overlays flicker, break into blocks or seem to lag while the camera moves | The Renderer3D is on Software: set `RendererType` = `RendererOpenGL` (map planes only 0.00001 apart z-fight in Software). |
| Viewer all white or black, render fine | Viewer, not comp: [motion-templates](../motion-templates/SKILL.md) "When something looks wrong". |

## Updating the bridge

For changing the bridge itself (new functions, fixes) and for checking it after a DaVinci Resolve update: where each piece
of code lives, the rules for a change, how the engine works, the update check. [updating-the-bridge.md](references/updating-the-bridge.md)

Related: the [journal](../journal/SKILL.md) skill (its code lives in the bridge's folder, but it is not a Resolve tool).
