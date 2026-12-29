# Layout rules: how a comp stays organized

Linked from [JOBS.md](../../JOBS.md) → Fusion → "The comp stays organized".
Every rule below is checked by the bridge. A change that breaks one is **refused with an error** that names it.

## The picture

```
            Camera
  [stack] → Scene ← [stack]
  [stack] →   ↓   ← [stack]
  [stack]  Renderer  [stack]
              ↓
          post nodes (legend)
              ↓
          MediaOut1
```

- **The lane** runs down the middle: camera above the scene, then scene, renderer, post nodes, output.
- **2D comps** (diagrams): the lane is MediaIn → section group → MediaOut.
- **Each section is a stack** (usually one group), placed in a column left or right of the lane, feeding the scene.

## The rules

| # | Rule | Checked as | Refused? |
|---|---|---|---|
| 1 | No two nodes overlap | `stacked` | yes |
| 2 | A section sits in the columns beside the lane: at most 4 nodes sideways and 20 rows from what it feeds | `far` | yes |
| 3 | A wire into a group goes through a group input, never straight to a node inside it | `hidden` | yes |
| 4 | An opened group shows all its nodes; its panel covers only its nodes | `group` | yes |
| 5 | No stack wider than 6 columns: a longer chain flows down, feeders beside it | engine + tests | always built so |
| 6 | No crossing wires; nodes feeding one merge follow its input order (1 on top) | engine + tests | always built so |
| 7 | A group's inside flows toward its output; its input and output nodes sit on the top row, next to the ports | engine + tests | always built so |
| 8 | A group counts as one node, open or closed: opening a group never changes the layout | engine | always built so |
| 9 | A node a few rows from a loader that feeds several nodes | `stray` | no (warning) |
| 10 | **A group holds at most 35 nodes** (nested groups included, animation curves not): build with fewer nodes or make two elements. Over 35 only with `big_group_reason="<why there is no other way>"`, logged in `bridge/big_groups.log`. **Exception: a map-app country group `<ISO3>_Flag` (ESP_Flag, SYR_Flag, USA_Flag) and the groups inside it** (user, 2026-12-02) | `layout.too_big_groups`, before a paste or `fusion_stack(group=true)` | yes, with the reason |

## Only through the wrappers

| To | Use | Never |
|---|---|---|
| add nodes | `fusion_place_paste` (with `connect=[...]` to wire them in) | `Paste`, `AddTool` in `fusion_run` (blocked) |
| remove nodes | `fusion_delete` | `Delete` in `fusion_run` (blocked) |
| arrange the comp | `fusion_tidy` (the comp's lane and stacks are saved the first time and reused) | `SetPos` in `fusion_run` (blocked) |
| a merge and everything feeding it | `fusion_stack(merge, group=true)` | building the group by hand |

Values, wiring and keyframes stay in `fusion_run`.

## When a change is refused

The error lists the broken rules (e.g. `far TEST_Washington is 10 node widths across ...`).
1. A paste only places its own new nodes next to what they feed; **existing nodes never move on a paste**. A refused
   paste keeps the new nodes where they landed; a refused tidy puts every moved node back.
2. A paste that lands inside a group (a group open in Fusion's node editor) is removed again: show the top level, paste again.
3. **Whole-comp `fusion_tidy` only when the user asks**, never on a map-generator comp (it scrambles the app's stacks;
   user, 2026-12-02: "every time you are adding new components ... it's gonna make things messy").
4. Check anytime: `fusion_export`, then `python3 skills/resolve-bridge/assets/check_layout.py <export.comp>`.

Engine and tests: `resolve-bridge/bridge/layout.py`, `tests/test_group_view.py`, `tests/test_layout.py`.
How to add nodes: [adding-nodes.md](adding-nodes.md). How the engine works: [updating-the-bridge.md](updating-the-bridge.md).
