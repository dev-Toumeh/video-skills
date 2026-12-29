# Landing impact

Part of [map-elements](../../SKILL.md).

## Definition

Drops an element onto the map with a hard squash and two short hops. Dust spreads out from the element's alpha footprint.

## Versions

| Version | Style | Look | Example |
| --- | --- | --- | --- |
| v1 | `default` | Hard landing, sand dust | Egypt dam |

## How to use it

1. Import [`landing_impact`](scripts/landing_impact.py) from `scripts/` with NumPy, Pillow and SciPy installed. Use the existing ImagePlane3D's resting coordinates and scale. `impact` is a comp frame.

   ```python
   result = landing_impact(png, plane_name, x, y, rest_z, scale, impact, out_dir, fps=60)
   ```

2. Paste with `fusion_place_paste(item=item, settings="@text:" + result["setting"], connect=[wire])`. Use `result["connect"]` for `wire` and replace `N` with a free existing Merge3D input number. Read back the Loader's GlobalIn/GlobalOut and Loop: a paste can drop them.
3. Run `fusion_run(item=item, run="@lua:" + result["lua"])` to apply the three splines via `ctx.set_keys`.
4. At 60 fps, check impact −2 for the fall, +4 for the first hop and dust, +16 for the settled element, and +33 for the dust fade. Scale the offsets by `fps / 60` and round to the nearest review frame.

## Rules

- Park the drop under the map at Z −1.
- Set Loader Loop to 0 and PostMultiplyByAlpha to 1.
- Place the dust under the resting element.
- Regenerate dust for each element's alpha footprint.
