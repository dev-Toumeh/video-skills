#!/usr/bin/env python3
"""Measure a red test dotted line in 3D Test stills: dot size, gap, sharpness, straightness, per-frame motion.

    resolve-bridge/.venv/bin/python measure_dots.py f32=a.png f56=b.png f57=c.png f82=d.png f115=e.png

Dots must be pure red (color=(1, 0, 0)) or pure blue (pass color=blue first) on the light test map. Per still it prints:
- n dots, dot diameter (px), gap between neighbours (median px), gap/dot
- edge: soft-edge width in px (pixels between 20% and 80% red per px of outline); sharp = about 1 px or less
- line: largest distance of a dot centre from the straight line through its neighbours (px) = dots stay on the route
f56 -> f57 (camera still): how far the dots moved, which must be gap / loop frames.
Place (optional): route=44,29;47,31;51,30 view=0.6034 cam32=x,y,z,roll ... -> per still, the largest distance of a dot
from the true route on screen (camera looking straight down at its target, roll in degrees).
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage


COLOR = 'red'   # test dots: 'red' (1, 0, 0) or 'blue' (0, 0, 1); set with color=blue on the command line


def load(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(float)
    # 0 (map) .. 1 (pure test colour): the two other channels drop from the map's ~235 to 0, the own one stays high
    own, o1, o2 = (0, 1, 2) if COLOR == 'red' else (2, 0, 1)
    lo = np.maximum(a[..., o1], a[..., o2])
    return np.clip((235 - lo) / 235, 0, 1) * (a[..., own] > 150) * (a[..., own] - lo > 40)


def dots(red):
    core = red > 0.5
    lab, n = ndimage.label(core)
    out = []
    for i in range(1, n + 1):
        area = (lab == i).sum()
        if area < 30:
            continue
        cy, cx = ndimage.center_of_mass(red, lab, i)
        out.append((cx, cy, 2 * np.sqrt(area / np.pi), i))
    return out, lab


def edge_width(red, d):
    cx, cy, diam, _ = d
    r = int(diam) + 4
    y0, x0 = int(cy) - r, int(cx) - r
    win = red[max(y0, 0):int(cy) + r, max(x0, 0):int(cx) + r]
    mid = ((win > 0.2) & (win < 0.8)).sum()
    return mid / (np.pi * diam)


def order(ds):
    """Chain the dots along the route: start at one end, always step to the nearest unused dot."""
    pts = [np.array(d[:2]) for d in ds]
    if not pts:
        return []
    far = max(range(len(pts)), key=lambda i: sum(np.linalg.norm(pts[i] - p) for p in pts))
    chain, left = [far], set(range(len(pts))) - {far}
    while left:
        j = min(left, key=lambda i: np.linalg.norm(pts[i] - pts[chain[-1]]))
        chain.append(j); left.remove(j)
    return [ds[i] for i in chain]


def measure(path):
    red = load(path)
    ds, _ = dots(red)
    ds = order(ds)
    if len(ds) < 3:
        return dict(n=len(ds))
    c = np.array([d[:2] for d in ds])
    gaps = np.linalg.norm(np.diff(c, axis=0), axis=1)
    # straightness: each inner dot against the line through its two neighbours (bends give one larger value)
    off = []
    for a, b, m in zip(c[:-2], c[2:], c[1:-1]):
        v = b - a
        off.append(abs(v[0] * (m - a)[1] - v[1] * (m - a)[0]) / np.linalg.norm(v))
    diam = np.median([d[2] for d in ds])
    return dict(n=len(ds), dot=round(float(diam), 1), gap=round(float(np.median(gaps)), 1),
                ratio=round(float(np.median(gaps) / diam), 2),
                edge=round(float(np.median([edge_width(red, d) for d in ds])), 2),
                line=round(float(np.sort(off)[-3] if len(off) > 3 else max(off)), 1), centres=c)


def screen_route(route, cam, view):
    sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "resolve-bridge"))
    from kit.map_geo import geo
    cx, cy, z, roll = cam
    out = []
    for lon, lat in route:
        x, y = geo(lon, lat)
        ex, ey = (x - cx) / (view * z) * 3840, -(y - cy) / (view * z) * 3840
        out.append((ex, ey))
    return out, roll


def place_error(centres, route, cam, view):
    """Largest distance (px) of a dot centre from the route on screen; tries both roll directions, keeps the better."""
    pts, roll = screen_route(route, cam, view)
    best = None
    for sgn in (1, -1):
        r = np.radians(sgn * roll)
        P = [np.array([1920 + x * np.cos(r) - y * np.sin(r), 1080 + x * np.sin(r) + y * np.cos(r)]) for x, y in pts]
        worst = 0
        for d in centres:
            dist = min(np.linalg.norm(d - (a + np.clip(np.dot(d - a, b - a) / np.dot(b - a, b - a), 0, 1) * (b - a)))
                       for a, b in zip(P, P[1:]))
            worst = max(worst, dist)
        best = worst if best is None else min(best, worst)
    return round(float(best), 1)


if __name__ == '__main__':
    res, opts = {}, {}
    for arg in sys.argv[1:]:
        name, path = arg.split('=', 1)
        if name == 'color':
            COLOR = path
            continue
        if name in ('route', 'view') or name.startswith('cam'):
            opts[name] = path
            continue
        res[name] = measure(path)
        print(name, {k: v for k, v in res[name].items() if k != 'centres'})
    if 'route' in opts:
        route = [tuple(map(float, p.split(','))) for p in opts['route'].split(';')]
        view = float(opts.get('view', 0.595))
        for name, r in res.items():
            cam = opts.get('cam' + name.lstrip('f'))
            if cam and 'centres' in r:
                print(name, 'off the route, worst dot px:', place_error(r['centres'], route, tuple(map(float, cam.split(','))), view))
    if 'f56' in res and 'f57' in res:
        a, b = res['f56']['centres'], res['f57']['centres']
        moves = [np.min(np.linalg.norm(b - p, axis=1)) for p in a]
        print('f56->f57 move px (median):', round(float(np.median(moves)), 2), '| gap/24 =', round(res['f57']['gap'] / 24, 2))
