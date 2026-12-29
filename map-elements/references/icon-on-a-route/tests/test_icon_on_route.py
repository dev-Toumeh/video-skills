"""Offline tests for icon_on_route.py. Run: ../../../../resolve-bridge/.venv/bin/python -m pytest tests -q"""
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scripts'))
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "resolve-bridge"))
import icon_on_route as I  # noqa: E402
import layout  # noqa: E402
from kit.map_geo import geo  # noqa: E402

SHIP = str(HERE.parents[1] / "dotted-moving-line" / "assets" / "white.png")
WEST = [(60.0, 20.0), (50.0, 20.0)]          # due west on the map
HORMUZ_MUMBAI = [(56.3, 26.6), (58.5, 23.6), (66.0, 21.0), (72.8, 18.9)]


def build(route=WEST, icon=SHIP, **kw):
    base = dict(frame=10, arrive=40, end=100, prefix='X_Ship', closest=0.48, view=0.6034)
    base.update(kw)
    return I.icon_on_route(route, icon=icon, **base)


def spline(text, name):
    i = text.index('KeyFrames = {', text.index(f'{name} = BezierSpline')) + len('KeyFrames = ')
    body = text[i:layout.match_brace(text, i)]
    return [(float(f), float(v)) for f, v in re.findall(r'\[(-?[\d.]+)\] = \{ (-?[\d.e+-]+)', body)]


def test_one_group_with_the_image_and_one_key_per_frame():
    t = build()
    assert t.count(' = GroupOperator') == 1 and 'X_Ship = GroupOperator' in t
    assert f'Filename = "{SHIP}"' in t
    xs = spline(t, 'X_Ship_PlaneXOffset')
    assert [f for f, _ in xs] == list(range(10, 41))


def test_runs_from_first_to_last_point():
    t = build(route=HORMUZ_MUMBAI)
    x, y = spline(t, 'X_Ship_PlaneXOffset'), spline(t, 'X_Ship_PlaneYOffset')
    assert (x[0][1], y[0][1]) == pytest.approx(geo(*HORMUZ_MUMBAI[0]), abs=1e-6)
    assert (x[-1][1], y[-1][1]) == pytest.approx(geo(*HORMUZ_MUMBAI[-1]), abs=1e-6)


def test_heading_follows_the_route_minus_faces():
    rot = spline(build(faces=90), 'X_Ship_PlaneZRotation')     # heading west = 180, bow up = 90 -> 90
    assert all(v == pytest.approx(90) for _, v in rot)
    rot = spline(build(faces=0), 'X_Ship_PlaneZRotation')
    assert all(v == pytest.approx(180) for _, v in rot)


def test_heading_never_jumps_a_full_turn():
    rot = [v for _, v in spline(build(route=HORMUZ_MUMBAI, faces=90), 'X_Ship_PlaneZRotation')]
    assert max(abs(b - a) for a, b in zip(rot, rot[1:])) < 30


def test_no_turn_and_dollar_keep_their_orientation():
    assert 'PlaneZRotation' not in build(turn=False)
    assert 'PlaneZRotation' not in build(icon='$')


def test_shadow_on_by_default_and_can_be_switched_off():
    assert 'X_Ship_ShBlur' in build()
    assert 'X_Ship_ShBlur' not in build(shadow=False)


def test_world_points_are_used_as_given():
    pts = [geo(*q) for q in WEST]
    x = spline(build(route=pts, lonlat=False), 'X_Ship_PlaneXOffset')
    assert x[0][1] == pytest.approx(pts[0][0]) and x[-1][1] == pytest.approx(pts[1][0])


@pytest.mark.parametrize('kw, msg', [
    (dict(route=[(1, 2)]), 'two points'),
    (dict(arrive=10), 'frame < arrive'),
    (dict(end=30), 'frame < arrive'),
    (dict(prefix='9bad'), 'prefix'),
    (dict(icon='/nope/ship.png'), 'existing image'),
    (dict(icon='ship.png'), 'existing image'),
    (dict(closest=0), 'closest'),
    (dict(faces=float('nan')), 'faces'),
])
def test_bad_input_raises(kw, msg):
    with pytest.raises(ValueError, match=msg):
        build(**kw)
