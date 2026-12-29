---
name: motion-templates
description: Reusable Fusion motion templates that are not map elements - masked text that rolls down (2D/3D), two icons popping in, a 3D icon with shadow, GIF loops, a curved-arrow reveal, an archive carousel, and planned flicker / ink entrances - what each one is, how to place and adapt it, and the rules for template work. Use when adding, adapting or fixing one of these, or when building a new reusable motion graphic. Map elements: map-elements; diagrams: diagrams; one node: fusion-nodes.
---

# Motion templates

Part of [JOBS.md](../JOBS.md).

## What it is

Ready-made Fusion animations you can adapt, saved as `.setting` files (a `.comp` for the carousel) in
`assets/`. Each one goes into a comp as a group, gets its text, image and timing adapted, and connects to a 2D merge or
the map's 3D scene. The user edits these files by hand in Fusion, so the file on disk is the truth, not these notes.
Animations written as code (Remotion) and placed as clips: [remotion-clip](references/remotion-clip.md).

## How it works

| Template | What it does | Output | More |
|---|---|---|---|
| **Text down** | Text rolls down through a rectangular mask, with staged holds | 2D ([setting](assets/text_down.setting)), 3D ([setting](assets/3d/3d_text_down.setting)) | [text-down.md](references/text-down.md) |
| **Icon pair pop-in** | Two icons grow and swing in from opposite sides | 2D ([setting](assets/icon-pair-pop-in.setting)), 3D ([setting](assets/3d/3d_two_icons_merge.setting)) | [icon-pair-pop-in.md](references/icon-pair-pop-in.md) |
| **3D icon with shadow** | A procedural icon with a soft shadow plane under it | 3D ([setting](assets/3d/3d_masked_icon_with_shadow.setting)) | [3d-masked-icon-with-shadow.md](references/3d-masked-icon-with-shadow.md) |
| **GIF loop** | A GIF turned into PNG frames that loop at its real timing | 2D ([example](assets/gif_to_png_loop/SwipeUpLoop.setting)) | [gif-to-png-loop.md](references/gif-to-png-loop.md) |
| **Curved arrow reveal** | A PNG drawn on along a curved mask (user-approved) | 2D ([setting](assets/curved_Reveal_arrow.setting)) | [2d-png-entrances.md](references/2d-png-entrances.md) |
| **Archive carousel** | Photo/video cards travel along a curve one after another | 2D ([comp](assets/ArchiveCarousel.comp)) | [archive-carousel.md](references/archive-carousel.md) |
| **Planned: flicker, ink reveal** | Not built yet: ideas from a tutorial | — | [planned-2d-entrances.md](references/planned-2d-entrances.md) |
| **History** | Old notes and the stories behind the rules; only when a rule seems odd | — | [history.md](references/history.md) |

## How to use one

1. **Read the current file** in `assets/` before anything else; the user may have changed names, values or structure.
2. **Check the output type** in the table: 2D goes to a Merge/MultiMerge foreground, 3D to a free scene input on the
   map's Merge3D. A 2D image never connects straight to a Merge3D: put it on an ImagePlane3D first.
3. **Paste it through the bridge** (the carousel is a whole `.comp`: first copy it into an editable group `.setting`,
   [archive-carousel.md](references/archive-carousel.md)) with `fusion_place_paste` (`connect=` for the wire), named after the section
   ([adding-nodes.md](../resolve-bridge/references/adding-nodes.md)). Reusing an element from another section's comp
   (red X, strait rings): `fusion_export` it there, then paste. An instance already in a comp does not update
   from the file: paste a fresh copy. For a Loader with a `Relink/` path, select appropriate project media.
4. **Adapt** text, image and position on the inner nodes; to retime, shift all of the template's keys together (the
   saved frames are only its example timing). Relink any MediaIn: Media Pool IDs don't travel between projects.
5. **Check** with `check_comp.lua`, then a still at the entrance, the hold and the exit.

## Saving a new template

