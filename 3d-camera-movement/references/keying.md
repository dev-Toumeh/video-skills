# Planning and keying the camera by script

Part of the [3d-camera-movement skill](../SKILL.md). The camera is keyed by script through the bridge's `fusion_run`;
the key rules (relative handles, all keys of an input in one call, read back in a new run) are in
[keyframes.md](../../resolve-bridge/references/keyframes.md).

## Beats

A beat is `[frame, target, distance, tilt, roll]`, one per story moment. **One key per beat, nothing between beats:** extra "punch start" keys made the camera stop and go at every beat (Egypt short, 2026-12-02); check evenness (fastest/slowest speed in a 3 s window, median ≤ 4) and that no beat slows under ~1.2 px/frame at 60 fps; where a channel turns back, another must keep moving (keep the pan one way through a section). Position, target, distance (as log) and roll
are each one Hermite curve: slopes flow through the keys, limited to 2x the smaller neighbouring slope and 0 at turning points, so there is no overshoot (3x, as in
`military_build.py`, parks a slow segment between two fast ones: M4 measured it).

## Route A: app 3D comps (china sv usa)

Beats in lon/lat and visible width in degrees, converted with [map_geo.py](../../../resolve-bridge/kit/map_geo.py) and
width = 0.595 x distance ([rig.md](rig.md)); the curve is evaluated every frame and written as linear keys on
`Map_3D_Camera` (Target X/Y, Translate X/Y/Z, Rotate Z, AoV) through `fusion_run`.
Write the camera keys to a Lua script for the bridge.
- A section's next clip starts on the previous clip's last camera: read `cam["Transform3DOp.Target.X"][last]` (and Y, Translate X/Y/Z, Rotate Z) with `fusion_run` on the old clip, use it as beat 0 and check frame 0 matches. Keep a whip under ~550 px/frame (print the motion like `energy/e2_build.py`).

## Route B: the kit (gulf_trains rig)

All in `resolve-bridge`:

| Tool | What it does |
| --- | --- |
| [kit/configs/](../../../resolve-bridge/kit/configs) | `<video>.json` → `camera.beats`; `null` target = the user's own framing |
| [kit/camera_story.py](../../../resolve-bridge/kit/camera_story.py) | `<config> --story story.json [--write]`: timed story moments with shot names → beats |
| [kit/camera_check.py](../../../resolve-bridge/kit/camera_check.py) | `<config> --from A --to B [--video render.mp4]`: distance, spacing, motion, roll speed, height, reversals against the targets in [style.md](style.md) |
| [kit/build.py](../../../resolve-bridge/kit/build.py) | `<config> <outdir>` → `camera.lua_table` |
| [build_camera.lua](../../../resolve-bridge/generators/stroke_tracks/build_camera.lua) | keys `Camera3D1` from `camera.lua_table` through `fusion_run` |

`camera_check.py` assumes AoV 19.26 and the gulf_trains plate, and `build_camera.lua` only finds `Camera3D1`: neither
fits app 3D comps as they are.

Story example for `camera_story.py`:

```json
[
  {"frame": 0, "shot": "wide", "subject": {"region": [[-0.4, -0.2], [0.3, 0.25]]}},
  {"frame": 120, "shot": "close", "subject": {"city": "riyadh"}}
]
```

## Whole-video timing example

Worked example at 60 fps: one beat per place
name from Whisper word times, follow shots take the train's own position, offline checks before keying.

## Checks

- Offline before keying: every subject (dot and label) inside the frame at its frame; screen speed median/p90/max with
  the worst frames; share of still frames; reversals.
- After keying: `sample` each keyed input over the section and look at the largest one-frame step (a jump is one spike;
  a designed punch is a smooth rise and fall); minimum camera height; then a still only for tight beats.
- After keying, always: [camera_reversals.py](../../../resolve-bridge/kit/camera_reversals.py) `<item>` must report 0
  flips and 0 U-turns (a channel reversing while moving, or drifting away before a big move); fix with direct segments.
