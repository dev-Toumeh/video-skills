#!/usr/bin/env python3
"""Icon on a route: a $ or an image (ship, tanker) travelling along a route on the 3D map.

    from icon_on_route import icon_on_route
    text = icon_on_route([(56.3, 26.6), (58.5, 23.6), (72.8, 18.9)], frame=120, arrive=170, end=239,
                         prefix="S2_Tanker", closest=0.48, icon="/path/Oil Tanker Ship.png", faces=90)
    # paste text, then connect <prefix> to a free SceneInputN on the map's Merge3D

Builds only the traveller (one group, <prefix>): it rides any route, a new dotted line, one already in the comp, a track.
Pass the SAME points the line was drawn from. Lon/lat points are smoothed into one curve (as dotted_line / transfer do);
world points (`lonlat=False`) are used as given. The icon pops in on `frame`, moves at one speed to the last point by
`arrive` (one X/Y key per frame), turns with the route (images only; `faces` = which way the image points, degrees,
0 = right, 90 = up) and rests there until `end`. It sits on its own small plane above the dots with a soft shadow and
stays on its route at every camera distance down to `closest`.
"""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

DOTS = Path(__file__).resolve().parents[2] / 'dotted-moving-line' / 'scripts'
sys.path.insert(0, str(DOTS))
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'resolve-bridge'))   # kit.map_geo
import dotted_line as dl  # noqa: E402
from dotted_line import node, link, val, expr, num, width_units  # noqa: E402

GOLD = (0.831, 0.651, 0.165)
TRAVELLER_Z = 0.0074    # above the dots (0.0070), under labels (0.0076)
MAX_TRAVELLER_PX = 2048


def resample(pts, n):
    """n+1 points evenly spaced along the polyline, and the heading (degrees) at each."""
    cum = [0.0]
    for u, v in zip(pts, pts[1:]):
        cum.append(cum[-1] + math.dist(u, v))
    out = []
    for i in range(n + 1):
        s = cum[-1] * i / n
        k = min(max(j for j in range(len(cum)) if cum[j] <= s), len(pts) - 2)
        f = (s - cum[k]) / max(cum[k + 1] - cum[k], 1e-12)
        x = pts[k][0] + (pts[k + 1][0] - pts[k][0]) * f
        y = pts[k][1] + (pts[k + 1][1] - pts[k][1]) * f
        out.append((x, y, math.degrees(math.atan2(pts[k + 1][1] - pts[k][1], pts[k + 1][0] - pts[k][0]))))
    return out


def keys(name, pairs):
    """A spline through (frame, value) pairs, straight between keys (per-frame travel keys)."""
    parts = []
    for i, (f, v) in enumerate(pairs):
        h = []
        if i:
            pf, pv = pairs[i - 1]
            h.append(f'LH = {{ {num(f - (f - pf) / 3)}, {num(v - (v - pv) / 3)} }}')
        if i + 1 < len(pairs):
            nf, nv = pairs[i + 1]
            h.append(f'RH = {{ {num(f + (nf - f) / 3)}, {num(v + (nv - v) / 3)} }}')
        parts.append(f'[{num(f)}] = {{ {num(v)}, {", ".join(h)} }}')
    return (f'{name} = BezierSpline {{ SplineColor = {{ Red = 230, Green = 150, Blue = 50 }}, NameSet = true, '
            f'KeyFrames = {{ {", ".join(parts)} }} }},')


def unwrap(angles):
    out = [angles[0]]
    for a in angles[1:]:
        while a - out[-1] > 180:
            a -= 360
        while a - out[-1] < -180:
            a += 360
        out.append(a)
    return out


def _check(route, frame, arrive, end, prefix, closest, icon, size_deg, faces):
    if not re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*', prefix):
        raise ValueError('prefix must be a Fusion tool name')
    if len(route) < 2:
        raise ValueError('the route needs at least two points')
    if not all(type(f) is int for f in (frame, arrive, end)) or not frame < arrive <= end:
        raise ValueError('use integer comp frames with frame < arrive <= end')
    if not all(math.isfinite(v) and v > 0 for v in (closest, size_deg)):
        raise ValueError('closest and size_deg must be finite and positive')
    if not math.isfinite(faces):
        raise ValueError('faces must be a finite angle in degrees')
    if icon != '$' and not Path(icon).is_file():
        raise ValueError(f'icon must be "$" or an existing image file: {icon}')
    if icon != '$' and not Path(icon).is_absolute():
        raise ValueError('give the image as an absolute path (Fusion loads it from there)')


