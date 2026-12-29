"""Offline tests for transfer.py (Transfer A -> B). Run: ../../../../resolve-bridge/.venv/bin/python -m pytest tests -q"""
import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "resolve-bridge"))
import transfer as T  # noqa: E402
from kit.map_geo import geo  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
from camera_track import TRACK  # noqa: E402

INDIA, SPAIN = (72.8, 18.9), (-0.3, 39.4)   # the skill-tests case (passed 2026-12-01)


def build(**kw):
    base = dict(a=INDIA, b=SPAIN, frame=10, arrive=70, end=239, prefix='X_Pay', closest=0.48, view=0.6034, camera_track=TRACK)
    base.update(kw)
    return T.transfer(**base)


def test_arc_runs_from_a_to_b_and_bows_north():
    A, B = geo(*INDIA), geo(*SPAIN)
    pts = T.arc(A, B)
    assert pts[0] == pytest.approx(A) and pts[-1] == pytest.approx(B)
    mid = pts[len(pts) // 2]
    assert mid[1] > (A[1] + B[1]) / 2          # north of the straight line


def test_route_only_and_with_a_traveller():
    t, outs = build()
    assert outs == ['X_Pay_Route'] and 'X_Pay_Traveller' not in t
    t, outs = build(traveller='$')
    assert outs == ['X_Pay_Route', 'X_Pay_Traveller']
    assert t.count('{') == t.count('}')
    # curve names are the ones Fusion gives on paste, so they stay stable
    for n in ('X_Pay_Traveller_PlaneXOffset', 'X_Pay_Traveller_PlaneYOffset', 'X_Pay_Traveller_ShowBlend'):
        assert f'{n} = BezierSpline' in t


def test_traveller_moves_one_key_per_frame_from_a_to_b():
    t, _ = build(traveller='$')
    block = t.split('X_Pay_Traveller_PlaneXOffset = BezierSpline', 1)[1].split('} } },', 1)[0]
    frames = [float(f) for f in re.findall(r'\[([\d.]+)\] = \{', block)]
    assert frames[0] == 10 and frames[-1] == 70 and len(frames) == 61
    first = float(re.search(r'\[10\] = \{ (-?[\d.e-]+)', block).group(1))
    assert first == pytest.approx(geo(*INDIA)[0], abs=1e-6)


def test_dots_draw_ahead_of_the_traveller():
    t, _ = build(traveller='$')
    starts = [float(f) for f in re.findall(r'X_Pay_Route\w*_RevealLength = BezierSpline .*?\[([\d.]+)\] = \{ 0,', t)]
    assert min(starts) == pytest.approx(10 - 3)    # 3 frames ahead (lead)


def test_waypoints_and_refusal():
    t, _ = build(path=[(55, 30), (30, 36)])
    assert 'X_Pay_Route' in t
    with pytest.raises(ValueError, match='arrive'):
        build(arrive=5)

