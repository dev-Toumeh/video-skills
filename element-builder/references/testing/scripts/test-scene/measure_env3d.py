#!/usr/bin/env python3
"""Measure the 3D test environment stills: per phase and test label, where the marker sits against its reference
Locator3D (px), how big the label is (relative to the hold phase) and its tilt (deg, 0 = level).

    resolve-bridge/.venv/bin/python measure_env3d.py refs.json hold=a.png pan=b.png zoom=c.png roll=d.png back=e.png

refs.json: {"X_Level": {"hold": [x, y], ...}, ...} in 3840x2160 pixels (read from the *_Ref Locator3D Position).
Pass/fail (TODO.md "3D test environment"): marker within 3 px of its place; size follows zoom (on-map, level) or
stays fixed (screen); tilt follows roll (on-map) or stays 0 (level, screen).
"""
import json
import sys
import numpy as np
from PIL import Image
from scipy import ndimage

RED = lambda p: (p[..., 0] > 170) & (p[..., 1] < 110) & (p[..., 2] < 110)
GREY = lambda p: (np.abs(p - 121).max(axis=2) <= 16) & (p.max(axis=2) - p.min(axis=2) <= 10)
# test label -> (marker?, pixels that make up its body)
TESTS = {'X_Screen': (True, GREY), 'X_Level': (True, GREY), 'X_OnMap': (False, RED)}
EXPECT = {'X_Screen': ('fixed', 'level'), 'X_Level': ('zoom', 'level'), 'X_OnMap': ('zoom', 'roll')}


def components(m):
    lab, n = ndimage.label(m)
    return lab, n


def near(m, xy, r):
    h, w = m.shape
    yy, xx = np.ogrid[:h, :w]
    return m & ((xx - xy[0]) ** 2 + (yy - xy[1]) ** 2 <= r * r)


def axis(m):
    ys, xs = np.nonzero(m)
    c = np.cov(np.vstack([xs, ys]))
    vals, vecs = np.linalg.eigh(c)
    vx, vy = vecs[:, 1]
    ang = np.degrees(np.arctan2(-vy, vx))          # screen y down -> counter-clockwise positive
    ang = (ang + 90) % 180 - 90
    proj = (xs - xs.mean()) * vx + (ys - ys.mean()) * vy
    return ang, proj.max() - proj.min()


def ring_centre(p, ref):
    m = near(RED(p), ref, 120)
    lab, n = components(m)
    if not n:
        return None
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    k = int(np.argmax(sizes)) + 1
    ys, xs = np.nonzero(lab == k)
    return xs.mean(), ys.mean()


def body(p, ref, pick, others):
    """The label body near its place. Grey box: fill the text holes, then open with a 45 px square so map borders
    (about 30 px wide) drop out; take the patch closest to the place. Pill: its red letters, minus the other
    labels' red rings."""
    if pick is GREY:
        m = ndimage.binary_fill_holes(near(GREY(p), ref, 1000))
        m = ndimage.binary_opening(m, structure=np.ones((45, 45)))
        lab, n = components(m)
        if not n:
            return None
        cs = ndimage.center_of_mass(m, lab, range(1, n + 1))
        k = int(np.argmin([np.hypot(cx - ref[0], cy - ref[1]) for cy, cx in cs])) + 1
        return axis(lab == k)
    m = near(RED(p), ref, 900)
    for o in others:
        m &= ~near(np.ones_like(m), o, 140)
    lab, n = components(m)
    if not n:
        return None
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    return axis(np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s > 200]))


def main():
    refs = json.load(open(sys.argv[1]))
    stills = dict(a.split('=', 1) for a in sys.argv[2:])
    rows, base = [], {}
    for phase, path in stills.items():
        p = np.asarray(Image.open(path).convert('RGB')).astype(int)
        for t, (marker, pick) in TESTS.items():
            ref = refs[t][phase]
            r = ring_centre(p, ref) if marker else None
            off = None if r is None else float(np.hypot(r[0] - ref[0], r[1] - ref[1]))
            others = [refs[o][phase] for o in TESTS if o != t]
            b = body(p, ref, pick, others)
            ang, size = (None, None) if b is None else b
            base.setdefault(t, (size, ang))
            rows.append((phase, t, off, size / base[t][0] if size else None, None if ang is None else ang - base[t][1]))
    print(f"{'phase':6} {'label':9} {'marker px':>9} {'size x':>7} {'tilt deg':>8}  (size and tilt relative to hold)")
    for ph, t, off, s, a in rows:
        f = lambda v, fmt: '-' if v is None else format(v, fmt)
        print(f"{ph:6} {t:9} {f(off, '9.1f')} {f(s, '7.2f')} {f(a, '8.1f')}")
    print('expected: X_Screen size fixed, level | X_Level size x2 at zoom, level | X_OnMap size x2 at zoom, tilts with roll')


if __name__ == '__main__':
    main()
