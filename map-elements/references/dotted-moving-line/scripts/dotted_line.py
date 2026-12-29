#!/usr/bin/env python3
"""Dotted moving line: a route of dots that keep sliding along it. One engine, looks as config.

    from dotted_line import dotted_line
    text = dotted_line([(67.0, 24.8), (63.0, 20.0), (58.0, 15.0)], frame=10, end=119, prefix="R1_Dots",
                       closest=0.48)   # closest = the smallest camera distance (Translate.Z) in the shot

How it is built (one structure for every style):
- Text+ types the dot glyph (Arial "●") again and again and lays it along the route (Layout = Path). Dot size comes
  from Text+ Size, the gap from CharacterSpacing (calibrated in skill-tests "Dotted Line", 2026-12-01).
- PositionOnPath moves the dots exactly one gap every `loop` frames, so the loop never jumps.
- A thick PolylineMask along the same points draws the route on (WriteLength 0 -> 1) and hides dots outside it.
- All of it on a transparent canvas around the route, on its own ImagePlane3D pinned to the map: the dots grow
  and shrink with the map, like the hand-made original (measured 2026-12-01: dots 4.8x smaller for a 4.65x camera move).
- Light: the route is split into pieces, one canvas and plane each; every piece gets only the px of the closest camera
  that sees it (`camera_track`, read with CAMERA_LUA), so the parts the camera only sees from far are cheap. The dots
  run on across the pieces (same gap and phase) and the draw-on passes from piece to piece.
- The soft shadow is made at 1/4 size. build() refuses a line over BUDGET_MPX (all its pieces are redrawn every frame).
- Camera re-keyed closer somewhere? Rebuild the line with the new track, or that part goes soft.
- The whole line is one group named `prefix`; connect its output (a Merge3D) to the scene's Merge3D.

A new look = a new entry in STYLES, its picture in ../assets/ and its page in ../references/. Nothing else.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "resolve-bridge"))
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "resolve-bridge/bridge"))
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "map-elements/references/labels/scripts"))
from label import node, link, val, expr, num, spline, width_units  # noqa: E402  shared .setting writers

DOT = '●'
# Arial "●" in Text+ at Size S (S x canvas width = px), measured 2026-12-01 at 3840 px, Size 0.05 (S = 192 px):
DOT_DIAM = 0.31       # dot diameter = 0.31 S      (59.5 px)
DOT_ADVANCE = 0.4328  # dot to dot, no spacing     (83.1 px)
SPACING_STEP = 1.0    # each +1 CharacterSpacing adds 1 S (275.1 px at 2)
DOT_DROP = 0.0574     # on a path Text+ draws the dots 0.0574 S to the right of the path (its baseline; 10.5 px at S 183):
                      # the Text+ path is moved that far to the left (a steep Red Sea stretch showed it is sideways, not down)
VIEW = 0.595          # visible width / camera distance: app comps 0.595 (3d-camera-movement); 3D Test 0.6034 (aperture 0.8315 in, 35 mm)
MAX_CANVAS = 3072     # px, longest side of one piece's canvas (at the px the camera needs for it). Few pieces: each
                      # Text+ redrawn every frame costs ~3 ms whatever its size, pixels cost little (2026-12-01:
                      # 1024 px gave 13 + 16 pieces and 131 + 146 nodes, user: far too many)
DEPTH = 1             # 8-bit images: dots need no float precision
BUDGET_MPX = 24.0     # hard limits, build() raises above them: one line's canvases (all redrawn every frame) and
MAX_NODES = 20        # its nodes (3 per piece + 1). 2026-12-01: 67 Mpx + 4-node Gaussian shadows = 0.7 s a frame.
SHADOW_SOFT = 500     # Text+ shadow SoftnessX/Y = SHADOW_SOFT x blur x dot (canvas widths): measured, softness follows the canvas
                      # width, 10 = ~0.1 dot at dot 0.0935 (skill-tests, 2026-12-01)
MARGIN = 1.4         # canvas room around the path, in dot diameters: half a dot + Text+'s baseline shift + the
                      # shadow's offset and blur (2.0 made the close-up pieces 2x bigger than the path, 2026-12-01)
MIN_DOT_PX = 8        # a piece never gets fewer px than this per dot, even where the camera only sees it from far
# Camera samples for `camera_track`: run with fusion_run on the clip (args: from, to), pass the result's `track`
CAMERA_LUA = '''local c = comp:FindTool(args.camera or "Map_3D_Camera"); local t = {}
for f = args.from, args.to do t[#t+1] = {c:GetInput("Transform3DOp.Translate.X", f), c:GetInput("Transform3DOp.Translate.Y", f), c:GetInput("Transform3DOp.Translate.Z", f)} end
return {track = t}'''

# ---------------- styles: the only place a look is defined ----------------
# dot / gap: dot diameter and dot-to-dot distance in map degrees; loop: frames to move one gap; reveal: draw-on frames
# shadow: soft drop shadow under the dots: blend (strength), blur and offset (right, down) in dot diameters; None = none
SHADOW = dict(blend=0.35, blur=0.3, offset=(0.12, 0.25))   # the labels' pill shadow, scaled to a dot
STYLES = {
    # white Arial dots, gap 3.3 x the dot (from the hand-made original: references/hand-made-original.md)
    # gap/dot ratio from the original's Text+ (Size 0.028, 3 spaces). 2026-12-01 (user): dots too small, fewer and bigger:
    # 0.18/0.6 -> 0.30/1.0 = 60% as many dots, each 1.67x bigger; soft shadow added
    'white': dict(dot=0.30, gap=1.0, color=(1.0, 1.0, 1.0), loop=24, reveal=20, shadow=SHADOW,
                  made_for='9:16 short: shipping routes'),
    # money routes: gold, same dots and shadow
    'gold': dict(dot=0.30, gap=1.0, color=(0.831, 0.651, 0.165), loop=24, reveal=20, shadow=SHADOW,
                 made_for='money and trade transfers'),
}


@dataclass
class DottedLineConfig:
    points: list                    # [(lon, lat), ...] along the route, start first
    frame: int                      # comp frame the route starts to draw on
    end: int                        # last comp frame of the clip
    prefix: str                     # group name and prefix of every node inside, e.g. "R1_Dots"
    closest: float                  # smallest camera distance (Translate.Z) in the shot: sets the resolution
    camera_track: list | None = None  # [(x, y, z), ...] camera per frame (CAMERA_LUA): each piece gets only the px of
                                      # the closest camera that sees it. None = every piece sharp at `closest` (heavy)
    style: str = 'white'
    color: tuple | None = None      # None = style colour
    dot: float | None = None        # dot diameter in degrees; None = style
    gap: float | None = None        # dot-to-dot in degrees; None = style
    loop: int | None = None         # frames to move one gap; None = style
    reveal: int | None = None       # frames to draw the whole route on; None = style; 0 = no draw-on
    shadow: bool | None = None      # None = style; False = no shadow
    smooth: bool = False            # True = one smooth curve through the points (Catmull-Rom) instead of straight lines
    world: bool = False             # True = points are already world units (x, y), not lon/lat (used by transfer.py)
    z: float = 0.0070               # dots sit under labels (0.0076), over lines (Z-ORDER-AND-WRITE-ON)
    camera: str = 'Map_3D_Camera'
    quality: float = 1.0            # canvas px per output px at the closest camera (1 = exactly sharp)
    view: float = VIEW              # visible width / camera distance of this comp's camera
    out_w: int = 3840               # output frame width in px (2160 for a 9:16 short)
    out_h: int = 2160               # output frame height in px (3840 for a 9:16 short)
    pos: tuple = (0, 0)


def resolved(cfg: DottedLineConfig) -> dict:
    if cfg.style not in STYLES:
        raise ValueError(f"unknown style '{cfg.style}': {sorted(STYLES)}")
    st = dict(STYLES[cfg.style])
    for k in ('color', 'dot', 'gap', 'loop', 'reveal'):
        if getattr(cfg, k) is not None:
            st[k] = getattr(cfg, k)
    if cfg.shadow is False:
        st['shadow'] = None
    if len(cfg.points) < 2:
        raise ValueError('a route needs at least 2 points')
    if cfg.closest <= 0:
        raise ValueError('closest must be the smallest camera distance (Translate.Z) in the shot, > 0')
    if st['gap'] <= st['dot'] * DOT_ADVANCE / DOT_DIAM:
        raise ValueError(f"gap {st['gap']} is smaller than the dots' own width: dots would overlap")
    return st


def pieces(cfg: DottedLineConfig, st: dict, geo, k):
    """Split the route (world units) into pieces whose canvas (a rectangle around the piece, at the px the camera
    needs for that piece) fits MAX_CANVAS px."""
    pts = [tuple(p) for p in cfg.points] if cfg.world else [geo(lon, lat) for lon, lat in cfg.points]
    if cfg.smooth:
        pts = catmull_rom(pts)
    dot_w = width_units(st['dot'], k)
    margin = MARGIN * dot_w
    ppw = cfg.out_w / (cfg.view * cfg.closest) * cfg.quality          # canvas px per world unit
    max_side = MAX_CANVAS / ppw - 2 * margin
    if max_side <= 0:
        raise ValueError('closest is so small that even one dot needs more than MAX_CANVAS px: raise closest')
    # cut long segments so a piece can always end inside them
    dense = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        n = max(1, math.ceil(math.dist(a, b) / (0.45 * max_side)))
        dense += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(1, n + 1)]
    def box(seg):
        xs, ys = [p[0] for p in seg], [p[1] for p in seg]
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        w, h = max(xs) - min(xs) + 2 * margin, max(ys) - min(ys) + 2 * margin
        return cx, cy, w, h, piece_ppw(cfg, ppw, cx, cy, w, h, dot_w)

    # a piece grows while its own canvas (at the px the camera needs for it) fits MAX_CANVAS: pieces the camera
    # comes close to stay small and tight, pieces only seen from far are long and cheap
    out, start, run = [], 0, 0.0
    while start < len(dense) - 1:
        end = start + 1
        while end + 1 < len(dense):
            cx, cy, w, h, own = box(dense[start:end + 2])
            if max(w, h) * own > MAX_CANVAS:
                break
            end += 1
        seg = dense[start:end + 1]
        cx, cy, w, h, own = box(seg)
        pw, ph = int(math.ceil(w * own / 2) * 2), int(math.ceil(h * own / 2) * 2)
        w, h = pw / own, ph / own                                        # whole pixels: square pixels on the plane
        length = sum(math.dist(a, b) for a, b in zip(seg, seg[1:]))
        out.append(dict(world=seg, i0=start, i1=end, dense=dense, cx=cx, cy=cy, w=w, h=h, pw=pw, ph=ph, side=w, px=max(pw, ph),
                        local=[((x - cx) / w, (y - cy) / h) for x, y in seg], length=length, start=run))
        run += length
        start = end
    return out, run


def piece_ppw(cfg, ppw, cx, cy, w, h, dot_w):
    """Canvas px per world unit a piece needs: that of the closest camera which sees it (camera_track), else `ppw`."""
    if not cfg.camera_track:
        return ppw
    best = 0.0
    for x, y, z in cfg.camera_track:
        vw = cfg.view * z * 1.1                       # visible width, 10% spare
        vh = vw * cfg.out_h / cfg.out_w
        if abs(x - cx) < (vw + w) / 2 and abs(y - cy) < (vh + h) / 2:
            best = max(best, cfg.out_w / (cfg.view * z) * cfg.quality)
    return min(ppw, max(best, MIN_DOT_PX / dot_w))


def catmull_rom(pts, per=12):
    """A smooth curve through the points (Catmull-Rom), `per` points per stretch."""
    if len(pts) < 3:
        return pts
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for j in range(per):
            t = j / per
            out.append(tuple(0.5 * (2 * p1[c] + (-p0[c] + p2[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t * t
                                    + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * t ** 3) for c in (0, 1)))
    out.append(pts[-1])
    return out


def shadow_nodes(q, src, under, sh, dot_px, pw, ph, out_end, pos, mask=None):
    """Soft drop shadow of `src` (black, blurred, moved right/down) merged over `under`; returns (nodes, output name).
    `mask`: the draw-on mask, so no shadow shows ahead of the dots."""
    x, y = pos
    dx, dy = sh['offset'][0] * dot_px / pw, sh['offset'][1] * dot_px / ph
    nodes = [node(f'{q}_ShBlack', 'BrightnessContrast', {'Input': link(src), 'Gain': val(0)}, (x, y - 110)),
             node(f'{q}_ShBlur', 'Blur', {'Input': link(f'{q}_ShBlack'), 'XBlurSize': val(num(sh['blur'] * dot_px))}, (x + 55, y - 110)),
             node(f'{q}_ShMove', 'Transform', {'Input': link(f'{q}_ShBlur'), 'Center': f'Input {{ Value = {{ {num(0.5 + dx)}, {num(0.5 - dy)} }}, }}'}, (x + 110, y - 110)),
             node(f'{q}_ShMerge', 'Merge', {'Background': link(under), 'Foreground': link(f'{q}_ShMove'), 'Blend': val(num(sh['blend'])),
                  **({'EffectMask': link(mask, 'Mask')} if mask else {})}, (x + 110, y - 55))]
    return nodes, f'{q}_ShMerge'


def shadow_inputs(sh, dot_c, path):
    """Text+'s own shadow (shading element 3): no extra nodes. Its offset is in Text+ Size units and turns with the
    dots along the path, so the screen offset (right, down in dots) is turned into the piece's own direction."""
    if not sh:
        return {}
    (x0, y0), (x1, y1) = path[0], path[-1]
    L = math.hypot(x1 - x0, y1 - y0) or 1.0
    dx, dy = (x1 - x0) / L, (y1 - y0) / L                       # along the dots
    vx, vy = sh['offset'][0] * DOT_DIAM, -sh['offset'][1] * DOT_DIAM   # screen right/down -> y up, in Size units
    soft = num(SHADOW_SOFT * sh['blur'] * dot_c)
    return {'Enabled3': val(1), 'Opacity3': val(num(sh['blend'])), 'Red3': val(0), 'Green3': val(0), 'Blue3': val(0),
            'SoftnessX3': val(soft), 'SoftnessY3': val(soft),
            'Offset3': f'Input {{ Value = {{ {num(vx * dx + vy * dy)}, {num(-vx * dy + vy * dx)} }}, }}'}


