# To do: ideas parked for later

Items that matter but aren't main rules yet. Discuss each one, then move it to the right place (a rule in JOBS.md,
or the skill that owns it) and delete it here.

## Build environment (new skill, from 2026-11-29)

Now the skill [element-builder](element-builder/SKILL.md) (2026-12-02): design-to-template (step 1) and testing
(step 2) live inside it. The open items below grow it.

- [ ] **The build approach.** The steps we follow for any new element: find every existing version, save the live
  original, copy its numbers (never by eye), one engine + styles + small wrappers, one folder per element (code, page,
  `assets/` pictures, `references/` per-look pages), refuse options not yet measured. Today this lives in [element-builder](element-builder/SKILL.md) → design-to-template.
- [ ] **Tests for every element.** Two kinds, both written down as pass/fail numbers, not opinions:
  1. *Look test*: original and engine version flat side by side at 1:1, measured with `element-builder/references/testing/scripts/measure.py`, built = within 2 px.
  2. *Behaviour test*: how the element reacts to the 3D camera (next item). Built = look **and** behaviour match the original.
  Open: keep the measurements as test scripts that can be re-run after a change (like the bridge's pytest).
- [ ] **Performance test for every element** (user, 2026-12-01, after the dotted line came as 131 nodes and 0.7 s a
  frame). Every element we build goes through it before it is used; **if it fails, the element is restructured and
  rebuilt until it passes**, never shipped heavy. Seed built the same day: [perf_test.py](element-builder/references/testing/scripts/perf_test.py)
  (nodes per group, canvas megapixels, heavy nodes; live: seconds a frame the element adds in its test environment).
  Still to do: run it on every existing element (labels, countries, counters, routes), make it part of each element's
  pytest, and tune the budgets as we learn.
- [x] **3D test environment in Resolve.** Built 2026-11-29: skill-tests timeline "3D Test", `element-builder/references/testing/scripts/test-scene/env3d.py` + `measure_env3d.py`; first use: label behaviours. Was: Inside the **skill-tests** project, a dedicated Fusion comp ("3D test
  environment") with the map scene and one **standard camera move** that never changes: hold, pan, zoom in 2x, roll 10
  deg, return. Put an element in (original next to engine version), play the move, take one still at the end of each
  phase, and measure: stays on its place (within 3 px), size (follows zoom or stays fixed), tilt (follows roll or stays
  level). First use: find out how the Syria (Locator3D, flat on screen) and Gulf (level while the map rolls) labels
  really behave, then build the camera behaviours `on-map` / `level` / `screen` into `label.py`.

## Map generator refactoring

- [ ] **One shortcut to add a country to an already generated comp.** After the refactor, one action (app button / MCP
  tool) that adds the country to the package, generates its stack, rescales it to the live plate and gives a
  paste-ready `.setting` placed in the open left/right slot. Today it's manual steps:
  [countries](map-elements/references/countries/COUNTRIES.md#adding-a-country-to-a-comp-you-already-built),
  [map-generator](map-generator/SKILL.md#adding-country-stacks-to-an-edited-comp).
  **Started 2026-12-02:** `add_country_stack()` (app `fusion/country_addon.py`, API mode `"stack"`) makes the full
  stack as one `<ISO3>_Flag` group; tested live with Spain in skill-tests (works like SAU). Later, user: "I feel like
  we can improve it": look like the original stack (open nodes in its slot, not one closed group), and the
  Color/Flag switch does nothing in the 3D stacks (SAU and ESP alike).

## Before the next project

- [ ] **Static project structure:** every new project gets the same fixed folders (a local handoff folder, scripts, word timings,
  assets, notes...) so sessions always know where things go. Decide and set it up before the next project starts.

## Edit page candidates (from memory, 2026-11-27)

- [ ] **Titles stay editable on the Edit page.** A chapter title or card = a Solid Color clip (background) + one Text+
  clip per line; never everything hidden inside one Fusion comp. Memory: `resolve-titles-edit-page-editable`.
- [ ] **Paper overlay on every scene.** `assets/VFX assets/شفاف-أفضل.webp` on the track above each
  scene, Normal, opacity ~80%. Open question: inside each component or on the main timeline? Memory: `paper-overlay`.
- [ ] **Never move or trim the voice-over to fix timing.** Time elements to the voice with
  `resolve-bridge/bridge/tools/voice_timing.py` (it accounts for clip speed). Memory: `voice-timing-tool`.
- [ ] **Empty tracks for new clips.** Check a track is empty before placing anything on it (now only in `video-sound`).

## Skills cleanup

- [ ] Delete the `*.bak` files from the 2026-11-27 cleanup once the new files are approved.
- [x] Removed old folder `skills/my-fusion-skills/` (2026-11-27; it held only links): not part of the tree, has a broken link; decide keep or delete.
- [ ] Global synced skills: switch rarely used ones to "name only" (morning, import-memory, setup-writing-style,
  pptx, docx, google-workspace, computer-use, built-in-browser, chrome-browser).
- [ ] Branches without a job file yet: diagrams, subtitles, sound, export, thumbnails.

## Military (china sv usa)

- [ ] Factory lines: start from Washington or the middle of the country?
- [ ] Check the S2 China fleet position; frames around 01:05:06–01:05:10 exported white.

## Fix later

- [ ] **ImagePlane3D size rule.** Z-ORDER page and design-to-template say a plane is sized by texture px against 3840; the dotted line test (2026-12-01) found 1 unit at Scale 1 for a 2472 px square canvas. Find which is true when (labels use the 3840 rule).
- [ ] Military: `S1_Flag` group view slightly narrow (595 vs ~617); the rest of the layout was tidied 2026-11-27.
- [ ] Template `motion-templates/assets/icon-pair-pop-in.setting`: its group opens missing 4 of 14 nodes (Offset should be about { 0.7, -141.8 }).

## Unused setup (checked 2026-11-27)

- [x] `davinci-resolve-advanced` tool connection turned off 2026-11-28 (Claude: `disabledMcpjsonServers` in
  .claude/settings.local.json; Codex: commented out in .codex/config.toml).
- [ ] The 12 `resolve-*` skills: 0 uses in recent sessions. Switch them to "name only"?

## Bridge functions to build

- [x] `pack_section` built by Codex (2 rounds, verified 2026-11-27); open: allow it on the real timeline once the user has tried it.
  Notes from the build: `pack_section(clips, name)`: one compound clip per section (video only) with 20-frame handles, nothing visible
  moving. Tested on "Timeline 1 - pack test" (a copy; keep it for this), section S4_Yuan_chart + paper (93183-93322):
  - Clips **cannot be moved** by script (`SetPosition` returns false or does nothing). The journal's 2026-11-25 recipe
    ("move to empty space") doesn't work as written.
  - Extending edges works (`SetLeftOffset/SetRightOffset` -20) but **overwrites the neighbours** on the same track.
  - **Rebuild instead of move** works: `MediaPool:AppendToTimeline({{mediaPoolItem, startFrame, endFrame, trackIndex,
    recordFrame, mediaType=1}})` places copies anywhere (current timeline only; switch and switch back).
  - Lengths per clip kind: **images** report source 4-4 / 0-0, so their length must be set directly; **video**: source
    ±20 within the file; **Fusion clips**: fixed length, handles = held still; **Text+ / Solid Color**: no media pool item,
    can't be copied this way (refuse and name them).
  - `Timeline:DeleteClips` only works on the current timeline.
  - Still to do: copy clip properties (opacity, zoom, position, composite), fades, transitions crossing the section edge,
    compound clip back in place trimmed by 20, before/after frame compare.
- [x] Moved `skills/resolve-bridge/assets/replace_nodes.lua` and `tidy_groups/swap_groups.lua` into the bridge's code
  (`resolve-bridge/bridge/`), update their paths and the `allow_native` trusted folder (after Codex's pack_section run).

## After every DaVinci Resolve update

- [x] Build `resolve-bridge/bridge/tools/update_check.py`: one command after each Resolve update that runs the checks
  below and prints PASS/FAIL per line, plus what changed in the scripting API since the last checked version. Until it
  exists, do these by hand (done for 21.2.0.6 on 2026-11-27: all passed after one fix):
  1. `bridge_status` / `info`: the new version string.
  2. Read: `clips`, `fusion_run` returning a value, a Lua syntax error answering at once, a native call being refused.
  3. Comp: `fusion_export`, `check_layout.py` (clean), `check_comp.lua`.
  4. Write (each restores itself): `still` at a comp frame, `fusion_tidy` from the Edit page, `timeline_focus` then
     `timeline_unfocus` (timeline identical afterwards).
  5. `cd resolve-bridge && .venv/bin/python -m pytest -q`.
  6. Read `/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/CHANGELOG.md` for the new
     version; note anything that affects the bridge here, and fix what breaks.

## From the 21.2 scripting changelog (2026-11-27)

- [x] **Cheaper screenshots:** switch the `still` function to `Timeline.ExportFrame` / `TimelineItem.ExportFrame`
  (exists since 21.1.2): no playhead or page switching, `maxDimension` for a small image, `roiX/roiY/roiWidth/roiHeight`
  to crop to one area. Docs: `Developer/Scripting/DaVinciResolveScript.pyi` → `ExportFrameOptions`.
- [x] **Correction to record:** timeline clips CAN be moved: `TimelineItem:SetPosition({startFrame=, trackIndex=})` and
  `Timeline:MoveItems(items, {startFrame=, trackIndex=})`. Both move LINKED AUDIO too unless `moveLinkedItems = false`.
  (`pack_section` works without moving; this only matters for new functions.)
- [x] **API references:** point the `davinci-resolve-fusion` skill to the official files that now ship with Resolve
  (`Developer/Scripting/README.md`, `CHANGELOG.md`, `DaVinciResolveScript.pyi`, `Developer/Fusion/FusionTools.md`,
  `FusionToolReference.md`) instead of the older `references/resolve-api.txt`.

## Camera ideas from the IVG AE toolkit (github.com/ivg-design/AE, MIT; user, 2026-12-04: after the Egypt short)

- [ ] **Handheld drift layer:** seeded slow float on target, zoom and roll added on top of the beats in the camera
  script (CamBot "Drift (Handheld)"); fades out near fixed handoff keys (e.g. 2993 DamScene). Goal: slow stretches pass
  the evenness gate without `--waive-evenness` (Egypt v5: 4.7 / 5.7, limit 4). Rollback: Egypt snapshot 20261204-190540.
- [ ] **Follow-lag:** camera eases ~0.6 s behind a moving subject (CamBot "Smoothing"), for shots like the Egypt flood 3650-3960.
- [ ] Later: dolly zoom beat, weighted two-subject aim (CamBot); spring overshoot formula for label pop-ins (Elast-o-matic).

## Music search: find the original savannah-style track

The music of [this short](https://www.youtube.com/shorts/ARqZeVk9QCg). Not found yet; search for it, never compose it.
The track search was a project-specific experiment.

- [ ] **Mon 2026-12-28:** compare the 419 Epidemic tracks left on the list, then search Epidemic for marimba, balafon and kalimba loops
- [ ] **Tue 2026-12-29:** other libraries: CapCut/TikTok sounds, YouTube Audio Library, Artlist, Pixabay, Envato
- [ ] **Wed 2026-12-30:** compare at other speeds (0.90-1.10), then decide: found, best stand-in, or keep looking
