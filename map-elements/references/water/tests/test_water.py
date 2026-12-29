"""Water element offline tests (run with the map-generator venv: numpy, scipy, opencv)."""
import json
from pathlib import Path

import cv2
import numpy as np
import pytest

import simulate as S
import water as W

TOSHKA = json.loads((Path(__file__).resolve().parents[1] / "examples/toshka.json").read_text())


@pytest.fixture(scope="module")
def built():
    return S.groups(TOSHKA)


def traces(area, box, bodies, upto):
    m = np.zeros((box[3] - box[1], box[2] - box[0]), bool)
    for b in bodies:
        for s in b["shapes"].values():
            if s["fill"] <= upto:
                m |= W.raster(area, s["polygons"], box)
    return m


@pytest.mark.parametrize("anchor", [0.15, 0.5, 1.0])
def test_dated_shorelines_exact(built, anchor):
    area, groups = built
    box, fields, knots = groups["Toshka"]
    bodies = [b for b in TOSHKA["water_bodies"] if b["name"] in TOSHKA["groups"]["Toshka"]]
    wet = S.alpha(fields, knots, [anchor] * 3) > .5
    want = traces(area, box, bodies, anchor)
    # the only allowed difference: 1-2 px cracks between split lakes, now filled
    assert (wet & ~want).sum() <= 400 and (want & ~wet).sum() <= 100


def test_no_seam_at_full(built):
    area, groups = built
    box, fields, knots = groups["Toshka"]
    a = S.alpha(fields, knots, [1] * 3)
    inside = cv2.erode((a > .5).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    assert int((inside & (a < .999)).sum()) == 0


def test_flood_starts_at_inlet(built):
    area, groups = built
    box, fields, knots = groups["Toshka"]
    f1 = fields[0]
    first = np.unravel_index(np.nanargmin(np.where(np.isfinite(f1), f1, np.nan)), f1.shape)
    assert (np.isfinite(f1) & (f1 <= np.nanmin(np.where(np.isfinite(f1), f1, np.nan)) + 1)).sum() < 60   # one start
    end = area.px([TOSHKA["flow_lines"][0]["path"][-1]])[0] - box[:2]
    lake1 = [b for b in TOSHKA["water_bodies"] if b["name"] == "Lake1"][0]
    first_shape = min(lake1["shapes"].values(), key=lambda s: s["fill"])
    ys, xs = np.nonzero(W.raster(area, first_shape["polygons"], box))
    nearest = np.hypot(xs - end[0], ys - end[1]).min()
    assert np.hypot(first[1] - end[0], first[0] - end[1]) <= nearest + 3   # starts at the lake's point nearest the canal


def test_nasser_low_at_zero_and_monotonic(built):
    area, groups = built
    box, fields, knots = groups["Nasser"]
    low = W.raster(area, [b for b in TOSHKA["water_bodies"] if b["name"] == "LakeNasser"][0]["shapes"]["EsriLow"]["polygons"], box)
    assert ((S.alpha(fields, knots, [0]) > .5) ^ low).sum() == 0
    areas = [(S.alpha(fields, knots, [v]) > .5).sum() for v in np.linspace(0, 1, 11)]
    assert areas == sorted(areas)


def test_never_end_names_in_digits(tmp_path):
    p = W.asset(tmp_path, "Water_X_Arrival", np.zeros((4, 4), np.uint8))
    assert p.stem.endswith("_still")