def cost(parts):
    """Megapixels of all canvases of a line: each is redrawn every frame."""
    return sum(pc['pw'] * pc['ph'] for pc in parts) / 1e6


def check_budget(cfg, parts):
    nodes = 3 * len(parts) + 1
    if nodes > MAX_NODES:
        raise ValueError(f"dotted line '{cfg.prefix}' needs {len(parts)} pieces = {nodes} nodes, over {MAX_NODES}: "
                         "split the route into two lines or raise closest")
    mpx = cost(parts)
    if mpx > BUDGET_MPX:
        raise ValueError(f"dotted line '{cfg.prefix}' needs {mpx:.1f} Mpx a frame, over the {BUDGET_MPX} Mpx budget"
                         + (" (pass camera_track: run CAMERA_LUA on the clip)" if not cfg.camera_track else
                            " even sized from the camera: shorten the route, raise quality < 1 or split it in two lines"))
    return mpx


def polyline(local):
    return 'Polyline { Points = { ' + ', '.join(f'{{ Linear = true, X = {num(x)}, Y = {num(y)} }}' for x, y in local) + ' } }'


def to_canvas(pts, pc):
    """World points -> canvas coordinates: X in canvas widths, Y in canvas heights, centre 0 (Fusion polylines)."""
    return [((x - pc['cx']) / pc['w'], (y - pc['cy']) / pc['h']) for x, y in pts]


