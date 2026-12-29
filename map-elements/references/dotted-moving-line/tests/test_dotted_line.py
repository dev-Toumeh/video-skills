"""Offline tests for dotted_line.py (no Resolve). Run:
    cd skills/map-elements/references/dotted-moving-line && ../../../../resolve-bridge/.venv/bin/python -m pytest tests -q
"""
import math
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import dotted_line as d  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
from camera_track import TRACK  # noqa: E402

ROUTE = [(44.0, 29.0), (47.0, 31.0), (51.0, 30.0)]   # the 3D Test route (passed 2026-12-01)


def cfg(**kw):
    base = dict(points=ROUTE, frame=10, end=119, prefix='X_Dots', closest=0.48, view=0.6034,
                dot=0.18, gap=0.6, shadow=False)   # the sizes measured live on 2026-12-01
    base.update(kw)
    return d.DottedLineConfig(**base)


def test_numbers_of_the_tested_route():
    i = d.info(cfg())
    assert max(i['canvas_px']) <= d.MAX_CANVAS              # 1:1 at the closest camera, rectangles around the route
    assert i['dot_px'] == pytest.approx(56.8, abs=0.1)      # measured on screen at f57: 57.3
    assert i['gap_px'] / i['dot_px'] == pytest.approx(0.6 / 0.18)


def test_canvas_follows_the_closest_camera():
    near, far = d.info(cfg(closest=0.24)), d.info(cfg(closest=0.48))
    assert near['dot_px'] == pytest.approx(2 * far['dot_px'])            # twice as close = twice the pixels
    assert max(near['canvas_px']) <= d.MAX_CANVAS and near['pieces'] > far['pieces']  # and split to stay light


def test_long_route_is_light():
    # 2026-12-01: 35.8 Mpx and full-size shadows made the test comp 0.7 s a frame; 131 nodes for one line (user: no)
    i = d.info(cfg(points=d.LONG_TEST_ROUTE, camera_track=TRACK))
    assert i['budget_ok'] and 3 * i['pieces'] + 1 <= d.MAX_NODES
    assert 'Depth = Input { Value = 1, }' in d.build(cfg())


def test_over_budget_is_refused():
    with pytest.raises(ValueError, match='nodes|budget'):
        d.build(cfg(points=d.LONG_TEST_ROUTE))          # every piece sharp at the closest camera: too heavy


def test_pieces_get_the_px_of_the_closest_camera_that_sees_them():
    sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "resolve-bridge"))
    from kit.map_geo import geo, K
    c = cfg(points=d.LONG_TEST_ROUTE, camera_track=TRACK)
    parts, _ = d.pieces(c, d.resolved(c), geo, K)
    ppw = [pc['pw'] / pc['w'] for pc in parts]
    full = 3840 / (0.6034 * 0.48)
    assert max(ppw) == pytest.approx(full, rel=0.01)  # the close-up (Suez, camera 0.48) is sharp
    assert min(ppw) < full / 3                         # Spain is only seen from far: far fewer px


def test_group_has_every_part_and_stable_names():
    t = d.build(cfg(closest=1.2))                           # one piece
    for n in ('X_Dots_Text', 'X_Dots_Reveal', 'X_Dots_RevealLength', 'X_Dots_Plane', 'X_Dots_Merge3D'):
        assert f'{n} = ' in t
    assert 'X_Dots_Empty' not in t and 'X_Dots_Merge = ' not in t      # no blank canvas, no merge without a shadow
    assert 'EffectMask = Input { SourceOp = "X_Dots_Reveal", Source = "Mask", }' in t   # Text+ masked directly
    assert 'LayoutType = Input { Value = 3, }' in t
    assert '((time % 24) / 24 - 1)' in t                     # one gap per loop: no jump
    assert re.search(r'[\d.]+ \* \(1 - 0\.007 / Map_3D_Camera\.Transform3DOp\.Translate\.Z\)', t)   # plane pinned to the map


def test_no_draw_on():
    assert 'RevealLength' not in d.build(cfg(reveal=0))


def test_long_route_splits_and_dots_run_on():
    c = cfg(points=d.LONG_TEST_ROUTE, prefix='X_SpainIndia', reveal=40, camera_track=TRACK)
    i = d.info(c)
    assert i['pieces'] >= 2 and max(i['canvas_px']) <= d.MAX_CANVAS
    t = d.build(c)
    # each piece starts its dots at the phase the whole route has there: (start % gap) is subtracted
    sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "resolve-bridge"))
    from kit.map_geo import geo, K
    st = d.resolved(c)
    parts, total = d.pieces(c, st, geo, K)
    gap, dot = d.width_units(st['gap'], K), d.width_units(st['dot'], K)
    moved = d.shifted(parts[0]['dense'], d.DOT_DROP * dot / d.DOT_DIAM)   # the path the dots run on, whole route
    for n, pc in enumerate(parts, 1):
        assert f'X_SpainIndia_P{n}_Plane = ' in t
        run = sum(math.dist(u, v) for u, v in zip(moved[:pc['i0']], moved[1:pc['i0'] + 1]))
        assert d.num(run % gap) in t
        if n > 1:   # pieces meet on the same moved point
            assert pc['i0'] == parts[n - 2]['i1']
    # draw-on hands over: each piece ends on the frame the next one starts
    frames = [float(f) for f in re.findall(r'_RevealLength = BezierSpline .*?\[([\d.]+)\] = \{ 0,', t)]
    ends = [float(f) for f in re.findall(r'\[([\d.]+)\] = \{ 1, LH', t)]
    assert frames[0] == 10 and ends[-1] == pytest.approx(50) and frames[1:] == pytest.approx(ends[:-1])


@pytest.mark.parametrize('kw, msg', [
    (dict(points=[(44.0, 29.0)]), 'at least 2 points'),
    (dict(closest=0), 'closest'),
    (dict(gap=0.2), 'overlap'),
    (dict(style='nope'), 'unknown style'),
])
def test_refuses(kw, msg):
    with pytest.raises(ValueError, match=msg):
        d.build(cfg(**kw))


def test_white_has_fewer_bigger_dots_with_a_shadow():
    st = d.STYLES['white']
    assert st['gap'] / 0.6 == pytest.approx(1 / 0.6)     # 60% as many dots as the first version (user, 2026-12-01)
    assert st['gap'] / st['dot'] == pytest.approx(0.6 / 0.18)   # same look: gap 3.3 x the dot
    t = d.build(cfg(dot=None, gap=None, shadow=None, closest=1.2))   # one piece
    # the shadow is Text+'s own (element 3): 3 nodes per piece, nothing else (2026-12-01)
    assert 'Enabled3 = Input { Value = 1, }' in t and 'Opacity3 = Input { Value = 0.35, }' in t
    assert re.findall(r'(\w+) = (?!BezierSpline|GroupOperator)\w+ \{ NameSet', t) == ['X_Dots_Text', 'X_Dots_Reveal', 'X_Dots_Plane', 'X_Dots_Merge3D']


def test_smooth_makes_a_curve():
    st = d.resolved(cfg(smooth=True))
    sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "resolve-bridge"))
    from kit.map_geo import geo, K
    parts, _ = d.pieces(cfg(smooth=True), st, geo, K)
    assert len(parts[0]['dense']) > 20

