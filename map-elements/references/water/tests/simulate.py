"""Offline copy of the lake CustomTool maths, on the generator's own fields (water.group_fields)."""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import water as W  # noqa: E402


def groups(config):
    """{group: (box, fields, knots)} built exactly as water_set builds them."""
    area = W.Area(config["area"])
    bodies = {b["name"]: b for b in config["water_bodies"]}
    flows = {f["name"]: f for f in config.get("flow_lines", [])}
    sh = config.get("style", {}).get("shadow", {})
    (ox, oy), soft = sh.get("offset_px", [1.5, 2.5]), float(sh.get("softness_px", 3))
    pad = int(math.ceil(max(abs(ox), abs(oy)) + 2 * soft + 6))
    built, out = {}, {}
    for g, members in config["groups"].items():
        mem = [bodies[b] for b in members]
        box = W.bounds(area, [p for b in mem for s in b["shapes"].values() for p in W.polys(s["polygons"])], pad)
        fields, knots, _ = W.group_fields(area, mem, flows, built, box)
        out[g] = (box, fields, knots)
    return area, out


def alpha(fields, knots, fills):
    a = np.zeros(fields[0].shape, np.float32)
    for f, k, v in zip(fields, knots, fills):
        xs, ys = zip(*k)
        a += np.clip(float(np.interp(v, xs, ys)) - np.nan_to_num(f, posinf=1e9) + .5, 0, 1)
    return np.minimum(a, 1)
