---
name: 3d-camera-movement
description: The 3D camera of a map video in DaVinci Resolve Fusion - an optional continuous-motion style with drift, roll and measured targets, the rig and framing numbers (visible width = 0.595 x distance in app 3D comps, lon/lat with map_geo.py), reading the camera at a frame (read_values / sample, also before building a map element), turning voice beats into keys and keying them by script through the bridge, checking them, and what to do when a camera jumps, parks or shows black. Use when planning, keying, reading or fixing a map camera.
---

# 3D camera movement

Part of [JOBS.md](../JOBS.md).

## What it is

The camera that flies over the 3D map in a map video: one `Camera3D` (`Map_3D_Camera` in app 3D comps) with Use Target
on, keyed by script to match the shot brief. Elements on the map are another skill ([map-elements](../map-elements/SKILL.md));
everything in Resolve goes through the [bridge](../resolve-bridge/SKILL.md).

## How it works

| Piece | What it covers | More |
|---|---|---|
| **Style** | Optional continuous-motion style with shot types and measured targets | [style.md](references/style.md) |
| **Rig and framing** | Which camera renders, Use Target and roll, visible width per distance, near clip, upright labels, plate edges | [rig.md](references/rig.md) |
| **Reading the camera** | The camera's centre, distance, roll and visible area at any frame with `read_values` / `sample`; is a lon/lat in the shot | [reading-the-camera.md](references/reading-the-camera.md) |
| **Planning and keying** | Beats, the two scripted routes (app 3D comps, gulf_trains kit), the tools and the checks | [keying.md](references/keying.md) |
| **Key rules** | Setting keys by script without breaking the curves (bridge skill) | [keyframes.md](../resolve-bridge/references/keyframes.md) |
| **Lon/lat helper** | `geo(lon, lat)` → map position in app 3D comps (china sv usa Military/Money plate) | [map_geo.py](../../resolve-bridge/kit/map_geo.py) |
| **Word timings** | When the voice says each word, on the placed voice clips | [voice_timing.py](../../resolve-bridge/bridge/tools/voice_timing.py) |
| **History** | Measurements from the user's projects, other approaches (YouTube), feedback rounds and the old skill text. Read only when a rule seems odd | [history.md](references/history.md) |

## Keying a camera

1. **Word frames:** list the section's story moments with frames ([voice_timing.py](../../resolve-bridge/bridge/tools/voice_timing.py) or ask the user).
2. **Read the live camera:** which camera renders, its current keys and values ([reading-the-camera.md](references/reading-the-camera.md)).
3. **One shot per moment** from the shot table, timed to the narration and brief ([style.md](references/style.md)).
4. **Frame with numbers:** places by lon/lat with `geo()`; every subject (icon and label) inside the visible width at its frame, with margin ([rig.md](references/rig.md)).
5. **Check offline:** spacing, motion, roll speed, reversals, still frames ([keying.md](references/keying.md)).
6. **Key it** through `fusion_run`, following [keyframes.md](../resolve-bridge/references/keyframes.md); then `sample` the keyed inputs for jumps.
7. **One still per beat at most,** only where framing is tight ([screenshots.md](../resolve-bridge/references/screenshots.md)).
8. **Hand over:** the user judges by playback; journal it (done / open / unverified); a correction becomes one line in its rule file.

## Rules

- **Match the shot brief.** The [continuous-motion example](references/style.md) uses slow drift between quick moves and arrives 5–15 frames ahead of the word.
- **Keys flow through;** flat only on holds and the ends. More: [keying.md](references/keying.md).
- **Visible width = 0.595 x distance in app 3D comps.** More: [rig.md](references/rig.md).
- **Map enlarged 2.5x or less;** closer needs a close-up plate. More: [style.md](references/style.md).
- **Rotate X/Y stay 0.** More: [rig.md](references/rig.md).
- **Read the camera before keying;** never overwrite user keys blind. More: [reading-the-camera.md](references/reading-the-camera.md).
- **Keys by script follow the key rules.** More: [keyframes.md](../resolve-bridge/references/keyframes.md).
- **Depth of field only at the very end,** before rendering. More: [style.md](references/style.md).

## When something looks wrong

| Symptom | Where to look |
|---|---|
| The camera jumps or snaps between keys | Handles: [keyframes.md](../resolve-bridge/references/keyframes.md); `sample` the input for the jump frame |
| It feels like cuts, or parks at keys | Flat handles or holds mid-sequence, fast U-turns: [keying.md](references/keying.md), [style.md](references/style.md) |
| Moves feel small and careful | Keys not flowing through, zoom range too narrow: [style.md](references/style.md) |
| The map zig-zags while rolling | Roll follows every bend: [style.md](references/style.md) |
| Every shot swings sideways | Rotate X/Y not 0: [rig.md](references/rig.md) |
| Black at the side or a dark strip at the top of a wide shot | Plate edge: [rig.md](references/rig.md) |
| Keys change but the picture does not | Another camera renders: [reading-the-camera.md](references/reading-the-camera.md) |
| A label or icon is cut at the frame edge | Target between subject and label: [style.md](references/style.md); check with [reading-the-camera.md](references/reading-the-camera.md) |
| The map looks soft on close shots | Enlargement over 2.5x: [style.md](references/style.md), [video-export](../video-export/SKILL.md) |
| Close-ups clip or stop zooming | Near clip: [rig.md](references/rig.md) |
| A stray key appears at the playhead | [keyframes.md](../resolve-bridge/references/keyframes.md) |

Related: [map-elements](../map-elements/SKILL.md) (what is on the map), [map-generator](../map-generator/SKILL.md) (packages,
coordinates, close-up plates), [resolve-bridge](../resolve-bridge/SKILL.md) (keying in Resolve), [video-sound](../video-sound/SKILL.md)
(waves aligned with zooms), [video-export](../video-export/SKILL.md) (sharpness).
