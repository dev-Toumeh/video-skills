# Labels

Part of [map-elements](../../SKILL.md). Everything about labels lives in this folder: code, styles, pictures, rules.
This page is the general part. **To use one style, read only its page** from the table below.
Background, old methods, legacy code and open work: [history](references/history.md).
Changing the label code itself: [changing-label-code](references/changing-label-code.md).

## Versions

Pick the style by what the label is for, then read only that style's page.

| name          | images                                                                     | Use it for                   | Made for | Camera | Called with    | Details                                     |
| ------------- | -------------------------------------------------------------------------- | ---------------------------- | -------- | ------ | -------------- | ------------------------------------------- |
| `pill`        | ![pill](assets/pill.png) Ivory card, text in a colour you pass             | A tag on a country or flag   | 16:9     | on-map | `tag()`        | [pill.md](references/pill.md)               |
| `charcoal`    | ![charcoal](assets/charcoal.png) Dark grey card, white text                | A tag that must stand out    | 16:9     | level  | `tag()`        | [charcoal.md](references/charcoal.md)       |
| `outline`     | ![outline](assets/outline.png) Coloured text, ivory outline, no card       | A name over water            | 16:9     | on-map | `tag()`        | [outline.md](references/outline.md)         |
| `leader`      | ![leader](assets/leader.png) Grey box, line to a ring + dot                | A city on a route            | 9:16     | level  | `city_label()` | [leader.md](references/leader.md)           |
| `screen-flat` | ![screen-flat](assets/screen-flat.png) Grey box beside a yellow ring + dot | A city, fixed size on screen | 9:16     | screen | `city_label()` | [screen-flat.md](references/screen-flat.md) |
| `marker-box`  | ![marker-box](assets/marker-box.png) Grey box above a plain dot            | A single city reference      | 16:9     | level  | `city_label()` | [marker-box.md](references/marker-box.md)   |


### Adding a new style

1. Add one entry to `STYLES` in [label.py](scripts/label.py). No other code changes.
2. Match it to the original by measurement, following [design-to-template](../../../element-builder/references/design-to-template/DESIGN-TO-TEMPLATE.md).
   It counts as **built** only when it is within 2 px of the original (box size, padding, corners, marker size, gap).
   Never judge by eye.
3. Run the tests ([changing-label-code](references/changing-label-code.md)).
4. Add its picture to `assets/`, its page to `references/` and a row to the table above.

## Use

Two functions in `label.py` make every label:
- `tag(text, lon, lat, frame, end, prefix, style=...)`: `pill`, `charcoal`, `outline`.
- `city_label(text, lon, lat, frame, end, prefix, style=..., side='e', ring_color=...)`: the marker family
  `screen-flat`, `leader`, `marker-box` (ring/dot at the exact place, box on `side`). A side without measured or source-derived geometry for a
  style is refused with an error. Supported sides and source derivations are below.

```python
import sys; sys.path.insert(0, 'skills/map-elements/references/labels/scripts')
from label import tag
text = tag("أكبر مستورد للنفط", lon=107.5, lat=31.0, frame=22, end=159, prefix="E2_Tag", style="pill", color=(0.843, 0.149, 0.180))
```
Write `text` to a `.setting`, then paste it. Shadowed tags use the 2D wiring from `links(cfg)` below; unshadowed 3D labels connect to `<scene Merge3D>.SceneInputN`.

| Input | Meaning |
|---|---|
| `text`, `lon`, `lat` | What it says, and where (real place) |
| `frame`, `end` | Comp frame it appears (a few frames before its word); last comp frame |
| `pop` | How fast it pops: (frames to the peak, frames to settled), e.g. `(6, 10)`; bigger = slower. Default per style |
| `drop` | 3D labels: `True` = drop-in effect instead of the pop (waits under the map, falls from Z + 1.6 over 10 frames) |
| `shadow` | Tags: `None` = style default (pill, charcoal on), `True` = soft shadow, `False` = none; shadowed 3D tags render on their own renderer; wire with `links(cfg)` |
| `prefix` | Group name; every node inside starts with it |
| `style`, `color` | Look; `color` = text colour when the style asks for it (`pill`) |
| `text_deg` | Letter height in map degrees. Default: tags (pill, charcoal, outline) 3.1 = the E2 tag; marker labels 1.235 |
| `behaviour`, `camera` | `on-map` / `level` / `screen`; None uses the style default; camera defaults to `Map_3D_Camera` |
| `screen_text_px` | Letter height at 3840-wide output; None uses the style default, `100 × 3840 / 2160` from Syria |

