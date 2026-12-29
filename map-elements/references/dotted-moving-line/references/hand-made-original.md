# Dotted line: the hand-made original

Part of [Dotted moving line](../DOTTED-MOVING-LINE.md). The first dotted line, made by hand before `dotted_line.py`;
the `white` look was taken from it. Real example: a 9:16 short (project `pakistan`, render
`shorts/pakistan/videos/full-video.mp4` ~44 s; comp copy `shorts/pakistan/fusion/corropt.comp`).

![White look in the hand-made original](../assets/white.png)

## How it was built

One group ([hand-made-original.setting](../assets/hand-made-original.setting)):

| Node | Kind | What it does |
|---|---|---|
| `Dots_On_Path` | Text+ | Types `●   ●   ●…` and lays the text along a path (Layout Type = Path) |
| `Dots_On_Path_1` | Text+ | A second route, same settings (one Text+ per route) |
| `Merge1` | Merge | Puts the routes together; the group's output |

The output is the material of a 3D plane, so the dots lie on the map. Its canvas is the frame size (2160x3840), fixed:
when the camera zooms in, the dots get soft.

| Setting (each `Dots_On_Path`) | Value |
|---|---|
| Route | Path points in the viewer, 3 points |
| Dot size | `Size` 0.028 |
| Gap | 3 spaces in `StyledText` |
| Colour | white |
| Flow | `PositionOnPath` = `(time % 24) * 0.0015` |
| Placement | `Center` 0.56/0.46, `AngleZ` -29.7 |

A loop without a jump moves the dots exactly whole gaps in `N` frames: `step = m * gap / (N * path length)`
([formula](on-a-3d-plane.md)).

Measured behaviour: the dots are fixed on the map, they grow and shrink with it (4.8x smaller for a 4.65x camera move
out, [frames](../assets/white-zoom-out.jpg)). `dotted_line.py` keeps that behaviour.
