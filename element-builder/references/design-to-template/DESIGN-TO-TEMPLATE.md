# Design to template

Part of [element-builder](../../SKILL.md), step 1 (step 2 is [testing](../testing/TESTING.md)). Worked example: [labels](../../../map-elements/references/labels/LABELS.md) (six label looks,
2026-11-29).

## What it is

A design the user approved in one video becomes **one function that rebuilds it anywhere**: same look, new text, new
place, any length. The look is stored as numbers (a style), never as a copied node group, and it counts as built only
when the function's output matches the original by measurement.

## Structure of a rebuilt element

| Piece | What it holds | Example |
|---|---|---|
| **Folder** `skills/<skill>/references/<element>/` | Everything about the element: code, page, pictures, proofs | `map-elements/references/labels/` |
| **Page** `<ELEMENT>.md` | The one rule, every look with picture + made-for + status, how to call it, planned | `LABELS.md` |
| `scripts/<element>.py` | The code that builds the element: one shared builder, every look as one entry in a `STYLES` list, small functions to call it | `scripts/label.py`: `tag()`, `city_label()` |
| `assets/` | One picture per look, cropped from a 4K still of what the code builds | `assets/pill.png` |
| `references/` | One page per look: source, measurements, sides, notes (the main page only links to it) | `references/leader.md` |

Composition over inheritance: optional parts (marker, leader line, shadow) are switched on by a style, not new types.
A separate code path (strategy) only where behaviour truly differs (on the map vs flat on screen).

## Steps

1. **Every version.** List every existing look of this element across videos: journal (`q=`), skills, live projects.
   One table row each: picture, made for (16:9 long / 9:16 short, purpose), reference (project / timeline / clip / node).
   Nothing is left out of the report; a look is **built**, **not built yet** or **retired** (only the user retires, by picture).
2. **Save the live original.** In its project, `SaveSettings` of its group through `fusion_run`. The live comp wins
   over its build script: hand-tuned values (Syria's box 200 vs its script's 178) live only there.
3. **Extract values.** Extract values from the original scripts and `.setting` files; Claude reads the live group.
4. **Copy numbers, not looks.** Colours, fonts, sizes come straight from the original's nodes. Where a fixed-size piece
   must adapt (a box around any text), use a self-sizing node (Text+ Border Fill) and **calibrate** it in step 5.
5. **Match in skill-tests.** Rebuild the original from its own values and the code's version side by side, flat at
   1:1, same text, same letter size, on a background that shows every part (black hides a black dot). Measure with
   [measure.py](../testing/scripts/measure.py); two probes with different settings give the slope, solve, re-measure.
   **Built = within 2 px** on box size, padding, corners, marker size and gap. Report the numbers; no proof folder is kept (user, 2026-11-29).
6. **Check the real output.** Re-measure what the code itself builds (not the hand-tuned probe), then one 4K still
   of every look on the test map scene ([scene.py](../testing/scripts/test-scene/scene.py)).
7. **Pictures and page.** Crop `assets/` from that 4K still; per-look details go in `references/<look>.md`; update the page's table and statuses.
8. **Enforce.** One rule line on the page and in the skill's SKILL.md ("built only with `<function>`"); an option not
   measured yet (a side, a size) raises an error instead of guessing.
9. **Report and journal.** Every look with its status; what was measured, what was not, what is guessed.

## Rules

- **Never match by eye.** A look is built when the numbers match, and the side-by-side proves it.
- **Projects are references, not names.** Styles are named by their look (`pill`, `charcoal`); a project appears only
  as "where to find a real example".
- **Keep the format.** A look keeps the format it was made for (`made_for`); in another format re-check its size.
- **No old file is deleted** until every look in it is built or retired.
- **Test in skill-tests,** never in a real video's comp; switch projects with `LoadProject` through `fusion_run`.

## Fusion facts learned (2026-11-29)

| Fact | Use |
|---|---|
| Text+ letters ≈ Size × canvas width × 0.8, but Arabic width differs ~5% from macOS's measure | Never size a box from text measured outside Fusion; let Text+ size it |
| Text+ Border Fill (Element 3, `ElementShape3 = 2`): `ExtendHorizontal3/Vertical3`, `Round3` scale with letter size | Calibrate once per look; holds at any size and text |
| Text+ blurs the box edge 5 px by default | Set `SoftnessX3 = SoftnessY3 = 0` |
| `Offset3` is in canvas-width units | Store offsets in letter-size units, multiply by Size |
| Shape tools (`sRectangle`, `sEllipse`): Width, Height, Translate are fractions of the canvas **width**, both axes | Convert px / canvas width |
| Text+ `HorizontalLeftCenterRight` -1 / 1 anchors the left / right edge at Center | Keeps a box edge at a fixed gap from a marker for any text length |
| `UseFrameFormatSettings = 1` canvases take the project's frame size | Old templates built at 1920x1080 double in a 4K project: compare ratios |
| ImagePlane3D sizes a texture by its pixel width against 3840 | Plane scale = world width x 3840 / texture px |