How it works: Text+ draws the text and its box (Border Fill), so the box always fits; a fixed wide canvas never clips;
the label is its own plane at lon/lat with an optional shadow plane, a pop (or the drop-in effect) and a slow float. `check_in_frame()` errors
if the camera loses the label.

Use `links(cfg)` after paste for `screen` and shadowed 3D tags (`screen_links` remains an alias). Connect the group's `SceneInput` (screen Locator) or `Camera` (shadowed 3D scene) to the map camera, then merge the group over the map renderer in 2D. `Merge` and `Renderer3D` in the returned pairs are caller-owned tool-name placeholders; route that Merge downstream. Set `comp_size=(2160, 3840)` for Syria’s portrait output; it defaults to `(3840, 2160)` and must match the comp. The tag renderer sets `SceneInput` to its own scene, `RendererType` to `RendererOpenGL`, and explicit `Width`/`Height` with `UseFrameFormatSettings=0` to match that size. Its outer scene keeps the camera outside the label's parallax correction.

## Placement (all styles)

Use the existing project’s look, with all new instances built with `label.py`. Arabic-only text uses Damascus Bold;
pass `font='Arial'` for Latin letters or digits (`label.py` does not detect them).
Keep one short line at wide framing; two lines are unreadable. Over a flag, use `pill` with text in the flag’s colour;
over water, use `outline`.
City markers use real lon/lat from the package.
Keep symbolic labels inside geometry, away from borders/coasts; widen the shot when crowded.
Screen labels cover all map layers and can collide in wide shots; check the spoken frames, not coordinates alone.

Read the highest paper/border Z before placement. Low to high: plate, close-ups, flags, borders,
tracks, dots, icons, labels. Avoid equal Z. Military paper=.006 / elements≈.0068;
Gulf dots=.00207 / icons=.0025 / labels=.01 are examples, not universal settings.
The default z in `label.py` (.0076) must be adapted to the comp. Plane texture scale is relative to 3840 px;
a 1200 px canvas needs ×3840/1200. `check_in_frame()` verifies the anchor, not the whole box.

Time the entrance a few frames before the spoken word, keep movement afterwards, and hand over the frames to watch.
A screen label needs its 2D entrance; Z hiding does not hide a post-render image.
Use no fade nodes for labels. For a picture fade, key Merge Blend over transparent Background, not plane Diffuse.Opacity.
Soft tag shadows use their own renderer merged in 2D.
A 3D label over a see-through flag (Blend 0.75) cuts a dark hole in the flag (Z above or below does not help). **Country name on its flag:** one plain 2D Text+ per country (Damascus Bold, element-3 box + element-4 shadow below; canvas = `<CC>_Canvas` Width/Height, `UseFrameFormatSettings 0`, placed by its own Center), wired into a free layer of `<CC>_Local_Elements_MultiMerge`; that layer's Blend gets the flag's Blend keys (`<CC>_Flag_Masked_On_Working_Canvas`) ÷ 0.75, so the label fades in and out with its flag (oil border short `Ghana_Label`/`IvoryCoast_Label`, 2026-12-18).
Shadow on a live-edited label (no rebuild): Text+ shading element 4 = copy of the element-3 box, black, Opacity .35, Softness 6, Offset +.002/-.0059, PriorityBack 4 (no new nodes; Egypt short 2026-12-04); shape-drawn boxes (leader) get the screen recipe inside their group.

Build replacements offline under a new prefix. Record the old merge input, paste with `fusion_place_paste` and
explicit destination connections, check the new group, then remove the old one. Keep nodes prefixed and grouped;
curves should name their driven tool/input. Run the comp wiring/visibility check, inspect Arabic shaping and
one small fully visible still; for floating/clipping check canvas, placement and Z. Do not use retired live swappers.

## Rules

- A label on the map is built only with [label.py](scripts/label.py). Never hand-write label nodes. Exception: a country name on its flag is the plain 2D Text+ in the local merge (Placement).
- Never put a 3D label (plane) over a flag: it cuts holes. Use the 2D Text+ in the local merge.
- Add only what the user asked for: no extra flags, labels or elements; without a working solution add nothing.
