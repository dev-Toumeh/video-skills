# Bar chart on paper (Money S4 "the yuan", china sv usa V1 93200-93340, 2026-11-26)

The example chart uses one group, `S4_Yuan` (61 tools).
Reference was a dark chart video (`main/Aj+/videos/usd_vs_yuan.mp4`): same layout and timing, rebuilt on the paper look.

## Layout (frame coords, y up)
- Company names on screen are Arabic (آبل، إنفيديا، تي إس إم سي…) in Damascus Bold; Damascus draws brackets and dashes as boxes, so "Alphabet (Google)" became غوغل (user, 2026-11-29).
- Title Damascus Bold 0.056 at y 0.875 (fades and rises 0.86 -> 0.875 in 10 f).
- Baseline y0 = 0.24, 60% at 0.74 (`K = 0.5/60` per percent), x from 0.24 to 0.76; ink 5 px.
- Gridlines 20/40/60%: 3 px grey (0.35) at Blend 0.35; labels "20%" Arial Regular 0.022 left of the axis.
- Bars width 0.12: USD gold at x 0.64 (right, RTL first), CNY muted red at x 0.36. Labels under the bars at y0 - 0.05
  (Damascus Bold 0.04).
- Source line Arial 0.02 at y 0.085; optional line (CIPS) Arial 0.018 at y 0.05 on its own Merge.

## Animation (comp frame = timeline - 93200)
- `S4_Values` (Background 16x16 with UserControls USD, CNY, USDGrow, CNYGrow) drives everything by expressions:
  - bar `RectangleMask` Height = `S4_Values.USD*K*S4_Values.USDGrow` (image-HEIGHT units),
    Center = `Point(x, y0 + h/2)`;
  - counter Text+ `StyledText` = `Text(string.format("%.1f%%", S4_Values.USD*S4_Values.USDGrow))`, Center rides
    on the bar top + 0.045 (Arial Bold 0.05).
- USD grows over 1.8 s (43 f) from "فكر"; CNY over 0.8 s (19 f) on "اليوان".
- Red circle: `PolylineMask` of an ellipse (73 points, ~1.1 turns so the end overlaps the start, +-3% wobble, slight
  rise = hand-drawn), WriteLength 0 -> 1 in 12 f after the CNY bar, BorderWidth 0.0032. It must enclose the number
  and the bar and stay **above the label** (bottom >= label top).
- `S4_Push` Transform Size 1.0 -> 1.03 -> 1.06 (pivot 0.45, 0.4) so the frame never stops.
- The brief asked for a 2.5 s hold before "هل وصلت الفكرة"; the voice edit had only 5 frames there: say so, the user
  opens the gap in the audio.
