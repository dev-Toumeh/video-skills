# Label style: `screen-flat`

Part of [Labels](../LABELS.md). Picture: ![screen-flat](../assets/screen-flat.png)

Format **9:16**, camera **screen**, front door `city_label`.

Paths below starting `resolve-bridge/`, `map-generator/`, `shorts/` or `main/` are relative to the workspace folder. `shorts/` and `main/` are the author's own videos and are not included.

Real reference: syria-railway / Timeline 2 / Fusion Composition 1, `SYR_City_*`.

Source canvas 1000×600, F=100, Damascus Bold, box grey .4745, text .9216, ring/dot diameters 46/28 px,
box corner .394. Width `bw=.36*F*N+70` (N excludes spaces); height 95 px.
Horizontal gap `g=27+23=50` px; east `dx=g+bw/2`, west `dx=-g-bw/2`.
Text centre `(.5+dx/1000, .5+dy/600)` with CharacterOffset `(0,.01)`.
Thus west is exactly east reflected about the marker; the glyphs remain readable.

| Source city | Box width px | dx px | Text x |
|---|---|---|---|
| Homs (e) | 178 | +139 | .639 |
| Damascus (w) | 176 | −138 | .362 |
| Latakia / Deir ez-Zor (w) | 358 | −229 | .271 |
| Jableh (w) | 214 | −157 | .343 |
| Baniyas (w) | 286 | −193 | .307 |
| Tartus (w) | 250 | −175 | .325 |

`body.lua` widens Damascus to 214 px and sets dx=−157 / Text x=.343: the same 50 px gap.
North (Palmyra, Raqqa) has dy=+113 / Text y=.68833; south (Phosphate, Qamishli)
has dy=−113 / Text y=.31167. Both follow the same ±113 formula independent of width.
The source also has `ne` (dx=e, dy=90); `label.py` does not support diagonals in this job.

Engine sides **e/w/n/s**. At F=100 its measured gap is **50.5**, not source 50;
height **94**, not source 95. Those existing numbers stay unchanged.
Text+ anchors compensate the backing: x=±(.505+.14)F and y=(±1.13+.095)F;
box centres remain ±113 vertically. West mirrors east exactly; north/south mirror box placement,
not text baseline compensation. The auto-fitting Text+ box replaces the source character-count rectangle.

Source labels feed a post-render MultiMerge; Locator3D takes `Map_3D_Camera` and drives each layer Center.
Original output 2160×3840; source Locator Z=.002, `label.py` Z=0 to keep the marker on its place at close zoom.
Source pop fr:0 → fr+15:1.15 → fr+25:1; `label.py` default now (6,10), per user.
The generator depends on `rail/lines.json` and `shorts/syria-railway/syria_railway_map/json/metadata.json`;
these scripts are project-only, not general generators.
