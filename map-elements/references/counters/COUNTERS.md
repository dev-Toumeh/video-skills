# Counters

Part of [map-elements](../../SKILL.md).

## Definition

Shows a quantity such as a distance, speed or amount of money as a number that rolls up to its final value.
The number and its unit sit on the 3D map and move with the shot.

## Versions

| Name | Images | Definition | Reference |
|---|---|---|---|
| On-map rolling counter | <a href="assets/map-counter-uae.jpg"><img src="assets/map-counter-uae.jpg" alt="UAE rail counter showing 900 km on the Gulf map" width="400"></a> | A vertical column of values scrolls through a window beside a fixed unit. | [Fusion setting](assets/map_counter.setting) |

## How to use it

1. Use [`counter()`](scripts/counter.py) or run the same script from the command line to generate a `.setting`
   from the saved UAE counter. Copy a working group directly when the shot needs its existing edits.
2. Read the shot for the final value, unit, count start and finish frames, visible range and map position.
   Pass a unique group name, `--value`, `--unit`, `--start`, `--end` and `--out` (when the fade-out begins).
   Set `--pos X Y`, `--z` and `--scale` for placement where needed. The script makes the 13-line number column
   with a blank first line and retimes the scroll, fades and gate.
3. Paste and wire the setting with the [bridge](../../../resolve-bridge/references/adding-nodes.md). Connect the
   group's output to a free `SceneInputN` on the country's Merge3D, and place the group beside that merge.

```text
fusion_place_paste(
    item="<clip>",
    settings="@text:/path/to/counter.setting",
    connect=["<country_merge>.SceneInputN=<counter_group>"],
)
```

**Worked example — UAE rail counter**

From the counters folder, generate the UAE counter with its original value, unit, position and timing.

```bash
python3 scripts/counter.py --output /tmp/ARE_Counter.setting
```

In Gulf Trains, `ARE_Counter` scrolls from a blank line through 75 km increments to `900 كم`. The source
setting keys `_ScrollY` at comp frames 1800 and 1830 and opens the gate from 1794 through 1890. Its group
output feeds `ARE_Merge3D`. The preview is from the finished video at 1:17.5.

## Rules

- Use the [label font rules](../labels/LABELS.md#placement-all-styles) for units and mixed text.
- Keep each counter independent. Arrange existing nodes with `fusion_tidy` or `fusion_stack` according to the
  [layout rules](../../../resolve-bridge/references/layout-rules.md).
- Follow [Z order and show/hide](../z-order-and-write-on/Z-ORDER-AND-WRITE-ON.md). Replace inherited plane-opacity
  or image-Gain fade keys in the instance with Merge Blend keys over a transparent Background.
- If soft edges cut holes in other layers, give the counter its own renderer and map camera connection. Follow the
  [transparency sorting guidance](../countries/COUNTRIES.md) for compositing the result.
- Keep the `_Gate` Dissolve before the plane. Key Mix to 1 throughout the visible range and 0 outside it to select
  the empty input and avoid evaluating the hidden counter.
- Keep textures small and generate only the number columns needed.
- Run [check_comp.lua](../../../resolve-bridge/assets/check_comp.lua) for wiring and visibility. Check the count
  start and finish, gate range and final value, then inspect one visible frame.
