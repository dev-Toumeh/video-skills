---
name: fusion-nodes
description: Find a Fusion node or workflow by purpose or name; read only the relevant file, never all notes.
---

# Fusion nodes

## What it is

Subtitle notes; untested unless marked. Read only the relevant file. “From the video” = claims; “For our comps” = ideas to test in a copy.
Related: [motion-templates](../motion-templates/SKILL.md), [map-elements](../map-elements/SKILL.md), [scripting](../davinci-resolve-fusion/SKILL.md).

## Find a node

Know the name: read `nodes/<Name>.md` directly (e.g. `nodes/Erode Dilate.md`). Otherwise search the
[node index](references/node-index.md) from the skills folder instead of reading it whole:

```sh
grep -i "fringe\|edge" fusion-nodes/references/node-index.md             # by what it should do
sed -n '/^### Glow/,/^### Blur/p' fusion-nodes/references/node-index.md   # one category
```

Categories: Transitions and reveals; Text and titles; Shapes and lines; Masks and cut-outs; Combining layers and alpha; Glow, light and shadow; Blur and sharpen; Colour; The 3D map scene (planes, camera, lights, materials); Following a point / tracking; Movement and transform; Animate: keys and expressions; Time and retiming; Generators and distortions; Particles; Media in and out; Speed and performance; Organizing nodes (groups, macros, routers).

## How Fusion works

Topic notes from the Learn Fusion course:

- [Keyframes and splines](workflow/keyframes-and-splines.md)
- [Performance and pipeline](workflow/performance-and-pipeline.md)
- [Viewers and node editor](workflow/viewers-and-node-editor.md)
- [3D workflow](workflow/3d-workflow.md)
- [Expressions, modifiers and macros](workflow/expressions-modifiers-macros.md)
- [Masks and compositing](workflow/masks-and-compositing.md)
- [Particles](workflow/particles.md)
- [Tracking and footage](workflow/tracking-and-footage.md)
- [Speed, preview and cache shortcuts](workflow/quick-tips.md)

## Tested for our map comps

Locator 3D only: syria-railway, 2026-11-23; 21 constant-size labels upright through camera rolls.

## Adding more notes

Draft `## Name (video NNN, mm:ss)` sections; check against subtitles. Run `python3 scripts/build_refs.py <draft.md>`. Fill TODO metadata and add purpose links manually. Add companion names to the script's aliases.
