#!/usr/bin/env python3
"""Water element: lakes that flood and dry along dated shorelines, canals that flow, at real lon/lat.

water_set(config, out) builds one Fusion group (`Water_<Name>`) and a flat preview comp:

- Lakes in the same config group share ONE CustomTool, so neighbouring lakes add up without a seam.
- Each lake has a baked "arrival" field: the geodesic distance (px) the water travels from its inlet (a canal end
  or the lake before it), band by band through the dated shorelines. The fill control moves one threshold through
  that field, so water spreads from the inlet across the basin and dries back the same way; at each dated anchor the
  wet area is exactly that date's trace.
- `rim` tints the water that is new since fill 0 (e.g. the band Lake Nasser gains when it rises).
- The dry patch covers water already in the satellite plate with nearby sand texture (Poisson-blended, sharp).
- Placement: traces are lon/lat; the overlay covers `area` (a lon/lat box) and plane_tools() puts it on its own
  ImagePlane3D at the right place for any map-generator package.

Started from Codex's WaterRig generator (2026-12-02); see ../references/history.md.
"""
import argparse
import hashlib
import json
import math
import re
from pathlib import Path

import cv2
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import dijkstra

R = 6378137.0
IDENT = re.compile(r"[A-Za-z][A-Za-z0-9_]*\Z")
CH = "rgba"
DIST_STEP = 4          # geodesic distances are solved on a grid 4x coarser, then pinned to the bands at full size


# ---------------------------------------------------------------- geography

def merc(lon, lat):
    return math.radians(lon) * R, R * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


def lonlat(mx, my):
    return math.degrees(mx / R), math.degrees(2 * math.atan(math.exp(my / R)) - math.pi / 2)


