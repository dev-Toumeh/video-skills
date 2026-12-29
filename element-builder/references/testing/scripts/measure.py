#!/usr/bin/env python3
"""Measure a box-and-text element in a 4K still, by colour. Used to match an engine version to its original.

    measure.py STILL --region x0 y0 x1 y1 --box 121,121,121 --text 235,235,235 [--mark 0,0,0] [--tol 25]

Colours are 0-255 RGB of the flat original values (0.4745 grey -> 121). Put the original and the engine version in
two regions of one still (e.g. top half / bottom half) and run once per region. Prints box size, text size, padding
on each side, the corner inset profile (how round the corners are) and, with --mark, the marker size and its offset
from the box centre. Two runs with different settings give the linear slope to solve for the exact setting.
Needs numpy and Pillow, for example: map-generator/.venv/bin/python <this script>
"""
import argparse
import numpy as np
from PIL import Image


def mask(p, rgb, tol):
    return (np.abs(p - np.array(rgb)).max(axis=2) <= tol)


def bbox(m):
    ys, xs = np.where(m)
    return (xs.min(), xs.max(), ys.min(), ys.max()) if len(xs) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('still'); ap.add_argument('--region', nargs=4, type=int, required=True)
    ap.add_argument('--box', required=True); ap.add_argument('--text', required=True)
    ap.add_argument('--mark'); ap.add_argument('--tol', type=int, default=25)
    a = ap.parse_args()
    x0, y0, x1, y1 = a.region
    p = np.asarray(Image.open(a.still).convert('RGB')).astype(int)[y0:y1, x0:x1]
    rgb = lambda s: tuple(int(v) for v in s.split(','))
    box = mask(p, rgb(a.box), a.tol)
    cnt = box.sum(axis=1); rows = np.where(cnt > cnt.max() * 0.5)[0]           # box rows (ignores a thin leader line)
    bt, bb = rows.min(), rows.max(); cols = np.where(box[bt:bb + 1].any(axis=0))[0]; bl, br = cols.min(), cols.max()
    text = mask(p, rgb(a.text), a.tol); text[:bt] = False; text[bb + 1:] = False; text[:, :bl] = False; text[:, br + 1:] = False
    T = bbox(text)
    bw, bh = br - bl + 1, bb - bt + 1
    top = (T[2] - bt) if T else bh // 2                                        # corner rows: above the text only
    inset = [int(bw - box[bt + k].sum()) for k in range(0, max(1, top), max(1, bh // 20))]
    print(f'box {bw}x{bh} at x {bl + x0}..{br + x0} y {bt + y0}..{bb + y0}')
    if T:
        print(f'text {T[1] - T[0] + 1}x{T[3] - T[2] + 1} | pad L {T[0] - bl} R {br - T[1]} T {T[2] - bt} B {bb - T[3]}')
    print(f'corner inset (every {max(1, bh // 20)} rows from the top): {inset}')
    below = np.where((cnt > 0) & (cnt <= cnt.max() * 0.5))[0]; below = below[below > bb]
    if len(below):
        print(f'thin line below the box: {len(below)} px long, {int(np.median([box[y].sum() for y in below]))} px thick')
    if a.mark:
        M = bbox(mask(p, rgb(a.mark), a.tol))
        if M:
            mc = ((M[0] + M[1]) / 2, (M[2] + M[3]) / 2); bc = ((bl + br) / 2, (bt + bb) / 2)
            print(f'marker {M[1] - M[0] + 1}x{M[3] - M[2] + 1}, centre offset from box centre ({mc[0] - bc[0]:.1f}, {mc[1] - bc[1]:.1f}) px; '
                  f'box left edge - marker centre {bl - mc[0]:.1f} px')


if __name__ == '__main__':
    main()
