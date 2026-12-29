#!/usr/bin/env python3
"""Transfer A -> B: something moves from A to B on the map (money, oil, goods).

    from transfer import transfer
    text, outputs = transfer(a=(72.8, 18.9), b=(-0.3, 39.4), frame=120, arrive=170, end=239, prefix="M1",
                             closest=0.48, traveller="$")
    # paste text, then connect every name in `outputs` to the scene Merge3D (SceneInputN=<name>)

What it builds (two groups):
- <prefix>_Route: the dotted route (dotted_line.py, style 'gold' by default) drawing itself from A to B, a few frames
  ahead of the traveller, then flowing A -> B. path="arc" = one smooth curve between A and B (default); or pass your
  own waypoints (lon, lat) between them, smoothed into one curve.
- <prefix>_Traveller (only with `traveller`), built by icon-on-a-route's icon_on_route(): "$" (gold Text+) or an image file (a ship, a tanker), with a soft shadow,
  on its own small plane, moving A -> B along the same curve from `frame` to `arrive` at one speed, turning with the
  route when `turn` is on (image files only; `faces` = which way the image points, degrees, 0 = right). It pops in on
  `frame` and stays at B until the end.
Both stay on the map like the dots: sharp down to the closest camera distance (`closest`).
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dotted_line as dl  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'icon-on-a-route' / 'scripts'))
from icon_on_route import icon_on_route, GOLD, TRAVELLER_Z  # noqa: E402,F401  (the traveller lives in icon-on-a-route)

def arc(a, b, bend=0.18, n=60):
    """A smooth curve from a to b (world), bowed `bend` x the distance to the north side."""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = math.hypot(dx, dy)
    nx, ny = -dy / d, dx / d
    if ny < 0:
        nx, ny = -nx, -ny
    cx, cy = mx + nx * bend * d, my + ny * bend * d
    return [((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * cx + t * t * b[0],
             (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * cy + t * t * b[1]) for t in (i / n for i in range(n + 1))]


def inner(setting_text):
    """The tools inside a '{ Tools = ordered() { ... } }' setting (to put two groups in one paste)."""
    a = setting_text.index('ordered() {') + len('ordered() {')
    body = setting_text[a:setting_text.rindex('}', 0, setting_text.rindex('}'))].strip()
    return body if body.endswith(',') else body + ','


def transfer(a, b, frame, arrive, end, prefix, closest, path='arc', traveller=None, style='gold', color=None,
             size_deg=1.6, turn=True, faces=0.0, bend=0.18, lead=3, view=dl.VIEW, out_w=3840,
             camera='Map_3D_Camera', geo=None, k=None, **dots):
    """Something moves from a to b (lon, lat) between `frame` and `arrive`. Returns (setting text, outputs to connect)."""
    if geo is None:
        from kit.map_geo import geo, K as k
    if arrive <= frame:
        raise ValueError('arrive must be after frame')
    A, B = geo(*a), geo(*b)
    if path == 'arc':
        route = arc(A, B, bend)
    else:   # waypoints between A and B, smoothed into one curve
        route = dl.catmull_rom([A] + [geo(*q) for q in path] + [B])
    st = dl.STYLES[style]
    col = color or st['color']
    # dots draw from A to B a few frames ahead of the traveller, at the same speed
    reveal = arrive - frame
    cfg = dl.DottedLineConfig(points=route, world=True, frame=frame - lead, end=end, prefix=f'{prefix}_Route',
                              closest=closest, style=style, color=color, reveal=reveal, view=view, out_w=out_w,
                              camera=camera, **dots)
    texts = [dl.build(cfg, geo, k)]
    outputs = [f'{prefix}_Route']
    if traveller:
        shadow = None if dots.get('shadow') is False else st.get('shadow')
        texts.append(icon_on_route(route, frame, arrive, end, f'{prefix}_Traveller', closest, traveller,
                                   lonlat=False, smooth=False, size_deg=size_deg, color=col, turn=turn, faces=faces,
                                   shadow=shadow, view=view, out_w=out_w, camera=camera, geo=geo, k=k))
        outputs.append(f'{prefix}_Traveller')
    text = '{\n\tTools = ordered() {\n\t\t' + '\n\t\t'.join(inner(t) for t in texts) + '\n\t}\n}\n'
    return text, outputs


if __name__ == '__main__':
    t, outs = transfer((72.8, 18.9), (-0.3, 39.4), 120, 170, 239, 'Demo', closest=0.48, traveller='$', view=0.6034)
    print(outs, len(t))
