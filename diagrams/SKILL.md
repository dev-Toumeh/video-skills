---
name: diagrams
description: Motion diagrams in DaVinci Resolve Fusion for videos - concept diagrams on the paper look (a centre picture with lines to cards), bar charts with counters and a hand-drawn circle, and graphic beats on a map (badges, arrows, buildings, a moving $, a red X with flash and shake). Use when building or changing any diagram, chart, infographic or Canva-style animation, or when remaking a Canva animation in Fusion.
---

# Diagrams

The examples use native Fusion nodes and project-supplied PNG artwork.

| Job | Read |
| --- | --- |
| Concept diagram: picture in the centre, lines to 4 cards, labels, a peeking person (Canva remake) | [paper-diagram.md](references/paper-diagram.md) |
| Bar chart: bars growing with counting numbers, gridlines, red circle, source line | [bar-chart.md](references/bar-chart.md) |
| Graphics on a map: $ and badges, arrows, 3D-looking buildings, money via a country, blocked payment (red X, flash, shake) | [map-beats.md](references/map-beats.md) |
| Making a new comp, pasting, fonts, units: what broke and how it was fixed | [pitfalls.md](references/pitfalls.md) |

## Example style for paper diagrams

- **Paper background**, not dark: warm light grey `Background` (0.851, 0.839, 0.816) + an inverted soft
  `EllipseMask` vignette (0.62, 0.60, 0.57; SoftEdge 0.35, Width/Height 1.25) merged at Blend 0.45.
- **Paper texture overlay** from the project's texture library on an overlay track above the clip: Opacity 79.39,
  Zoom 1.81, Rotation 90.1 (copy the properties from an existing paper clip). Inside a 3D map comp it is a plane
  instead.
- **Ink** near black (0.07); **text** Damascus Bold for Arabic. Lines with Latin letters or digits (20%, SWIFT, CIPS)
  use **Arial** (Damascus Regular has no Latin glyphs: boxes).
- **Video palette (china sv usa):** ivory (0.984, 0.969, 0.933) when a brief says ivory; US blue `#1D4ED8`; US ally
  light blue `#5FA8E8`; China red `#D7262E`; energy amber only where a brief adds it. Values live in the build script.
- Colours on this paper: cards dusty rose `#C9737A`; money/USD gold (0.831, 0.651, 0.165); China/negative muted red
  (0.79, 0.30, 0.31); circles and X bright red (0.78-0.86, 0.09-0.10, 0.08-0.10).
- **Soft shadow** under every icon, badge, arrow, $ and X: BrightnessContrast Gain 0 -> Blur 10-14 -> Merge under it,
  offset (+0.003, -0.014), Blend 0.35, keyed with the element's pop.

## Animation and layout

1. **Every element appears on its word.** Time it with `resolve-bridge/bridge/tools/voice_timing.py` (word -> timeline
   frame), arrive 0-4 frames before the word. Comp frame = timeline frame - clip start.
2. **Always movement** (user, 2026-11-26): no stretch without action. Use a slow push (Transform Size 1.0 -> 1.03-1.06
   with Edges Mirror), little bobs, or a camera move; 4K lets you zoom in and out.
3. **Word under its icon** (the label belongs to its card/icon, not floating elsewhere).
4. Arabic is right-to-left: the first item goes on the **right** (charts: the first bar right).
5. Keep it simple: one sound per moment, never 3 effects on the same frame (video-sound skill).
6. Shapes the user asked for come exactly when the voice names them, and they stay (no fade-out unless asked).
7. Expose the editable values at the top: one values node (`S4_Values`) with user controls; text in its own Text+.
   A user control is an input only (a slider holding an expression breaks when dragged); each colour is one control
   that every node using it reads.
8. **Ease-out = fast start, soft landing**, not ease-in-out: in a `.setting`, first key's right handle at
   (f0 + d/3, v0 + 2Δ/3), second key's left handle at (f1 − d/3, v1). A pulse brightens the same hue (or scales 1 → 1.04)
   and never fades toward white or grey.
9. The last beat of a scene keeps at least ~1 s on screen before the cut.
10. Optional lines (e.g. a disclaimer) go on their own Merge so the user can switch them off.
11. A small fix stays small: change the one node that controls it, answer in one line (see map-elements for
   `<CC>_Flag_Masked_On_Working_Canvas`, `EU_Outline_Grow`).

## Workflow

1. Read the brief and the reference (video frames: `ffmpeg -vf fps=1,scale=640:-1,tile=4x3`), list the words and
   their frames.
2. Assets: specify the assets and use the project's artwork workflow. Ask for transparent
   PNGs, matching style, a CHECK script and a preview composite on the paper colour.
3. Write a generator (`<scene>_build.py` in the project): variables at the top, one `GroupOperator` per scene
   (`S1_USA`, `S2_Flow`, `S3_Block`, `S4_Yuan`), writes a `.setting`; paste it with the bridge (`item` = the clip name).
4. Check with stills (export twice, use the second), fix in the live comp AND in the generator.
5. Journal the job; write lessons here.
