# Name of the element

Part of [map-elements](../../SKILL.md).

<!-- Copy this whole folder to references/<element-name>/, rename this page to <ELEMENT-NAME>.md,
     replace every <...>, delete these comments. Keep the section order. -->

## Definition

<Two sentences. 1: what it does and how it looks. 
Example: "Shows a route between places as a line of white dots that keep sliding along it. The dots lie on the map:
they grow, shrink and tilt with it >

## Versions

Link each preview to its full-size asset. Set the preview's width in pixels to at most one quarter of the
original image's width. The height scales automatically.

| Name      | Images                         | Definition                                  | Reference                           |
| --------- | ------------------------------ | ------------------------------------------- | ----------------------------------- |
| `<name1>` | <a href="assets/<style>.png"><img src="assets/<style>.png" alt="<style>" width="<preview-width>"></a> | <one line: how this look differs, what for> | [<style>.md](references/<style>.md) |

## How to use it

1. Use [`<function>()`](scripts/element.py) for <what it builds>. If there is another entry point, link it and
   explain when to use it.
2. Read the shot for the inputs this element needs. Say where to get each value and which argument it goes into.
   Include the comp frames, map coordinates and camera values where they apply.
3. Generate the setting text, write it to a `.setting` file and paste it through the
   [bridge](../../../resolve-bridge/references/adding-nodes.md). Name each output group and the comp node and input
   it connects to.

**Worked example — Dotted moving line**

<!-- Replace this worked example when adapting the template to a new element. -->

1. Use `dotted_line()` for dots flowing along route waypoints. Use `transfer()` for an A → B draw-on with an
   optional traveller.
2. Read the shot's camera with `fusion_run` and `CAMERA_LUA`. Pass the per-frame positions as `camera_track`
   and the shot's smallest camera Z distance as `closest`.
3. Generate and paste the `.setting`. Connect the route group to a free `SceneInputN` on the map's Merge3D.
   For `transfer()`, connect each group listed in `outputs` to its own input.

See the [dotted moving line usage page](../references/dotted-moving-line/DOTTED-MOVING-LINE.md#how-to-use-it)
for the Python calls and options.

## Rules

