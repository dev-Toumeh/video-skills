# Label style: `marker-box`

Part of [Labels](../LABELS.md). Picture: ![marker-box](../assets/marker-box.png)

Format **16:9**, camera **level**, front door `city_label`.

Source: [city_label.setting](../assets/city_label.setting), `MacroTool1`; originating project is unrecorded.
1920×1080 saved canvas (UseFrameFormatSettings=1; actual runtime size is not established by saved values).
Damascus Bold Size .0351, light .9215686 text; grey .4745098 backing.
Box centre (.3509346,.3766337), width .0900011, height .0585870;
text centre (.3502820,.3866906). Marker centre (.353765,.312319) is below the box.
Ellipse width/height .218 and BorderWidth −.2 jointly determine the visible marker.
Marker RGB keys 765:0 → 781:1, alpha=1; these are colour changes, not a fade or a pop.

Engine **n only**; **s/e/w: no original: build one when a video needs it**.
Measured `label.py` height .927F, centre gap 1.031F, dot diameter .512F; dot black by default,
set `dot_color=` or the group’s “Dot Color” picker. No inherited colour animation is copied.
Source editable nodes: `text_1_1`, `circle_1_1`, `Bacground_shape_1_1` (spelling intentional);
image output `MultiMerge7_1_1_1.Output`. Keep the whole image aligned when moving it;
reinspect the asset before reuse because the user edits it manually.