1. Build it once for a real section, with neutral names, one group, and its values on one values node (colours, text,
   timing offsets).
2. Export the group (`fusion_export`), save it as `assets/<name>.setting` (3D ones in `assets/3d/`), media as MediaIn
   or as a placeholder Loader the user relinks.
3. Run `check_layout.py` on the file, add a row to the table above and a short reference (what it is, inputs, output
   type, where its keys are, how to retime).

## Rules

- **Reserve handles based on the edit.** An example is 0.8 s of spare picture before and after the visible range (Remotion, Fusion renders, any clip we make), so a transition has material. Before: the empty background or a
  hold of the first frame; after: the animation keeps running (or holds). Place it trimmed to the visible range
  (`AppendToTimeline` startFrame = handle, endFrame = handle + visible - 1), so timing doesn't move. Details: [remotion-clip](references/remotion-clip.md).
- **Read the file before changing it.** The user edits templates by hand; keep every edit you weren't asked to change.
- **Editable groups, not macros.** Save stacks as `GroupOperator`; a `MacroOperator` only when a macro with exposed
  controls is asked for (the saved 3D macros stay macros).
- **Native nodes for new work.** New shadows = BrightnessContrast (Gain 0) → Blur → Merge (the ResolveFX DropShadow
  stays only where a saved template already has it). Check node IDs before writing a `.setting`.
- **Every new 2D layer has an explicit size.** `UseFrameFormatSettings = 0` and Width/Height set (else it takes the
  timeline's): 3840×2160 for full-frame layers, small for textures on 3D planes ([map-elements](../map-elements/SKILL.md#Rules)).
- **Fonts:** use the project typography and check that each font has the required glyphs. In the example templates, Damascus Bold covers Arabic and Arial Bold covers Latin and digits.
- **User controls only inside a pasted `.setting`,** never added by script ([freezes-and-crashes.md](../resolve-bridge/references/freezes-and-crashes.md)).
- **Keep expression-bound names.** Rename a node that expressions read only together with those expressions.
- **Keep a merge's paths with it.** When moving a MultiMerge by settings, copy its modifiers (paths, splines) and check
  its layer order afterwards (a plain-table `LayerOrder` came out empty).
- **Align means positions only.** Never delete, rename, rewire or retime in a layout request; prove it by comparing a
  before/after export (only positions may differ).
- **Neutral names** for new template content (`Icon_A`, not the story's subject).
- Use the project's artwork workflow for new PNGs. Preserve existing source artwork when converting or resizing.
- **Not fixed until seen.** A static check (syntax, `SourceOp` links) is not a preview: look at the final output at the
  entrance, hold and exit after the last change, and say what wasn't checked live.

## When something looks wrong

| Symptom | Fix |
|---|---|
| Everything white in the viewer, render is fine | The viewer shows alpha: press `C` in the viewer. Don't touch nodes. |
| Viewer black, comp looks right | Check which node the viewer shows before changing anything. |
| Element appears instantly instead of revealing | Look at the mask and the final merge at a middle frame; a MultiMerge may bypass the reveal or show a second copy. |
| Template looks like the old version | The instance in the comp doesn't follow the file: paste a fresh copy. |
| MediaIn shows nothing | Set `MediaSource` = MediaPool and the real `MediaID` (a new MediaIn defaults to Timeline). |
| Path animation stopped after a reload | The expression reads nil: clear it (`SetExpression(nil)`), set it again, check values at a few frames. |
| Black render from the frame text appears | The font lacks that style or glyph (Rules: fonts). |
| Nodes behind an open group show through | Fusion Settings → Flow → Group Opacity: an editor setting, not render alpha. |

Related: [map-elements](../map-elements/SKILL.md) (anything on the map), [diagrams](../diagrams/SKILL.md) (charts and
diagrams), [fusion-nodes](../fusion-nodes/SKILL.md) (one node), [resolve-bridge](../resolve-bridge/SKILL.md) (live
work), [new-project](../new-project/SKILL.md).