def icon_on_route(route, frame, arrive, end, prefix, closest, icon='$', *, lonlat=True, smooth=True,
                  size_deg=1.6, color=GOLD, turn=True, faces=0.0, shadow=True, view=dl.VIEW, out_w=3840,
                  camera='Map_3D_Camera', geo=None, k=None) -> str:
    """The traveller group text (one group named `prefix`). See the module doc."""
    _check(route, frame, arrive, end, prefix, closest, icon, size_deg, faces)
    if geo is None or k is None:
        from kit.map_geo import geo, K as k
    pts = [geo(*q) for q in route] if lonlat else [tuple(q) for q in route]
    if smooth and len(pts) > 2:
        pts = dl.catmull_rom(pts)
    sh = dl.SHADOW if shadow is True else (shadow or None)
    p = prefix

    size_w = width_units(size_deg, k)                      # traveller width on the map, world units
    ppw = out_w / (view * closest)
    C = min(MAX_TRAVELLER_PX, int(math.ceil(size_w * 1.5 * ppw / 2) * 2))   # canvas with room for the shadow
    plane_w = size_w * 1.5
    out_end = end + 40
    W = [node(f'{p}_Empty', 'Background', {'Width': val(C), 'Height': val(C), 'UseFrameFormatSettings': val(0),
              'Depth': val(dl.DEPTH), 'GlobalOut': val(out_end), 'TopLeftAlpha': val(0)}, (0, -55))]
    if icon == '$':
        r, g, b = color
        W.append(node(f'{p}_Icon', 'TextPlus', {'Width': val(C), 'Height': val(C), 'UseFrameFormatSettings': val(0),
                      'Depth': val(dl.DEPTH), 'GlobalOut': val(out_end), 'StyledText': val('"$"'), 'Font': val('"Arial"'),
                      'Style': val('"Bold"'), 'Size': val(1.2), 'Red1': val(num(r)), 'Green1': val(num(g)), 'Blue1': val(num(b))}, (0, 0)))
    else:
        from PIL import Image
        iw, ih = Image.open(icon).size
        W.append(f'{p}_Image = Loader {{ NameSet = true, Clips = {{ Clip {{ ID = "Clip1", Filename = "{icon}", Length = 1, '
                 f'GlobalEnd = {out_end}, TrimOut = 0, Loop = 1 }} }}, Inputs = {{ HoldLastFrame = Input {{ Value = 1000, }}, }}, '
                 f'ViewInfo = OperatorInfo {{ Pos = {{ 0, 33 }} }}, }},')
        W.append(node(f'{p}_Icon', 'Merge', {'Background': link(f'{p}_Empty'), 'Foreground': link(f'{p}_Image'),
                      'Size': val(num(C / 1.5 / max(iw, ih)))}, (0, 0)))   # the image's long side = the traveller size
    icon_node, under = f'{p}_Icon', f'{p}_Empty'
    if sh:
        dot_px = C / 1.5 * 0.35            # shadow scaled as if the traveller were ~3 dots wide
        sn, under = dl.shadow_nodes(p, icon_node, under, sh, dot_px, C, C, out_end, (110, 0))
        W += sn
    # curve names = the names Fusion gives them on paste (<tool><input>), so they don't change
    W.append(dl.linear(f'{p}_ShowBlend', frame - 1, frame + 3))      # pops in on its frame, then stays (Merge blend 0 -> 1)
    W.append(node(f'{p}_Show', 'Merge', {'Background': link(under), 'Foreground': link(icon_node),
                  'Blend': f'Input {{ SourceOp = "{p}_ShowBlend", Source = "Value", }}'}, (220, 0)))
    # travel: one key per frame, constant speed along the route; it rests at the end after `arrive`
    pts = resample(pts, arrive - frame)
    W.append(keys(f'{p}_PlaneXOffset', [(frame + i, x) for i, (x, y, h) in enumerate(pts)]))
    W.append(keys(f'{p}_PlaneYOffset', [(frame + i, y) for i, (x, y, h) in enumerate(pts)]))
    ins = {'["Transform3DOp.Translate.X"]': f'Input {{ SourceOp = "{p}_PlaneXOffset", Source = "Value", }}',
           '["Transform3DOp.Translate.Y"]': f'Input {{ SourceOp = "{p}_PlaneYOffset", Source = "Value", }}',
           '["Transform3DOp.Translate.Z"]': val(num(TRAVELLER_Z)),
           '["Transform3DOp.Scale.X"]': val(num(plane_w)), '["Transform3DOp.Scale.Y"]': val(num(plane_w)),
           '["Transform3DOp.Scale.Z"]': val(num(plane_w)), 'MaterialInput': link(f'{p}_Show'),
           '["MtlStdInputs.UseTwoSidedLighting"]': val(1)}
    if turn and icon != '$':
        heads = unwrap([h for x, y, h in pts])
        W.append(keys(f'{p}_PlaneZRotation', [(frame + i, h - faces) for i, h in enumerate(heads)]))
        ins['["Transform3DOp.Rotate.Z"]'] = f'Input {{ SourceOp = "{p}_PlaneZRotation", Source = "Value", }}'
    W.append(node(f'{p}_Plane', 'ImagePlane3D', ins, (330, 0)))
    # the plane floats above the map: scale the whole group toward the camera's point by (1 - z / camera height),
    # so a moving traveller stays exactly on its route (labels use a fixed shift; a moving one needs the pivot)
    c = camera
    W.append(node(f'{p}_Merge3D', 'Merge3D', {
        'SceneInput1': link(f'{p}_Plane'),
        '["Transform3DOp.Pivot.X"]': expr(f'{c}.Transform3DOp.Translate.X'),
        '["Transform3DOp.Pivot.Y"]': expr(f'{c}.Transform3DOp.Translate.Y'),
        '["Transform3DOp.Scale.X"]': expr(f'1 - {num(TRAVELLER_Z)} / {c}.Transform3DOp.Translate.Z', 1)}, (440, 0)))
    grp = (f'{p} = GroupOperator {{ NameSet = true, Outputs = {{ Output1 = InstanceOutput {{ SourceOp = "{p}_Merge3D", Source = "Output", }}, }}, '
           f'ViewInfo = GroupInfo {{ Pos = {{ 0, 0 }}, Flags = {{ Expanded = false, }} }}, '
           'Tools = ordered() {\n\t\t\t' + '\n\t\t\t'.join(W) + '\n\t\t} },')
    import layout
    return layout.group_text('{\n\tTools = ordered() {\n\t\t' + grp + '\n\t}\n}\n', p)


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description='Write a traveller .setting for a route given as lon,lat points.')
    ap.add_argument('prefix')
    ap.add_argument('points', nargs='+', help='lon,lat lon,lat ... (at least two)')
    ap.add_argument('--frame', type=int, required=True)
    ap.add_argument('--arrive', type=int, required=True)
    ap.add_argument('--end', type=int, required=True)
    ap.add_argument('--closest', type=float, required=True, help='smallest camera Z distance in the shot')
    ap.add_argument('--icon', default='$', help='"$" or an absolute path to a transparent PNG')
    ap.add_argument('--faces', type=float, default=0.0, help='which way the image points, degrees (0 right, 90 up)')
    ap.add_argument('--no-turn', action='store_true')
    ap.add_argument('--size-deg', type=float, default=1.6)
    ap.add_argument('--view', type=float, default=dl.VIEW)
    ap.add_argument('-o', '--output', type=Path, required=True)
    a = ap.parse_args()
    try:
        route = [tuple(float(v) for v in s.split(',')) for s in a.points]
        text = icon_on_route(route, a.frame, a.arrive, a.end, a.prefix, a.closest, a.icon, faces=a.faces,
                             turn=not a.no_turn, size_deg=a.size_deg, view=a.view)
        with a.output.open('x', encoding='utf-8') as f:
            f.write(text)
    except (ValueError, OSError) as e:
        ap.error(str(e))