class Area:
    """A lon/lat box rendered at `size` pixels (Web Mercator, like the map packages)."""

    def __init__(self, spec):
        self.x0, self.y1 = merc(spec["west"], spec["north"])
        self.x1, self.y0 = merc(spec["east"], spec["south"])
        self.size = tuple(int(n) for n in spec["size"])
        aspect = (self.x1 - self.x0) / (self.y1 - self.y0)
        if abs(aspect - self.size[0] / self.size[1]) > 0.002:
            raise ValueError(f"area aspect {aspect:.4f} does not match size {self.size}")

    def px(self, points):
        p = np.array([merc(*q) for q in points], float)
        w, h = self.size
        return np.c_[(p[:, 0] - self.x0) / (self.x1 - self.x0) * w, (self.y1 - p[:, 1]) / (self.y1 - self.y0) * h]

    def resample(self, package, image_key="satellite_detail"):
        """The package's satellite plate cut to this area at this size (for the dry patch and the flat preview)."""
        meta = json.loads((Path(package) / "json/metadata.json").read_text())
        t = meta["detail"]["pixel_transform"]
        (ox, oy), mpp = t["origin_top_left_mercator"], t["meters_per_pixel_x"]
        src = cv2.imread(str(Path(package) / meta["assets"][image_key]), cv2.IMREAD_COLOR)
        w, h = self.size
        sx, sy = (self.x1 - self.x0) / w / mpp, (self.y1 - self.y0) / h / mpp
        m = np.float32([[sx, 0, (self.x0 - ox) / mpp + .5 * sx - .5], [0, sy, (oy - self.y1) / mpp + .5 * sy - .5]])
        return cv2.warpAffine(src, m, (w, h), flags=cv2.WARP_INVERSE_MAP | cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


# ---------------------------------------------------------------- rasters

def polys(data):
    return [p if isinstance(p, dict) else {"points": p, "holes": []} for p in data]


def raster(area, shapes, box=None):
    x, y = (box[0], box[1]) if box else (0, 0)
    w, h = (box[2] - box[0], box[3] - box[1]) if box else area.size
    mask = np.zeros((h, w), np.uint8)
    for p in polys(shapes):
        part = np.zeros_like(mask)
        cv2.fillPoly(part, [np.rint(area.px(p["points"]) - (x, y)).astype(np.int32)], 255)
        for hole in p.get("holes", []):
            cv2.fillPoly(part, [np.rint(area.px(hole) - (x, y)).astype(np.int32)], 0)
        mask |= part
    return mask > 0


def bounds(area, shapes, pad):
    pts = np.concatenate([area.px(p["points"]) for p in polys(shapes)])
    lo, hi = np.floor(pts.min(0)).astype(int) - pad, np.ceil(pts.max(0)).astype(int) + pad + 1
    return (max(0, lo[0]), max(0, lo[1]), min(area.size[0], hi[0]), min(area.size[1], hi[1]))


def geodesic(region, seeds):
    """Distance in full-size px from `seeds` through `region` (16-neighbour Dijkstra on a 4x coarser grid).
    Parts of the region the seeds can't reach start from their own deepest point."""
    s = DIST_STEP
    h, w = region.shape
    hc, wc = -(-h // s), -(-w // s)
    pad = lambda m: np.pad(m, ((0, hc * s - h), (0, wc * s - w)))
    reg = pad(region).reshape(hc, s, wc, s).any((1, 3))
    sed = pad(seeds).reshape(hc, s, wc, s).any((1, 3)) & reg
    idx = -np.ones((hc, wc), np.int64)
    idx[reg] = np.arange(reg.sum())
    padded = np.pad(idx, 2, constant_values=-1)
    rows, cols, wts = [], [], []
    for dy, dx in [(0, 1), (1, 0), (1, 1), (1, -1), (1, 2), (2, 1), (1, -2), (2, -1)]:
        a = idx
        b = padded[2 + dy:2 + dy + hc, 2 + dx:2 + dx + wc]
        ok = (a >= 0) & (b >= 0)
        rows += [a[ok], b[ok]]
        cols += [b[ok], a[ok]]
        wts += [np.full(ok.sum() * 2, math.hypot(dx, dy) * s)]
    n = int(reg.sum())
    graph = sparse.csr_matrix((np.concatenate(wts), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    dist = np.full(n, np.inf)
    sources = idx[sed]
    if len(sources):
        dist = dijkstra(graph, indices=sources, min_only=True)
    while np.isinf(dist).any():   # parts the water can't reach inside the trace: they start when the front is
        reached = np.zeros((hc, wc), bool)   # nearest, plus the straight gap to them (overflow across low ground)
        reached[reg] = np.isfinite(dist)
        left = np.zeros((hc, wc), bool)
        left[reg] = np.isinf(dist)
        if reached.any():
            gap, lab = cv2.distanceTransformWithLabels((~reached).astype(np.uint8), cv2.DIST_L2, 5,
                                                       labelType=cv2.DIST_LABEL_PIXEL)
            yx = np.argwhere(left)
            k = np.argmin(gap[left])
            start, offset = idx[tuple(yx[k])], float(gap[tuple(yx[k])]) * s
            pix = {v: p for v, p in zip(lab[reached], np.argwhere(reached))}
            offset += float(dist[idx[tuple(pix[lab[tuple(yx[k])]])]])
        else:                            # nothing reached yet: start from the deepest point
            depth = cv2.distanceTransform(left.astype(np.uint8), cv2.DIST_L2, 5)
            start, offset = idx[np.unravel_index(np.argmax(depth), depth.shape)], 0.0
        d = dijkstra(graph, indices=[start], min_only=True) + offset
        dist = np.where(np.isinf(dist) & np.isfinite(d), d, dist)
    coarse = np.full((hc, wc), np.nan, np.float32)
    coarse[reg] = dist
    fill = np.where(np.isnan(coarse), np.nanmax(coarse) if reg.any() else 0, coarse)
    full = cv2.resize(fill.astype(np.float32), (wc * s, hc * s), interpolation=cv2.INTER_LINEAR)[:h, :w]
    return full


def arrival(area, body, box, inlet):
    """Per pixel: the threshold (px) at which this lake reaches it; inf where it never does.
    Returns (field, knots) with knots [(fill, threshold)] for the published 0..1 control."""
    stages = sorted((float(s["fill"]), raster(area, s["polygons"], box)) for s in body["shapes"].values())
    fills = [f for f, _ in stages]
    if fills[-1] != 1 or fills[0] < 0 or len(set(fills)) != len(fills):
        raise ValueError(f'{body["name"]}: distinct fill anchors in 0..1 ending at 1')
    field = np.full(stages[0][1].shape, np.inf, np.float32)
    knots, wet, top = [(0.0, 0.5)], np.zeros_like(stages[0][1]), 0.0
    for f, mask in stages:
        region = wet | mask
        band = region & ~wet
        if f == 0:                       # water already there at fill 0 (e.g. Nasser's low level)
            field[band] = 0
            wet = region
            continue
        seeds = wet if wet.any() else inlet & region
        if not seeds.any():              # inlet outside the first shape: nearest shape pixel to it
            d = cv2.distanceTransform((~inlet).astype(np.uint8), cv2.DIST_L2, 5)
            seeds = np.zeros_like(region)
            seeds[np.unravel_index(np.argmin(np.where(band, d, np.inf)), d.shape)] = True
        d = geodesic(region, seeds)[band]
        span = float(d.max() - d.min()) + 1 if d.size else 1
        field[band] = top + 2 + (d - d.min())
        if wet.any() and top == 0:       # islands enclosed by the base level go under first, with no rim
            _, lab = cv2.connectedComponents(np.pad(~wet, 1).astype(np.uint8), connectivity=4)
            enclosed = band & (lab[1:-1, 1:-1] != lab[0, 0])     # not connected to the open ground around
            field[enclosed] = 1
        top += span + 2
        knots.append((f, top + .5))
        wet = region
    return field, knots


def inlet_mask(area, box, body, flows, built):
    h, w = box[3] - box[1], box[2] - box[0]
    m = np.zeros((h, w), np.uint8)
    src = body.get("inlet_from")
    if src in flows:
        x, y = area.px([flows[src]["path"][-1]])[0] - box[:2]
        cv2.circle(m, (int(round(x)), int(round(y))), 6, 1, -1)
    elif src in built:
        m = cv2.dilate(built[src].astype(np.uint8), np.ones((9, 9), np.uint8))
    elif "inlet" in body:
        x, y = area.px([body["inlet"]])[0] - box[:2]
        cv2.circle(m, (int(round(x)), int(round(y))), 6, 1, -1)
    elif src:
        raise ValueError(f'{body["name"]}: inlet_from {src} is neither a flow line nor an earlier body')
    return m > 0


def asset(folder, stem, array):
    digest = hashlib.sha256(array.tobytes()).hexdigest()[:10]
    path = folder / f"{stem}_{digest}_still.png"   # never end in digits: Fusion reads them as frame numbers
    if not path.exists() and not cv2.imwrite(str(path), array):
        raise ValueError(f"could not write {path}")
    return path


# ---------------------------------------------------------------- Fusion text

def num(v):
    return f"{v:.10g}"


def q(t):
    return json.dumps(str(t), ensure_ascii=False)


def val(v):
    if isinstance(v, str):
        v = q(v)
    elif isinstance(v, (list, tuple)):
        v = "{ " + ", ".join(num(n) for n in v) + " }"
    else:
        v = num(v)
    return f"Input {{ Value = {v}, }}"


def link(name, out="Output"):
    return f"Input {{ SourceOp = {q(name)}, Source = {q(out)}, }}"


def expr(text):
    return f"Input {{ Expression = {q(text)}, }}"


def key(k):
    return k if re.fullmatch(r"\w+", k) else "[" + q(k) + "]"


def op(name, kind, inputs, pos, attrs=""):
    body = "\n".join(f"{key(k)} = {v}," for k, v in inputs.items())
    return f"{name} = {kind} {{\nNameSet = true,\n{attrs}\nInputs = {{\n{body}\n}},\nViewInfo = OperatorInfo {{ Pos = {{ {pos[0]}, {pos[1]} }}, }},\n}},"


def loader(name, path, pos, premultiply=False):
    """premultiply=True for pictures with alpha (basins, dry patch); False for data images (fields in RGBA)."""
    clip = (f'Clips = {{ Clip {{ ID = "Clip1", Filename = {q(path)}, StartFrame = -1, Length = 1, LengthSetManually = true, '
            f'TrimIn = 0, TrimOut = 0, ExtendLast = 1000000, GlobalStart = 0, GlobalEnd = 1000000, Loop = 1, }}, }},')
    return op(name, "Loader", {"PostMultiplyByAlpha": val(int(premultiply))}, pos, clip)


def piecewise(x, knots):
    """Fusion CustomTool expression for a piecewise-linear map through knots [(x, y)]."""
    out = num(knots[-1][1])
    for (a, ya), (b, yb) in reversed(list(zip(knots, knots[1:]))):
        out = f"if({x}<{num(b)},{num(ya)}+({x}-{num(a)})*{num((yb - ya) / (b - a))},{out})"
    return out


# ---------------------------------------------------------------- controls

def linear_key(keys, i):
    """A key with handles a third of the way to its neighbours: straight lines between keys."""
    (f, v), h = keys[i], ""
    if i:
        pf, pv = keys[i - 1]
        h += f", LH = {{ {num((2 * f + pf) / 3)}, {num((2 * v + pv) / 3)} }}"
    if i + 1 < len(keys):
        nf, nv = keys[i + 1]
        h += f", RH = {{ {num((2 * f + nf) / 3)}, {num((2 * v + nv) / 3)} }}"
    return f"[{f}] = {{ {num(v)}{h} }},"


class Controls:
    def __init__(self, config, targets, prefix):
        self.prefix, self.specs, self.by_target = prefix, dict(config.get("controls", {})), {t: [] for t in targets}
        for name, spec in self.specs.items():
            if not IDENT.fullmatch(name):
                raise ValueError(f"bad control name {name}")
            for t in spec["targets"]:
                if t not in self.by_target:
                    raise ValueError(f"{name}: unknown target {t} (known: {sorted(self.by_target)})")
                self.by_target[t].append((name, spec.get("operation", "set")))

    def formula(self, target, fallback, part=""):
        e = self.by_target.get(target, [])
        main = next((f"{self.prefix}Controls.{n}{part}" for n, o in e if o == "set"), None)
        mult = [f"{self.prefix}Controls.{n}" for n, o in e if o == "multiply"]
        if not main and not mult:
            return None
        return "min(1,max(0," + "*".join([main or num(fallback), *mult]) + "))"

    def drive(self, target, fallback, part=""):
        f = self.formula(target, fallback, part)
        return expr(f) if f else val(fallback)

    def tools(self, animation, pos):
        user, inputs, published, curves = [], {}, {}, []
        for i, (name, spec) in enumerate(self.specs.items(), 1):
            color = spec["targets"] == ["water.color"]
            default = spec.get("default", 1 if spec.get("operation") == "multiply" else 0)
            for k, part in enumerate(("Red", "Green", "Blue") if color else ("",)):
                cid, v = name + part, (default[k] if color else default)
                group = f", IC_ControlGroup = {i}, IC_ControlID = {k}" if color else ""
                kind = "ColorControl" if color else "SliderControl"
                user.append(f'{cid} = {{ LINKS_Name = {q(name if k == 0 else part)}, LINKID_DataType = "Number", '
                            f'INPID_InputControl = {q(kind)}, INP_Default = {num(v)}, INP_MinScale = 0, INP_MaxScale = 1, '
                            f'INP_MinAllowed = 0, INP_MaxAllowed = 1{group} }},')
                published[cid] = f'InstanceInput {{ SourceOp = "{self.prefix}Controls", Source = "{cid}", Name = {q(name if k == 0 else part)}, Default = {num(v)}, }}'
                if name in animation:
                    curve = f"{self.prefix}Key_{cid}"
                    keys = [(f, x[k] if color else x) for f, x in animation[name]]
                    rows = " ".join(linear_key(keys, i) for i in range(len(keys)))
                    curves.append(f"{curve} = BezierSpline {{ NameSet = true, KeyFrames = {{ {rows} }} }},")
                    inputs[cid] = link(curve, "Value")
                else:
                    inputs[cid] = val(v)
        attrs = "UserControls = ordered() {\n" + "\n".join(user) + "\n},"
        return published, [op(self.prefix + "Controls", "Custom", inputs, pos, attrs), *curves]


# ---------------------------------------------------------------- layers

def group_fields(area, bodies, flows, built, box):
    """Arrival fields of the lakes that share one tool: one owner per pixel, cracks closed. -> fields, knots, top"""
    h, w = box[3] - box[1], box[2] - box[0]
    fields, knots, taken = [], [], np.zeros((h, w), bool)
    for b in bodies:
        f, k = arrival(area, b, box, inlet_mask(area, box, b, flows, built))
        f[taken] = np.inf                        # each pixel belongs to one lake: neighbours add up exactly
        taken |= np.isfinite(f)
        built[b["name"]] = np.isfinite(f)
        fields.append(f)
        knots.append(k)
    any_lake = np.any([np.isfinite(f) for f in fields], 0)
    touching = sum((cv2.dilate(np.isfinite(f).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0).astype(int) for f in fields)
    gap = (touching >= 2) & ~any_lake          # only between two different lakes, never a lake's own bays
    if gap.any():                                # 1-2 px cracks between split traces: give them to the nearest lake
        near = [cv2.erode(np.nan_to_num(f, posinf=1e9), np.ones((5, 5), np.uint8)) for f in fields]
        pick = np.argmin(near, 0)
        for i, f in enumerate(fields):
            take = gap & (pick == i)
            f[take] = near[i][take]
    # Where two split lakes meet (Toshka: a 1 px cut, dry in the 2002/2012 traces), a border pixel gets wet as soon
    # as any neighbour in either lake does, so no dry line shows between two wet lakes.
    k5 = np.ones((3, 3), np.uint8)
    own = [np.isfinite(f) for f in fields]
    for i, f in enumerate(fields):
        others = np.any([o for j, o in enumerate(own) if j != i], 0) if len(own) > 1 else np.zeros_like(own[i])
        border = own[i] & (cv2.dilate(others.astype(np.uint8), k5) > 0)
        if border.any():
            lowest = np.min([cv2.erode(np.nan_to_num(g, posinf=1e9).astype(np.float32), k5) for g in fields], 0)
            f[border] = np.minimum(f[border], lowest[border])
    for f in fields:                             # 1 px dry lines in a trace (cuts, tracing seams): a pixel gets wet
        for _ in range(2):                       # once the pixels on both sides of it are wet
            g = np.pad(np.nan_to_num(f, posinf=1e9), 1, constant_values=1e9)
            pairs = [(g[1:-1, :-2], g[1:-1, 2:]), (g[:-2, 1:-1], g[2:, 1:-1]), (g[:-2, :-2], g[2:, 2:]), (g[:-2, 2:], g[2:, :-2])]
            bridge = np.min([np.maximum(a, b) for a, b in pairs], 0)
            fin = np.isfinite(f) & (bridge >= 2)   # never change the level at fill 0 (values 0 and 1)
            f[fin] = np.minimum(f[fin], bridge[fin])
    top = max(k[-1][1] for k in knots) + 4       # every stored value above this is "never wet"
    return fields, knots, top


def lake_group(area, gname, bodies, flows, built, folder, ctl, style, pos):
    """Up to 4 lakes in one CustomTool. Image1 = arrival fields, Image2 = shadow fields (shifted, softened)."""
    if not 1 <= len(bodies) <= 4:
        raise ValueError(f"group {gname}: 1 to 4 bodies")
    sh = style.get("shadow", {})
    (ox, oy), soft, opacity = sh.get("offset_px", [1.5, 2.5]), float(sh.get("softness_px", 3)), float(sh.get("opacity", .2))
    pad = int(math.ceil(max(abs(ox), abs(oy)) + 2 * soft + 6))
    box = bounds(area, [p for b in bodies for s in b["shapes"].values() for p in polys(s["polygons"])], pad)
    w, h = box[2] - box[0], box[3] - box[1]
    fields, knots, top = group_fields(area, bodies, flows, built, box)
    def encode(fs):
        packed = np.full((h, w, 4), 65535, np.uint16)
        for i, f in enumerate(fs):
            packed[:, :, (2, 1, 0, 3)[i]] = np.rint(np.clip(np.nan_to_num(f, posinf=top), 0, top) / top * 65535)
        return packed
    shadows = []
    for f in fields:                             # soft shadow: distance grows outside the water, then shift
        s = np.minimum(np.nan_to_num(f, posinf=top), top)
        for _ in range(int(math.ceil(2 * soft))):
            s = np.minimum(s, cv2.erode(s, np.ones((3, 3), np.uint8)) + 1)
        shadows.append(cv2.warpAffine(s, np.float32([[1, 0, ox], [0, 1, oy]]), (w, h), borderMode=cv2.BORDER_REPLICATE))
    p1 = asset(folder, f"Water_{gname}_Arrival", encode(fields))
    p2 = asset(folder, f"Water_{gname}_Shadow", encode(shadows))
    node = f"Water_{gname}_Lakes"            # never just Water_<Name>: that is the group's own name
    tools = [loader(node + "_Arrival", p1, (pos, 0)), loader(node + "_Shadow", p2, (pos + 110, 0))]
    inputs = {"Image1": link(node + "_Arrival"), "Image2": link(node + "_Shadow")}
    wet, sha, new = [], [], []
    for i, (b, k) in enumerate(zip(bodies, knots)):
        c = CH[i]
        inputs[f"NumberIn{i + 1}"] = ctl.drive(b["name"] + ".fill", 0)
        inputs[f"Setup{i + 1}"] = val(piecewise(f"n{i + 1}", k))
        d = f"{c}1*{num(top)}"
        wet.append(f"min(1,max(0,s{i + 1}-{d}+.5))")
        sha.append(f"min(1,max(0,(s{i + 1}-{c}2*{num(top)})/{num(soft)}+.5))")
        new.append(f"min(1,max(0,s{i + 1}-{d}+.5))*min(1,max(0,{d}-1.5))")
    inputs["NumberIn5"] = ctl.drive(gname + ".rim", 0)
    for j, ch in enumerate(("Red", "Green", "Blue")):
        inputs[f"NumberIn{6 + j}"] = ctl.drive("water.color", style["water_color"][j], ch)
    inputs["Intermediate1"] = val("min(1," + "+".join(wet) + ")")
    inputs["Intermediate2"] = val(f"{num(opacity)}*min(1," + "+".join(sha) + ")")
    inputs["Intermediate3"] = val("n5*min(1," + "+".join(new) + ")")
    rim = style.get("rim_color", [.42, .78, .95])
    for j, ch in enumerate(("Red", "Green", "Blue")):
        inputs[f"{ch}Expression"] = val(f"n{6 + j}*i1+({num(rim[j])}-n{6 + j})*i3")
    inputs["AlphaExpression"] = val("i1+(1-i1)*i2")
    tools.append(op(node, "Custom", inputs, (pos, 33)))
    return tools, (node, box, val(1), gname)


def flow_layer(area, line, ctl, style, pos):
    name, stroke = "Water_" + line["name"], float(line.get("width_px", 10))
    pts = area.px(line["path"])
    lo, hi = np.floor(pts.min(0) - stroke - 4).astype(int), np.ceil(pts.max(0) + stroke + 4).astype(int)
    box = (max(0, lo[0]), max(0, lo[1]), min(area.size[0], hi[0]), min(area.size[1], hi[1]))
    w, h = box[2] - box[0], box[3] - box[1]
    coords = ", ".join(f"{{ X = {num((x - box[0]) / w - .5)}, Y = {num(.5 - (y - box[1]) / h)}, LX = 0, LY = 0, RX = 0, RY = 0 }}"
                       for x, y in pts)
    mask = op(name + "_Path", "PolylineMask", {
        "MaskWidth": val(w), "MaskHeight": val(h), "UseFrameFormatSettings": val(0), "PixelAspect": val([1, 1]),
        "ClippingMode": 'Input { Value = FuID { "None" }, }', "Solid": val(0), "BorderWidth": val(stroke / w / 2),
        "SoftEdge": val(.75 / w), "WriteLength": ctl.drive(line["name"] + ".flow", 0),
        "Polyline": f"Input {{ Value = Polyline {{ Points = {{ {coords} }} }}, }}"},
        (pos, 0), 'DrawMode = "InsertAndModify", DrawMode2 = "InsertAndModify",')
    rgb = {f"TopLeft{c}": ctl.drive("water.color", style["water_color"][j], c) for j, c in enumerate(("Red", "Green", "Blue"))}
    bg = op(name, "Background", {"Width": val(w), "Height": val(h), "UseFrameFormatSettings": val(0), **rgb,
                                 "TopLeftAlpha": val(1), "EffectMask": link(name + "_Path", "Mask")}, (pos, 33))
    return [mask, bg], (name, box, val(1), line["name"])


def rgba_layer(area, folder, name, image, box, blend, label, pos):
    path = asset(folder, "Water_" + name, image)
    return [loader("Water_" + name, path, (pos, 33), premultiply=True)], ("Water_" + name, box, blend, label)


def dry_patch(area, plate, regions):
    """Sand texture over water that is already in the satellite plate, inside `regions` only."""
    hsv = cv2.cvtColor(plate, cv2.COLOR_BGR2HSV).astype(int)
    # Esri water is green to blue (OpenCV hue 35..115) and darker than sand (sand: hue ~10..25, value > 200)
    water = (hsv[:, :, 0] >= 35) & (hsv[:, :, 0] <= 115) & (hsv[:, :, 1] > 25) & (hsv[:, :, 2] < 210) & regions
    water = cv2.morphologyEx(water.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    water = cv2.dilate(water, np.ones((7, 7), np.uint8)) > 0
    if not water.any():
        return None, None
    x, y, w, h = cv2.boundingRect(water.astype(np.uint8))
    pad = 12
    x0, y0, x1, y1 = max(0, x - pad), max(0, y - pad), min(plate.shape[1], x + w + pad), min(plate.shape[0], y + h + pad)
    best = None
    for dy in range(-3 * h, 3 * h + 1, max(4, h // 4)):     # nearest dry sand window with the same mean colour
        for dx in range(-3 * w, 3 * w + 1, max(4, w // 4)):
            sx0, sy0 = x0 + dx, y0 + dy
            if (dx, dy) == (0, 0) or sx0 < 0 or sy0 < 0 or sx0 + x1 - x0 > plate.shape[1] or sy0 + y1 - y0 > plate.shape[0]:
                continue
            if water[sy0:sy0 + y1 - y0, sx0:sx0 + x1 - x0].any():
                continue
            win = plate[sy0:sy0 + y1 - y0, sx0:sx0 + x1 - x0].astype(float)
            ring = plate[y0:y1, x0:x1][~water[y0:y1, x0:x1]].astype(float)
            score = np.abs(win.reshape(-1, 3).mean(0) - ring.mean(0)).sum() + 0.02 * math.hypot(dx, dy)
            if best is None or score < best[0]:
                best = (score, sx0, sy0)
    _, sx0, sy0 = best
    src = plate[sy0:sy0 + y1 - y0, sx0:sx0 + x1 - x0].copy()
    m = (water[y0:y1, x0:x1] * 255).astype(np.uint8)
    canvas = plate[y0:y1, x0:x1].copy()
    # match the copied sand to the ground just around the water (mean and contrast per channel, in Lab)
    ring = (cv2.dilate(m, np.ones((31, 31), np.uint8)) > 0) & (m == 0)
    lab_src = cv2.cvtColor(src, cv2.COLOR_BGR2LAB).astype(np.float32)
    lab_dst = cv2.cvtColor(canvas, cv2.COLOR_BGR2LAB).astype(np.float32)
    mu_s, sd_s = lab_src.reshape(-1, 3).mean(0), lab_src.reshape(-1, 3).std(0) + 1e-3
    mu_d, sd_d = lab_dst[ring].mean(0), lab_dst[ring].std(0)
    matched = (lab_src - mu_s) * np.minimum(sd_d / sd_s, 1.5) + mu_d
    blended = cv2.cvtColor(np.clip(matched, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    alpha = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 2.0)
    out = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
    out[:, :, :3] = blended
    out[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
    return out, (x0, y0, x1, y1)


# ---------------------------------------------------------------- group, plane, preview

def water_set(config, out, root=Path(".")):
    """Build Water_<Name>.setting (the group) and Water_<Name>_Test.comp (flat preview on the package plate)."""
    area = Area(config["area"])
    name = config["name"]
    prefix = f"Water_{name}_"
    out = Path(out).resolve()                  # Loader paths must be absolute: Resolve can't open relative ones
    folder = out / "media"
    folder.mkdir(parents=True, exist_ok=True)
    bodies = {b["name"]: b for b in config["water_bodies"]}
    flows = {f["name"]: f for f in config.get("flow_lines", [])}
    groups = config.get("groups") or {b: [b] for b in bodies}
    for n in [*bodies, *flows, *groups]:
        if not IDENT.fullmatch(n):
            raise ValueError(f"{n}: names must be Fusion identifiers")
    if sorted(b for g in groups.values() for b in g) != sorted(bodies):
        raise ValueError("every body must be in exactly one group")
    targets = {"water.color", "basins.opacity", "dry.opacity", *(f"{b}.fill" for b in bodies),
               *(f"{g}.rim" for g in groups), *(f"{f}.flow" for f in flows)}
    ctl = Controls(config, targets, prefix)
    style = {"water_color": [.07, .30, .42], **config.get("style", {})}
    layers, tools, x, built = [], [], 165, {}
    package = (root / config["package"]) if config.get("package") else None
    plate = area.resample(package) if package else None
    if plate is not None and config.get("dry_patch"):
        region = np.zeros(area.size[::-1], bool)
        for b in config["dry_patch"]["bodies"]:
            for s in bodies[b]["shapes"].values():
                region |= raster(area, s["polygons"])
        region = cv2.dilate(region.astype(np.uint8), np.ones((25, 25), np.uint8)) > 0
        img, box = dry_patch(area, plate, region)
        if img is not None:
            t, layer = rgba_layer(area, folder, "DryPatch", img, box, ctl.drive("dry.opacity", 1), "Dry patch", x)
            tools += t
            layers.append(layer)
            x += 110
    if config.get("basins"):
        shapes = [p for b in config["basins"] for p in polys(b["polygons"])]
        box = bounds(area, shapes, 3)
        m = raster(area, shapes, box).astype(np.uint8) * 255
        m = cv2.GaussianBlur(m, (0, 0), .7)
        img = np.zeros((*m.shape, 4), np.uint8)
        img[:, :, :3] = np.rint(np.array(style.get("basin_color", [.4, .29, .17])[::-1]) * 255)
        img[:, :, 3] = np.rint(m * style.get("basin_opacity", .16))
        t, layer = rgba_layer(area, folder, "Basins", img, box, ctl.drive("basins.opacity", 0), "Depressions", x)
        tools += t
        layers.append(layer)
        x += 110
    for line in flows.values():                       # canals under the lakes they feed
        t, layer = flow_layer(area, line, ctl, style, x)
        tools += t
        layers.append(layer)
        x += 110
    for g, members in groups.items():
        t, layer = lake_group(area, g, [bodies[b] for b in members], flows, built, folder, ctl, style, x)
        tools += t
        layers.append(layer)
        x += 330
    def group(animation):
        published, ctools = ctl.tools(animation, (55, -66))
        w, h = area.size
        merge = prefix + "Layers"
        inputs = {"Background": link(prefix + "Clear")}
        for i, (node, (x0, y0, x1, y1), blend, label) in enumerate(layers, 1):
            inputs.update({f"Layer{i}.Foreground": link(node), f"Layer{i}.Center": val([(x0 + x1) / 2 / w, 1 - (y0 + y1) / 2 / h]),
                           f"Layer{i}.Blend": blend, f"LayerName{i}": val(label)})
        inputs["LayerOrder"] = "Input { Value = ScriptVal { { [0] = " + ", ".join(str(i) for i in range(1, len(layers) + 1)) + " } }, }"
        clear = op(prefix + "Clear", "Background", {"Width": val(w), "Height": val(h), "UseFrameFormatSettings": val(0),
                                                    "TopLeftAlpha": val(0)}, (55, 33))
        body = "\n".join([*ctools, clear, *tools, op(merge, "MultiMerge", inputs, (55, 99))])
        ins = "\n".join(f"{k} = {v}," for k, v in published.items())
        return (f'Water_{name} = GroupOperator {{\nNameSet = true,\nInputs = ordered() {{\n{ins}\n}},\n'
                f'Outputs = {{ MainOutput1 = InstanceOutput {{ SourceOp = "{merge}", Source = "Output", }}, }},\n'
                f'ViewInfo = GroupInfo {{ Pos = {{ 275, 16.5 }}, }},\nTools = ordered() {{\n{body}\n}},\n}},')
    (out / f"Water_{name}.setting").write_text(f'{{ Tools = ordered() {{\n{group({})}\n}}, ActiveTool = "Water_{name}", }}\n')
    # flat preview: the group over the package plate cut to the area
    pv, anim = config.get("preview"), {}
    if pv and plate is not None:
        fps = float(pv.get("fps", 60))
        dur, handle = round(pv["duration_seconds"] * fps), round(.8 * fps)
        for c, keys in pv["keys"].items():
            if c not in ctl.specs:
                raise ValueError(f"preview key for unknown control {c}")
            fr = [(round(t * fps) + handle, v) for t, v in keys]
            anim[c] = [(0, keys[0][1]), *fr, (dur + 2 * handle - 1, keys[-1][1])]
        map_path = asset(folder, f"Water_{name}_Plate", plate)
        comp = "\n".join([loader("TestMap", map_path, (165, 16.5)), group(anim),
                          op("TestOverMap", "Merge", {"Background": link("TestMap"), "Foreground": link(prefix + "Layers")}, (385, 16.5)),   # Resolve links a group by its inner output tool
                          op("MediaOut1", "Saver", {"Input": link("TestOverMap"), "Index": val("0")}, (495, 16.5))])
        w, h = area.size
        (out / f"Water_{name}_Test.comp").write_text(
            f"Composition {{\nCurrentTime = {handle}, RenderRange = {{ {handle}, {handle + dur - 1} }}, "
            f"GlobalRange = {{ 0, {dur + 2 * handle - 1} }},\nPrefs = {{ Comp = {{ FrameFormat = {{ Width = {w}, Height = {h}, "
            f"Rate = {num(fps)} }} }} }},\nTools = {{\n{comp}\n}},\n}}\n")
    if config.get("plane"):                     # the group + its own ImagePlane3D, ready to paste into a map comp
        pl = config["plane"]
        plane = plane_tools(config, root / pl["package"], pl.get("detail_scale", 1), pl.get("z", 0.0008))
        anim3d = anim if pv and plate is not None and pl.get("animated") else {}
        if pl.get("keys"):                      # a real shot: keys in the comp's own frames, timed to the voice
            anim3d = {}
            for c, keys in pl["keys"].items():
                if c not in ctl.specs:
                    raise ValueError(f"plane key for unknown control {c}")
                if [f for f, _ in keys] != sorted({f for f, _ in keys}):
                    raise ValueError(f"{c}: plane keys must be increasing frames")
                anim3d[c] = [(int(f), v) for f, v in keys]
        (out / f"Water_{name}_3D.setting").write_text(
            f'{{ Tools = ordered() {{\n{group(anim3d)}\n{plane}\n}}, ActiveTool = "Water_{name}", }}\n')
    return out


def plane_tools(config, package, detail_scale, z=0.0008, kit=None):
    """ImagePlane3D text that puts the Water_<Name> output on its own plane at its real place on a package's 3D map
    (detail plane of world width `detail_scale`, as kit.map_geo.for_package)."""
    import sys
    sys.path.insert(0, str(kit or Path(__file__).resolve().parents[5] / "resolve-bridge"))
    from kit.map_geo import for_package
    geo, K = for_package(package, detail_scale)
    a = Area(config["area"])
    cx, cy = geo(*lonlat((a.x0 + a.x1) / 2, (a.y0 + a.y1) / 2))
    width = (a.x1 - a.x0) * K
    name = f'Water_{config["name"]}'
    return op(name + "_Plane", "ImagePlane3D", {
        **{f"Transform3DOp.Scale.{c}": val(width) for c in "XYZ"},
        "Transform3DOp.Translate.X": val(cx), "Transform3DOp.Translate.Y": val(cy), "Transform3DOp.Translate.Z": val(z),
        "MaterialInput": link(name + "_Layers"), "MtlStdInputs.UseTwoSidedLighting": val(1)}, (385, 82.5))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("config", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[5], help="base for config['package'] (default: workspace containing the skills checkout)")
    a = ap.parse_args()
    print(water_set(json.loads(a.config.read_text()), a.out, a.root))


if __name__ == "__main__":
    main()