def shifted(local, dist):
    """The polyline moved `dist` to the left of its direction (mitred corners), to undo Text+'s baseline offset."""
    out = []
    for i, (x, y) in enumerate(local):
        ns = []
        for a, b in ((local[i - 1], local[i]) if i else (None, None), (local[i], local[i + 1]) if i + 1 < len(local) else (None, None)):
            if a is not None:
                dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
                ns.append((-dy / L, dx / L))
        nx, ny = sum(n[0] for n in ns), sum(n[1] for n in ns)
        L = math.hypot(nx, ny)
        nx, ny = nx / L, ny / L
        miter = 1 / max(0.5, nx * ns[0][0] + ny * ns[0][1])   # keep the offset even at a bend (capped at 2x)
        out.append((x + nx * dist * miter, y + ny * dist * miter))
    return out


def linear(name, f0, f1):
    """0 -> 1 at constant speed from f0 to f1 (pieces hand the draw-on over without slowing down)."""
    d = (f1 - f0) / 3
    return (f'{name} = BezierSpline {{ SplineColor = {{ Red = 230, Green = 150, Blue = 50 }}, NameSet = true, KeyFrames = {{ '
            f'[{num(f0)}] = {{ 0, RH = {{ {num(f0 + d)}, {num(1 / 3)} }} }}, [{num(f1)}] = {{ 1, LH = {{ {num(f1 - d)}, {num(2 / 3)} }} }} }} }},')


