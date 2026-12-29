# Updating the bridge

Part of the [bridge skill](../SKILL.md). For changing the bridge itself (new functions, fixes) and for keeping it working
after a DaVinci Resolve update. Changes that touch the project outside Fusion (clips, markers, media) only with the user's OK.

## After a DaVinci Resolve update

Run `cd resolve-bridge && .venv/bin/python bridge/tools/update_check.py` before any other work: six checks,
PASS/FAIL each, and what changed in Resolve's scripting since the last checked version. Fix what fails.

## Where the code lives (`resolve-bridge`)

| Part | File |
|---|---|
| Operations that run inside Resolve | `bridge/claude_bridge.lua` (the `OPS` table) |
| Python side: wrappers, guards, backups, plans | `bridge/claude_bridge_client.py` |
| The function list Claude sees | `mcp/server.py` (`SPECS`, descriptions, `REQUIRED`) |
| Layout engine | `bridge/layout.py` |
| Engine scripts (the only ones allowed native node calls, `ENGINE_SCRIPTS`) | `bridge/swap_groups.lua`, `bridge/replace_nodes.lua`, `bridge/pack_section.lua` |
| Saved layout plans, focus record, last checked Resolve version | `bridge/layouts/` |
| After a Resolve update | `bridge/tools/update_check.py` |
| Tests | `tests/`, `bridge/tests/`, `mcp/tests/` |

## Rules for a change

- A new op: a function in `OPS`; wrap calls that can fail in `safe(...)`; return plain, small tables.
- Then: `.venv/bin/python -m pytest -q`, and `/mcp` → reconnect `resolve-bridge` (the tool server keeps old code).
- No per-request Console prints in Lua (Resolve crashed in `PrintF`).
- Tool servers that import `DaVinciResolveScript` run with `PYTHONDONTWRITEBYTECODE=1` (a `__pycache__` in the app
  bundle broke its signature).
- Official API reference: `/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/`
  (`DaVinciResolveScript.pyi`, `CHANGELOG.md`) and `Developer/Fusion/`.

## Engine notes (how Fusion really behaves)

- **Pastes shift:** Fusion places pasted nodes relative to its view; the bridge moves every pasted node back to its
  written position.
- **Renamed curves:** a curve shared by two nodes is renamed on paste (`<Tool><Input>`); check inputs, not names.
- **Deleting a group** can leave an empty `Merge1` in front of MediaOut1; the delete wrapper removes it.
- **Published group inputs** are saved on the inner node (`SourceOp` = the outside tool); the group's `InstanceInput`
  is what makes the wire visible. A wire into a group must be restored on the inner node after a re-paste.
- **Group view:** `Size = {w, h, left inset, top inset}`; opened, the panel spans x −left…w−left and y −top…h−top from the
  group node; inner nodes show at pos + `Offset` (`layout.group_panel`, locked by `tests/test_group_view.py`).
- **Positions:** file `Pos` = (110·gx + 55, 33·gy + 16.5) in `FlowView:SetPos` grid units; nodes can only be moved
  while their comp shows on the Fusion page (the bridge opens it and restores page and playhead).
- A node's group: `tool:GetAttrs().TOOLH_GroupParent`.
- Timeline clips: `TimelineItem:SetPosition({startFrame=, trackIndex=})` / `Timeline:MoveItems` move linked audio too
  unless told not to; `Timeline:DeleteClips` and `AppendToTimeline` work on the current timeline only.
- Layout code to reuse: the map app's `map-generator/fusion/flow_layout.py` (`arrange_country_stacks`).

## Reading a saved project without Resolve

- The project library: `~/Library/Application Support/Blackmagic Design/DaVinci Resolve/Resolve Project Library/Resolve Projects/Users/guest/Projects/<project>/Project.db`.
  Read it with `immutable=1` (copy it first); never write it.
- A comp inside it: table `Sm2TiCompositionTable`, column `CompositionBA`: 4-byte big-endian size + zlib → a Qt map whose
  `0_data` holds a header, a NUL, a 4-byte little-endian size and a second zlib stream with the tools table. This is the
  last saved state, not what is open now.
