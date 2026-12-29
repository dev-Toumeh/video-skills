---
name: new-project
description: Starting a new map video or a new section of one - place the voice, time the story beats with voice_timing.py, choose the comp size (comp-size budget), build the map comp, camera, elements and templates, test the section against its brief, subtitles. Use at the start of every new video or section, or when setting or extending a comp size.
---

# Job: start a new map video or a new section

Part of [JOBS.md](../JOBS.md).

## Steps

1. **Get the brief and place the voice.** The user pastes the brief. Put the voice on a free audio track at the
   section's place (no voice yet: a clearly named placeholder, e.g. macOS `say -v Majed`).
2. **Word timings.** Time each story beat with
   [voice_timing.py](../../resolve-bridge/bridge/tools/voice_timing.py) on the placed clip (clip speed matters), or ask
   the user for frames. Arguments: the audio file, a JSON list of that clip from `clips` (audio), `--fps` = the timeline's rate from `info` (required), and `--json`/`--csv`
   paths in the project folder (default: the current folder). Don't pipe it into `head` (it dies before writing).
   A voice made of several audio files: one run per source file (the tool maps every word onto every clip).
   Keep the word timings in the project folder: the checker uses them too. Word tables copied from an old build script
   go stale when the voice is edited: re-time against the voice on the timeline before building.
3. **Not a map?** (chart, list, cards): skip steps 4, 5 and 7. Make a new Fusion clip under the voice
   ([diagrams pitfalls](../diagrams/references/pitfalls.md) "New clip"), apply any overlay specified by the project
   ([diagrams](../diagrams/SKILL.md) "The look"), build by [diagrams](../diagrams/SKILL.md), media as MediaIn, then
   `pack_section` the range (JOBS "Edit page"). A chart that carries across scenes (S1 → S2 → S4) stays one comp only
   while it fits the budget ([Comp size](#comp-size), 2D: full-frame merges count most); otherwise one clip per scene
   rebuilding the chart from the same values.
4. **Package.** Make or reuse the map package in the app (use the map source selected for the project); add countries with
   **Add country**, never a new package. Rules: [map-generator](../map-generator/SKILL.md) "What it makes".
5. **Base comp.** New section of a video that already has a map comp: copy that comp's base (plates, paper, borders,
   camera, scene, renderer) with `fusion_export`, media as MediaIn
   ([adding-nodes.md](../resolve-bridge/references/adding-nodes.md)), and check its plates are sharp enough for the
   closest shot ([map-generator](../map-generator/SKILL.md) "Close-ups"). New video: base comp from the app, never hand-written: `POST /api/animation/<name>/fusion` with `fusion_mode` set to `3d`
   (code: `fusion/generator.py::generate`). Keep the generated comp as it is before adding to it.
6. **Plan the comp size before building** ([Comp size](#comp-size)): count the scenes and their heavy parts. If a
   section will pass the budget, give each scene its own Fusion clip, joined by matching camera framing at the cut.
   The scene clips of one section are packed into that section's one compound clip (`pack_section`, JOBS "Edit page").
   Elements seen on both sides of a scene cut (to vanish or return): cut where the camera moves, copy those groups over.
   Plan the **way in** from the previous section too (a transition on the main timeline uses the handles, or a move
   inside the first frames); a hard cut only when the brief asks.
7. **Camera beats** for the section: [3d-camera-movement](../3d-camera-movement/SKILL.md) → Keying a camera.
8. **Elements on their words**: [map-elements](../map-elements/SKILL.md) → Adding an element, one at a time, with only
   its nodes connected (JOBS "Focus nodes"). Moving graphics that are not map elements: [motion-templates](../motion-templates/SKILL.md).
9. **Check, then test, then pack:** run [test-section.md](../element-builder/references/test-section/TEST-SECTION.md)'s number checks (or let a tester) **before**
   `pack_section`, while every tool still reaches the comp. Keep per-frame in-view data (not just first/last) for the
   tester. Check with `check_comp.lua` (JOBS "Check with numbers"), then one still per beat at most.
10. **Hand over**: tick the brief's deliverables (values node "at the top", reusable templates, keyword markers, every
    keyed target in frame), export the comp and run `check_layout.py`, reconnect everything, tell the user what to play
    back, log the journal (done / open / unverified). Then [test-section.md](../element-builder/references/test-section/TEST-SECTION.md).

## Rules

- **Start from a real base, never a hand-written comp:** the app's comp for a new video, the video's own map comp for a
  new section. Keep its node layout, country groups, camera and map registration.
- **Reveal each country when the voice names it.** Countries not yet named stay plain satellite map.
- **Caption format.** Use the project's preferred caption format, such as native Resolve subtitles ([subtitles](../subtitles/SKILL.md)).
- **Say which stages ran:** app export, app comp, story additions, placed in Resolve, checked in Resolve.

## Comp size

- **Budget per Fusion clip:** about one scene, or roughly 150 tools / 10 scene inputs on the main Merge3D. Past that,
  split: one Fusion clip per scene, the camera framing at the end of one matching the start of the next.
- "Same board" (keep extending one clip and zoom out from the last framing) is right for **small** sections only.
- Count image size too: every full-frame (3840×2160) merge or blur costs far more than a small texture; measure a heavy
  comp with `comp:Render` + `TOOLN_LastFrameTime` before adding more.
- Many repeated marks (hundreds of markers): one generated image or a few instanced planes, not one plane per mark.
- When extending a clip, raise new Loaders' GlobalEnd / HoldLastFrame ([map-generator](../map-generator/SKILL.md)).