def build(cfg: DottedLineConfig, geo=None, k=None) -> str:
    """Engine: returns the .setting text of one dotted line group (output: <prefix>_Merge3D)."""
    if geo is None:
        from kit.map_geo import geo, K as k
    st = resolved(cfg)
    parts, total = pieces(cfg, st, geo, k)
    check_budget(cfg, parts)
    p, t, c, z = cfg.prefix, cfg.frame, cfg.camera, cfg.z
    out_end = cfg.end + 40
    dot_w, gap_w, loop, reveal = width_units(st['dot'], k), width_units(st['gap'], k), st['loop'], st['reveal']
    r, gr, b = st['color']
    W, planes = [], []
    # the Text+ path is moved sideways once for the whole route, then cut: pieces meet on the same moved point
    moved = shifted(parts[0]['dense'], DOT_DROP * dot_w / DOT_DIAM)
    for i, pc in enumerate(parts, 1):
        q = p if len(parts) == 1 else f'{p}_P{i}'
        side, pw, ph, L = pc['w'], pc['pw'], pc['ph'], pc['length']
        dot_c, gap_c = dot_w / side, gap_w / side           # in canvas widths (Text+ Size and mask width use them)
        size = dot_c / DOT_DIAM
        spacing = 1 + (gap_c - DOT_ADVANCE * size) / (SPACING_STEP * size)
        # every piece puts its dots where the whole route has them: first dot one gap behind, minus the piece's phase
        path_w = moved[pc['i0']:pc['i1'] + 1]                              # the path the dots really run on
        phase = sum(math.dist(u, v) for u, v in zip(moved[:pc['i0']], moved[1:pc['i0'] + 1])) % gap_w   # along it
        L = sum(math.dist(u, v) for u, v in zip(path_w, path_w[1:]))       # its own length (a bend changes it)
        pos = f'(((time % {loop}) / {loop} - 1) * {num(gap_w)} - {num(phase)}) / {num(L)}'
        y = 3 * i * 55
        W.append(node(f'{q}_Text', 'TextPlus', {
            'Width': val(pw), 'Height': val(ph), 'UseFrameFormatSettings': val(0), 'Depth': val(DEPTH), 'GlobalOut': val(out_end),
            # the path is moved sideways in world units (before squashing into the canvas), so it works on any rectangle
            'LayoutType': val(3), 'Path': f'Input {{ Value = {polyline(to_canvas(path_w, pc))}, }}',
            'PositionOnPath': expr(pos, num(-(gap_w + phase) / L)),
            'HorizontalLeftCenterRight': val(-1), 'HorizontalJustificationNew': val(0),
            'StyledText': val('"' + DOT * (int(L / gap_w) + 4) + '"'), 'Font': val('"Arial"'), 'Style': val('"Regular"'),
            'Size': val(num(size)), 'CharacterSpacing': val(num(spacing)),
            'Red1': val(num(r)), 'Green1': val(num(gr)), 'Blue1': val(num(b)),
            **shadow_inputs(st.get('shadow'), dot_c, path_w),
            'EffectMask': link(f'{q}_Reveal', 'Mask')}, (0, y)))
        W.append(node(f'{q}_Reveal', 'PolylineMask', {
            'Width': val(pw), 'Height': val(ph), 'UseFrameFormatSettings': val(0), 'Depth': val(DEPTH), 'GlobalOut': val(out_end),
            'Solid': val(0), 'BorderWidth': val(num(dot_c * 2.0)), 'CapStyle': val(0),
            'Polyline': f'Input {{ Value = {polyline(pc["local"])}, }}',
            **({'WriteLength': f'Input {{ SourceOp = "{q}_RevealLength", Source = "Value", }}'} if reveal else {})}, (0, y - 55)))
        if reveal:   # the draw-on runs along the whole route at one speed, piece after piece
            W.append(linear(f'{q}_RevealLength', t + reveal * pc['start'] / total, t + reveal * (pc['start'] + pc['length']) / total))
        tex = f'{q}_Text'
        # the plane floats z above the map; seen from the camera it would look bigger and off its place, so it is
        # pulled toward the camera's point and shrunk by (1 - z / camera height): exact for every point of the plane
        # (an ImagePlane3D is 1 unit wide at Scale 1 whatever the texture px, measured 2026-12-01; height follows the aspect)
        s = expr(f'{num(side)} * (1 - {num(z)} / {c}.Transform3DOp.Translate.Z)', num(side))
        W.append(node(f'{q}_Plane', 'ImagePlane3D', {
            '["Transform3DOp.Translate.X"]': expr(f'{num(pc["cx"])} + ({c}.Transform3DOp.Translate.X - ({num(pc["cx"])})) * {num(z)} / {c}.Transform3DOp.Translate.Z', num(pc['cx'])),
            '["Transform3DOp.Translate.Y"]': expr(f'{num(pc["cy"])} + ({c}.Transform3DOp.Translate.Y - ({num(pc["cy"])})) * {num(z)} / {c}.Transform3DOp.Translate.Z', num(pc['cy'])),
            '["Transform3DOp.Translate.Z"]': val(num(z)), '["Transform3DOp.Scale.X"]': s,
            '["Transform3DOp.Scale.Y"]': s, '["Transform3DOp.Scale.Z"]': s,
            'MaterialInput': link(tex), '["MtlStdInputs.UseTwoSidedLighting"]': val(1)}, (220, y)))
        planes.append(f'{q}_Plane')
    W.append(node(f'{p}_Merge3D', 'Merge3D', {f'SceneInput{i}': link(n) for i, n in enumerate(planes, 1)}, (330, 0)))
    grp = (f'{p} = GroupOperator {{ NameSet = true, Outputs = {{ Output1 = InstanceOutput {{ SourceOp = "{p}_Merge3D", Source = "Output", }}, }}, '
           f'ViewInfo = GroupInfo {{ Pos = {{ {cfg.pos[0]}, {cfg.pos[1]} }}, Flags = {{ Expanded = false, }} }}, '
           'Tools = ordered() {\n\t\t\t' + '\n\t\t\t'.join(W) + '\n\t\t} },')
    import layout
    return layout.group_text('{\n\tTools = ordered() {\n\t\t' + grp + '\n\t}\n}\n', p)


