# Label style: `leader`

Part of [Labels](../LABELS.md). Picture: ![leader](../assets/leader.png)

Format **9:16**, camera **level**, front door `city_label`.

Paths below starting `resolve-bridge/`, `map-generator/`, `shorts/` or `main/` are relative to the workspace folder. `shorts/` and `main/` are the author's own videos and are not included.

Sources: `resolve-bridge/kit/city_label.py` and
`shorts/gulf_trains_lines/kit/uae_codex_20261026/live_sau_template.comp`,
`SAU_City_Riyadh` (gulf_trains / Timeline 1 / main).
Source canvas 1000×600; Damascus Bold Size .11, so F=110 px. Saved box 268.6×104.5 px,
corner .394, grey .4745; light text .9216; ring/dot diameters 46/28 px.
Saved template has no leader or shadow; the builder adds them on request.
Its box Translate=(−.1172,−.01275), marker=(−.3,−.15): box is (+182.8,+137.25) px from the marker.
That saved diagonal placement is not the `label.py` n/s preset; the builder’s arbitrary offsets support those presets.

The builder centres the box; `offset_px=(ox,oy)` is arbitrary (right/up), with no fixed side or gap.
In box coordinates marker P=(−ox,−oy); endpoint E clamps each coordinate of P to
[−bw/2,bw/2] / [−bh/2,bh/2]. Start `S=P+(E−P)*26/|E−P|`.
It rejects a marker-to-box distance ≤26 px. The line has BorderWidth=.005 (5 px), no box-end gap,
and starts 26 px from the marker centre: 3 px outside the 23 px ring radius.

Engine sides **n/s/e/w**. Existing n/s stay byte-identical: centre offset 1.369F, box height .95F,
edge distance `(1.369−.95/2)F=.894F`, start .236F and thickness .0455F.
At source F=110 these are 150.59, 104.5, 98.34, 25.96 and 5.005 px.
The .04 px start and .005 px thickness differences are retained measured rounding.

For new e/w, use that same **.894F edge distance** (a supported choice of source offset, not a source default).
Width is the builder’s `(36.3*N+44)/110*F`; centre x=±(.894F+bw/2), y=0.
The source clamp formula then ends the leader at **(±.894F,0)** and starts it at **(±26/110*F,0)**.
In `label.py`, at F=160: edge=143.04 px, start=37.8181818 px, drawn length=105.2218182 px.
The existing measured thickness .0455F stays in use.

No horizontal Text+ Border Fill edge anchor was measured for this look. New e/w therefore retain the source’s
explicit sRectangle (height .95F, corner .394), with centred text, instead of guessing that anchor.
Source text offset is x=0, y=15 px: `(.50375−(.5−.01275/.6))*600=15`;
`label.py` uses y=15/110*F. Leader, box, ring and dot share the same image and camera behaviour as n/s.

Old versions and maintenance of old Gulf groups: [history](history.md).
Known gap (2026-12-03, Egypt short): the e/w box width `(36.3*N+44)/110*F` is too narrow for «بحيرة ناصر» (text spilled past the box); widened by hand to .205 of the canvas. Measure text width instead of counting letters.