def info(cfg: DottedLineConfig, geo=None, k=None) -> dict:
    """The numbers the engine works out, for checks and tests."""
    if geo is None:
        from kit.map_geo import geo, K as k
    st = resolved(cfg)
    parts, total = pieces(cfg, st, geo, k)
    dot_w = width_units(st['dot'], k)
    return dict(pieces=len(parts), canvas_px=[pc['px'] for pc in parts], canvas=[(pc['pw'], pc['ph']) for pc in parts],
                megapixels=round(cost(parts), 2), budget_ok=cost(parts) <= BUDGET_MPX,
                dot_px=dot_w / parts[0]['w'] * parts[0]['pw'], gap_px=width_units(st['gap'], k) / parts[0]['w'] * parts[0]['pw'],
                route_world=total)


# ---------------- wrapper ----------------
def dotted_line(points, frame, end, prefix, closest, style='white', geo=None, k=None, **kw) -> str:
    """A route of moving dots from points[0] to points[-1], drawn on from `frame`, sharp down to camera distance `closest`.
    `geo`/`k`: the plate's lon/lat mapping (kit.map_geo.for_package); default = the money plate."""
    return build(DottedLineConfig(points=points, frame=frame, end=end, prefix=prefix, closest=closest, style=style, **kw),
                 geo, k)


LONG_TEST_ROUTE = [(-0.3, 39.4), (5.0, 38.0), (11.0, 37.6), (20.0, 34.5), (28.0, 33.0), (32.3, 31.4), (32.55, 29.9),
               (34.5, 27.0), (38.5, 20.5), (42.0, 15.0), (43.4, 12.6), (51.0, 12.5), (60.0, 16.0), (72.8, 18.9)]
# test data: a long sea route across the Mediterranean, Suez and the Red Sea (the test case X_SpainIndia)

if __name__ == '__main__':
    print(info(DottedLineConfig(LONG_TEST_ROUTE, 10, 119, 'Demo_Dots', closest=0.48, view=0.6034)))
