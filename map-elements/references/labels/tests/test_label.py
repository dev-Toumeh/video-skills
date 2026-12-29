"""Offline engine checks; goldens captured before camera-behaviour changes.

Run: python3 -m pytest tests -q
Goldens use config() below, geo(lon, lat)=(lon/100, lat/100), k=1e-7.
Never regenerate goldens from the new engine to make a failing comparison pass.
Exception, by the user's design decision only: pill.setting regenerated 2026-11-29 for the new pill (smaller box,
text centred per word), approved by the user from skill-tests "Pill Design".
"""
from dataclasses import replace
import json
from pathlib import Path
import re
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import label

STYLES = tuple(label.STYLES)
BEHAVIOURS = ('on-map', 'level', 'screen')
GOLDEN = Path(__file__).parent / 'golden'


def config(style='pill', **kw):
    cfg = label.LabelConfig(text='دمشق', lon=36.3, lat=33.5, frame=22, end=159,
                            prefix='Test_Label', style=style, color=(.843, .149, .180),
                            ring_color=(1, .8, .1), side='n', text_deg=1.235,
                            comp_size=(2160, 3840))  # Syria's portrait frame: the screen numbers below are its numbers
    return replace(cfg, **kw)


def geo(lon, lat):
    return lon / 100, lat / 100


def build(cfg):
    return label.build(cfg, geo=geo, k=1e-7)


def node_blocks(text):
    """Collect named tools, balancing braces outside quoted Lua strings."""
    blocks = {}
    for match in re.finditer(r'\b(\w+) = (\w+) \{', text):
        name, kind = match.groups()
        if kind in ('Input', 'InstanceInput', 'InstanceOutput', 'GroupInfo', 'OperatorInfo', 'FuID'):
            continue
        depth = 1
        quoted = escaped = False
        start = match.end()
        for i in range(start, len(text)):
            c = text[i]
            if quoted:
                if escaped:
                    escaped = False
                elif c == '\\':
                    escaped = True
                elif c == '"':
                    quoted = False
            elif c == '"':
                quoted = True
            elif c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0:
                    blocks[name] = (kind, text[start:i])
                    break
        else:
            pytest.fail(f'unclosed node {name}')
    return blocks


def balanced(text):
    # Ignore text, expressions and other quoted Lua strings (including escaped quotes).
    text = re.sub(r'"(?:\\.|[^"\\])*"', '', text)
    depth = 0
    for c in text:
        depth += (c == '{') - (c == '}')
        assert depth >= 0
    assert depth == 0


@pytest.mark.parametrize('style', STYLES)
@pytest.mark.parametrize('behaviour', BEHAVIOURS)
def test_build_structure(style, behaviour):
    cfg = config(style, behaviour=behaviour)
    text = build(cfg)
    balanced(text)
    nodes = node_blocks(text)
    assert cfg.prefix in nodes
    assert all(name.startswith(cfg.prefix) for name in nodes)
    assert len(nodes) >= 4
    for source in re.findall(r'SourceOp = "([^"]+)"', text):
        assert source in nodes
    if behaviour == 'screen':
        assert not any(kind in ('ImagePlane3D', 'Merge3D') for kind, _ in nodes.values())
        assert nodes[cfg.prefix + '_Locator'][0] == 'Locator3D'
        kind, pop = nodes[cfg.prefix + '_Pop']
        assert kind == 'Transform'
        assert 'Center = ' + label.link(cfg.prefix + '_Locator', 'Position') in pop
        assert 'Size = ' + label.anim(cfg.prefix + '_PopSize') in pop
        assert 'SourceOp = "Test_Label_Pop", Source = "Output"' in text
        loc = nodes[cfg.prefix + '_Locator'][1]
        for key, value in [('Transform3DOp.Translate.X', .363), ('Transform3DOp.Translate.Y', .335),
                           ('Transform3DOp.Translate.Z', 0)]:  # on the map plane (Syria had .002: 3 px off at 2x zoom)
            assert f'["{key}"] = {label.val(label.num(value))}' in loc
        assert 'Width = ' + label.val(2160) in loc
        assert 'Height = ' + label.val(3840) in loc
        assert 'UseFrameFormatSettings = ' + label.val(0) in loc
    else:
        assert nodes[cfg.prefix + '_Plane'][0] == 'ImagePlane3D'


@pytest.mark.parametrize('style', STYLES)
def test_on_map_golden(style):
    # The only change since the goldens: the Merge3D parallax shift (on_its_place, 2026-11-29). Strip it; all else is byte-identical.
    text = re.sub(r', \["Transform3DOp\.Translate\.[XY]"\] = Input \{ Value = 0, Expression = "[^"]*", \}', '',
                  build(config(style, behaviour='on-map',  # screen-flat's golden has Syria's pop (15, 25); default is (6, 10) since 2026-11-29
                               **({'pop': (15, 25)} if style == 'screen-flat' else {}),
                               **({'shadow': False} if style == 'charcoal' else {}))))  # charcoal shadow added 2026-11-29
    # and the "Dot Color" picker on marker groups (user, 2026-11-29)
    text = re.sub(r'Inputs = ordered\(\) \{ (?:Dot\w+ = InstanceInput \{[^}]*\}, )*\}, ', '', text)
    golden = (GOLDEN / f'{style}.setting').read_bytes()
    if style == 'pill':
        # The shadow now has a renderer wrapper. Preserve every original inner tool's
        # inputs/curves against the untouched golden; layout positions may change.
        nodes = node_blocks(text)
        for name, (kind, body) in node_blocks(golden.decode()).items():
            if kind != 'GroupOperator':
                assert nodes[name][0] == kind
                assert nodes[name][1].split('ViewInfo =')[0] == body.split('ViewInfo =')[0]
    else:
        assert text.encode() == golden


@pytest.mark.parametrize('style', STYLES)
@pytest.mark.parametrize('behaviour', ['on-map', 'level'])
def test_drop_in_is_an_option(style, behaviour):
    """drop=True (an effect, user 2026-12-01): every 3D plane waits under the map (Z -1) until frame-1, then falls from
    z + 1.6 to z over 10 frames, with no pop. Off by default: the plane sits at z, as before."""
    assert 'ZOffset' not in build(config(style, behaviour=behaviour))
    cfg = config(style, behaviour=behaviour, drop=True)
    nodes = node_blocks(build(cfg))
    planes = [n for n, (kind, _) in nodes.items() if kind == 'ImagePlane3D']
    assert planes
    for plane in planes:
        assert f'SourceOp = "{plane}ZOffset"' in nodes[plane][1]
        keys = [(int(f), float(v)) for f, v in re.findall(r'\[(-?\d+)\] = \{ ([^,]+),', nodes[plane + 'ZOffset'][1])]
        z = keys[-1][1]
        assert keys == [(21, -1), (22, pytest.approx(z + 1.6)), (32, z)]
    scale = re.findall(r'\[-?\d+\] = \{ ([^,]+),', nodes[cfg.prefix + '_Scale'][1])
    assert float(scale[0]) > 0   # no pop from 0


@pytest.mark.parametrize('style', ['screen-flat', 'leader', 'marker-box'])
@pytest.mark.parametrize('behaviour', ['on-map', 'level', 'screen'])
def test_dot_color_input_and_picker(style, behaviour):
    text = build(config(style, behaviour=behaviour, dot_color=(1, 1, 1)))
    dot = node_blocks(text)['Test_Label_Dot'][1]
    assert all(f'{c} = Input {{ Value = 1, }}' in dot for c in ('Red', 'Green', 'Blue'))
    for c in ('Red', 'Green', 'Blue'):
        assert f'Dot{c} = InstanceInput {{ SourceOp = "Test_Label_Dot", Source = "{c}", ' in text
    assert 'Name = "Dot Color"' in text
    assert 'DotRed' not in build(config('pill', behaviour=behaviour))


@pytest.mark.parametrize('style', STYLES)
@pytest.mark.parametrize('behaviour', ['on-map', 'level'])
def test_3d_labels_sit_on_their_place(style, behaviour):
    cfg = config(style, behaviour=behaviour, camera='Cam')
    merge = node_blocks(build(cfg))[cfg.prefix + '_Merge3D'][1]
    x, y = geo(cfg.lon, cfg.lat)
    for a, v in (('X', x), ('Y', y)):
        e = f'(Cam.Transform3DOp.Translate.{a} - ({label.num(v)})) * {label.num(cfg.z)} / Cam.Transform3DOp.Translate.Z'
        assert f'["Transform3DOp.Translate.{a}"] = ' + label.expr(e) in merge


@pytest.mark.parametrize('style', STYLES)
def test_level_only_changes_plane_roll(style):
    cfg = config(style, behaviour='level', camera='Custom_Camera')
    text = build(cfg)
    rotation = ', ["Transform3DOp.Rotate.Z"] = ' + label.expr('Custom_Camera.Transform3DOp.Rotate.Z')
    planes = [body for kind, body in node_blocks(text).values() if kind == 'ImagePlane3D']
    assert len(planes) == (2 if label.STYLES[style].get('shadow') else 1)
    assert all(rotation in body for body in planes)
    assert text.count(rotation) == len(planes)
    assert text.replace(rotation, '') == build(replace(cfg, behaviour='on-map'))


@pytest.mark.parametrize('style,expected', [('pill', 'on-map'), ('outline', 'on-map'),
    ('charcoal', 'level'), ('marker-box', 'level'), ('leader', 'level'), ('screen-flat', 'screen')])
def test_style_default(style, expected):
    assert build(config(style)) == build(config(style, behaviour=expected))


@pytest.mark.parametrize('style', STYLES)
def test_screen_preserves_image_and_size_and_pop(style):
    cfg = config(style, behaviour='screen')
    nodes = node_blocks(build(cfg))
    original = node_blocks(build(replace(cfg, behaviour='on-map')))
    for suffix in ('Text', 'Leader', 'Ring', 'Dot', 'Shapes', 'Render', 'Label'):
        name = cfg.prefix + '_' + suffix
        if name in original:
            # group_text recalculates flow positions for the different graph; image inputs must match.
            assert nodes[name][0] == original[name][0]
            assert nodes[name][1].split('ViewInfo =')[0] == original[name][1].split('ViewInfo =')[0]
    st = label.STYLES[style]
    assert st['screen_text_px'] == 100 * 3840 / 2160
    letter = 160 if st.get('family') == 'marker' else 156
    assert 'Size = ' + label.val(label.num(100 / letter)) in nodes[cfg.prefix + '_Canvas'][1]
    a, b = st['pop']
    pop = nodes[cfg.prefix + '_PopSize'][1]
    assert f'[{cfg.frame - 1}] = {{ 0,' in pop
    assert f'[{cfg.frame - 1 + a}] = {{ ' in pop
    assert f'[{cfg.frame - 1 + b}] = {{ 1,' in pop
    doubled = node_blocks(build(replace(cfg, screen_text_px=st['screen_text_px'] * 2)))
    assert 'Size = ' + label.val(label.num(200 / letter)) in doubled[cfg.prefix + '_Canvas'][1]
    assert nodes[cfg.prefix + '_Text'] == doubled[cfg.prefix + '_Text']


@pytest.mark.parametrize('style', STYLES)
def test_screen_links(style):
    cfg = config(style, behaviour='screen', camera='Custom_Camera')
    names = node_blocks(build(cfg))
    links = label.screen_links(cfg)
    assert links == [('Test_Label.SceneInput', 'Custom_Camera.Output'),
                     ('Merge.Background', 'Renderer3D.Output'), ('Merge.Foreground', 'Test_Label.Output')]
    external = {'Merge', 'Renderer3D', cfg.camera}
    for target, source in links:
        assert target.rsplit('.', 1)[0] in names or target.rsplit('.', 1)[0] in external
        assert source.rsplit('.', 1)[0] in names or source.rsplit('.', 1)[0] in external
    assert label.screen_links(replace(cfg, behaviour='on-map', shadow=False)) == []
    assert label.screen_links(replace(cfg, behaviour='level', shadow=False)) == []


@pytest.mark.parametrize('style', ['pill', 'charcoal', 'outline'])
@pytest.mark.parametrize('mode', ['on-map', 'level'])
@pytest.mark.parametrize('size', [(3840, 2160), (2160, 3840)])
def test_shadowed_3d_has_isolated_renderer(style, mode, size):
    cfg = config(style, behaviour=mode, shadow=True, comp_size=size, camera='Custom_Camera')
    text = build(cfg)
    nodes = node_blocks(text)
    p = cfg.prefix
    assert nodes[p + '_Scene'][0] == 'Merge3D'
    scene = nodes[p + '_Scene'][1]
    assert 'SceneInput1 = ' + label.link(p + '_Merge3D') in scene
    assert 'Transform3DOp' not in scene  # camera must not inherit the label's parallax shift
    header = nodes[p][1].split('Tools = ordered()')[0]
    assert f'Camera = InstanceInput {{ SourceOp = "{p}_Scene", Source = "SceneInput2", }}' in header
    assert f'Output1 = InstanceOutput {{ SourceOp = "{p}_Renderer", Source = "Output", }}' in header
    kind, renderer = nodes[p + '_Renderer']
    assert kind == 'Renderer3D'
    assert 'SceneInput = ' + label.link(p + '_Scene') in renderer
    assert 'RendererType = Input { Value = FuID { "RendererOpenGL" }, }' in renderer
    assert 'Width = ' + label.val(size[0]) in renderer
    assert 'Height = ' + label.val(size[1]) in renderer
    assert 'UseFrameFormatSettings = ' + label.val(0) in renderer
    # Follow the renderer's scene graph: every plane must be inside it.
    def descendants(name):
        sources = re.findall(r'SceneInput\d* = Input \{ SourceOp = "([^"]+)"', nodes[name][1])
        return {name}.union(*(descendants(source) for source in sources))
    scene_nodes = descendants(p + '_Scene')
    planes = {name for name, (kind, _) in nodes.items() if kind == 'ImagePlane3D'}
    assert planes == {p + '_Plane', p + '_Shadow'}
    assert planes <= scene_nodes
    assert planes.isdisjoint(re.findall(r'SourceOp = "([^"]+)"', header))
    pairs = label.links(cfg)
    assert pairs == [(p + '.Camera', 'Custom_Camera.Output'),
                     ('Merge.Background', 'Renderer3D.Output'), ('Merge.Foreground', p + '.Output')]
    assert label.screen_links(cfg) == pairs
    for target, source in pairs:
        for endpoint in (target, source):
            assert endpoint.rsplit('.', 1)[0] in nodes.keys() | {'Merge', 'Renderer3D', cfg.camera}


@pytest.mark.parametrize('mode', ['on-map', 'level'])
def test_unshadowed_pill_preserves_original_label(mode):
    cfg = config('pill', behaviour=mode, shadow=False)
    text = build(cfg)
    nodes = node_blocks(text)
    golden = node_blocks((GOLDEN / 'pill.setting').read_text())
    rotation = ', ["Transform3DOp.Rotate.Z"] = ' + label.expr(cfg.camera + '.Transform3DOp.Rotate.Z')
    for suffix in ('Text', 'Plane', 'Scale', 'Y'):
        name = cfg.prefix + '_' + suffix
        assert nodes[name][0] == golden[name][0]
        assert nodes[name][1].replace(rotation, '').split('ViewInfo =')[0] == golden[name][1].split('ViewInfo =')[0]
    assert not any(kind == 'Renderer3D' for kind, _ in nodes.values())
    assert 'Camera = InstanceInput' not in text
    assert 'Output1 = InstanceOutput { SourceOp = "Test_Label_Merge3D", Source = "Output"' in text
    assert label.links(cfg) == []


@pytest.mark.parametrize('size', [(0, 10), (3840,), (3840, 2160, 1), (3840.5, 2160)])
def test_shadowed_renderer_rejects_bad_frame_size(size):
    with pytest.raises(ValueError, match='comp_size'):
        build(config('charcoal', comp_size=size))


@pytest.mark.parametrize('style', ['screen-flat', 'leader', 'marker-box'])
@pytest.mark.parametrize('mode', BEHAVIOURS)
@pytest.mark.parametrize('side', ['n', 's', 'e', 'w', 'ne', 'invalid'])
def test_sides(style, mode, side):
    cfg = config(style, behaviour=mode, side=side)
    if side in label.STYLES[style]['sides']:
        build(cfg)
    else:
        with pytest.raises(ValueError, match='measured for sides'):
            build(cfg)


@pytest.mark.parametrize('value', ['', 'on-screen', 'bad'])
def test_bad_behaviour(value):
    cfg = config(behaviour=value)
    for call in (build, label.screen_links):
        with pytest.raises(ValueError, match='allowed values: on-map, level, screen'):
            call(cfg)


def test_bad_style():
    with pytest.raises(ValueError, match='unknown style'):
        build(config('unknown'))


@pytest.mark.parametrize('prefix', ['', 'bad-name', 'bad name', '1Label', 'مدينة', 'x"'])
def test_bad_prefix(prefix):
    with pytest.raises(ValueError, match='prefix'):
        build(config(prefix=prefix))


@pytest.mark.parametrize('pixels', [0, -1, float('nan'), float('inf')])
def test_bad_screen_size(pixels):
    with pytest.raises(ValueError, match='positive finite'):
        build(config(behaviour='screen', screen_text_px=pixels))


def test_required_colours():
    with pytest.raises(ValueError, match='pass color'):
        build(config(color=None))
    with pytest.raises(ValueError, match='pass ring_color'):
        build(config('leader', ring_color=None))


def test_dot_override_and_marker_anchor():
    cfg = config('marker-box', extra={'dot_color': (1, 1, 1)}, behaviour='level')
    nodes = node_blocks(build(cfg))
    dot = nodes[cfg.prefix + '_Dot'][1]
    assert 'Red = ' + label.val(1) in dot
    assert 'Translate' not in dot and 'Center' not in dot
    assert 'Transform3DOp.Rotate.Z' in nodes[cfg.prefix + '_Plane'][1]


def test_strings_and_braces():
    text = 'مدينة {س} "quote" \\ newline\n'
    output = build(config(text=text))
    assert label.val(json.dumps(text, ensure_ascii=False)) in output
    balanced(output)


def test_wrappers(monkeypatch):
    calls = []
    monkeypatch.setattr(label, 'build', lambda cfg: calls.append(cfg) or 'settings')
    assert label.tag('text', 1, 2, 3, 4, 'Tag', behaviour='level') == 'settings'
    assert calls[-1].style == 'pill' and calls[-1].behaviour == 'level'
    assert label.city_label('city', 1, 2, 3, 4, 'City', side='w', screen_text_px=200) == 'settings'
    assert calls[-1].style == 'screen-flat' and calls[-1].side == 'w'
    assert calls[-1].screen_text_px == 200


def test_in_frame_and_checks():
    cam = dict(tx=.363, ty=.335, w=2, roll=0)
    cfg = config()
    assert label.in_frame(cam, cfg.lon, cfg.lat, geo, 1e-7)
    assert not label.in_frame(cam, cfg.lon + 100, cfg.lat, geo, 1e-7)
    # Roll changes the short axis: 0.8 units right is inside at 0 degrees, outside at 90.
    assert label.in_frame(cam, cfg.lon + 80, cfg.lat, geo, 1e-7)
    assert not label.in_frame(dict(cam, roll=90), cfg.lon + 80, cfg.lat, geo, 1e-7)
    label.check_in_frame(cfg, {1: cam}, [1, 2], geo=geo, k=1e-7, margin_deg=0)
    with pytest.raises(ValueError, match='out of frame.*3..3'):
        label.check_in_frame(cfg, {3: dict(cam, tx=20)}, [3], geo=geo, k=1e-7)


def test_screen_frame_follows_comp_size():
    import label
    geo = lambda lon, lat: (lon / 100, lat / 100)
    wide = label.build(label.LabelConfig('حمص', 36.7, 34.7, 10, 100, 'F_W', style='screen-flat'), geo, 1.0)
    tall = label.build(label.LabelConfig('حمص', 36.7, 34.7, 10, 100, 'F_T', style='screen-flat', comp_size=(2160, 3840)), geo, 1.0)
    assert 'Width = Input { Value = 3840' in wide and 'Height = Input { Value = 2160' in wide
    assert 'Width = Input { Value = 2160' in tall and 'Height = Input { Value = 3840' in tall
    import pytest
    with pytest.raises(ValueError):
        label.build(label.LabelConfig('حمص', 36.7, 34.7, 10, 100, 'F_B', style='screen-flat', comp_size=(0, 10)), geo, 1.0)


@pytest.mark.parametrize('style', STYLES)
@pytest.mark.parametrize('behaviour', ['on-map', 'level', 'screen'])
def test_pop_is_an_input(style, behaviour):
    slow = build(config(style, behaviour=behaviour, pop=(12, 20)))
    t = 22  # config frame
    assert f'[{t - 1 + 12}] = ' in slow and f'[{t - 1 + 20}] = ' in slow
    with pytest.raises(ValueError):
        build(config(style, behaviour=behaviour, pop=(10, 6)))


def test_screen_flat_pops_like_the_other_markers():
    assert label.STYLES['screen-flat']['pop'] == label.STYLES['leader']['pop'] == (6, 10)


def point(body):
    return tuple(map(float, re.search(r'Center = Input \{ Value = \{ ([^}]+)\}', body)[1].split(',')))


def number(body, key):
    return float(re.search(re.escape(key) + r' = Input \{ Value = ([^,]+)', body)[1])


@pytest.mark.parametrize('mode', BEHAVIOURS)
def test_screen_flat_west_mirrors_east(mode):
    east = node_blocks(build(config('screen-flat', side='e', behaviour=mode)))
    west = node_blocks(build(config('screen-flat', side='w', behaviour=mode)))
    e, w = (nodes['Test_Label_Text'][1] for nodes in (east, west))
    ex, ey = point(e); wx, wy = point(w)
    # Syria dx=+/-(50+bw/2); engine preserves the measured 50.5 px edge.
    assert wx == pytest.approx(1 - ex)
    assert wy == ey
    assert ex == .5 + (.505 + .14) * label.MARKER_FONT
    assert number(e, 'HorizontalLeftCenterRight') == -1
    assert number(w, 'HorizontalLeftCenterRight') == 1
    for suffix in ('Ring', 'Dot'):
        assert east['Test_Label_' + suffix] == west['Test_Label_' + suffix]


@pytest.mark.parametrize('mode', BEHAVIOURS)
def test_screen_flat_north_south_source_centres(mode):
    for side, sign in [('n', 1), ('s', -1)]:
        body = node_blocks(build(config('screen-flat', side=side, behaviour=mode)))['Test_Label_Text'][1]
        x, y = point(body)
        assert x == .5
        # Undo the measured below-anchor compensation to recover box centre in F units.
        box_y = (y - .5) / label.MARKER_FONT * 1600 / 3200 - .095
        assert box_y == pytest.approx(sign * 113 / 100)
    assert label.STYLES['screen-flat']['box_h'] == .94  # source .95; existing measured look retained


@pytest.mark.parametrize('mode', BEHAVIOURS)
@pytest.mark.parametrize('side,sign', [('e', 1), ('w', -1)])
@pytest.mark.parametrize('text', ['دمشق', 'دير الزور', 'مناجم الفوسفات'])
def test_horizontal_leader_source_geometry(mode, side, sign, text):
    nodes = node_blocks(build(config('leader', side=side, behaviour=mode, text=text)))
    line, box, letters = (nodes['Test_Label_' + s][1] for s in ('Leader', 'Box', 'Text'))
    cw, ch = label.MARKER_CANVAS
    F = label.MARKER_FONT * cw
    width = (36.3 * len(text.replace(' ', '')) + 44) / 110 * F
    gap = (1.369 - .95 / 2) * F
    bx = number(box, '["Translate.X"]') * cw
    assert abs(bx) - number(box, 'Width') * cw / 2 == pytest.approx(gap, abs=1e-5)
    assert number(box, 'Width') * cw == pytest.approx(width, abs=1e-5)
    assert number(box, 'Height') * cw == pytest.approx(104.5 / 110 * F)
    assert number(box, 'CornerRadius') == .394
    centre = number(line, '["Translate.X"]') * cw
    length = number(line, 'Width') * cw
    endpoints = sorted([centre - length / 2, centre + length / 2], key=abs)
    assert endpoints == pytest.approx([sign * 26 / 110 * F, sign * gap], abs=1e-5)
    assert number(line, '["Translate.Y"]') == 0
    assert number(line, 'Height') * cw == pytest.approx(.0455 * F)
    x, y = point(letters)
    assert (x - .5) * cw == pytest.approx(bx, abs=1e-5)
    assert (y - .5) * ch == pytest.approx(15 / 110 * F, abs=1e-5)
    assert number(letters, 'Enabled3') == 0
    assert number(letters, 'HorizontalLeftCenterRight') == 0


def test_supported_marker_sides():
    assert label.STYLES['screen-flat']['sides'] == ('e', 'w', 'n', 's')
    assert label.STYLES['leader']['sides'] == ('n', 's', 'e', 'w')
    assert label.STYLES['marker-box']['sides'] == ('n',)


def test_pill_box_centred_on_each_word():
    # values that centred the text in Resolve (skill-tests "Pill Design", 2026-11-29): above/below 36/36 and 50/52 px
    cfg = lambda t: label.LabelConfig(t, 0, 0, 0, 1, 'x')
    assert abs(label.box_offset_y(cfg('أكبر مستورد للنفط'), label.STYLES['pill']) - 0.0473) < 0.001
    assert abs(label.box_offset_y(cfg('نفط'), label.STYLES['pill']) - 0.156) < 0.001
    assert label.STYLES['pill']['pad'] == (0.50, 0.25)
    assert label.box_offset_y(cfg('نفط'), label.STYLES['charcoal']) == label.STYLES['charcoal']['offset'][1]   # others unchanged


def test_tag_letter_size_default_is_e2():
    for st in ('pill', 'charcoal', 'outline'):
        assert label.STYLES[st]['text_deg'] == 3.1
    a = label.build(label.LabelConfig('نفط', 107.5, 31.0, 21, 158, 'A', style='charcoal'), geo, 1e-7)
    b = label.build(label.LabelConfig('نفط', 107.5, 31.0, 21, 158, 'A', style='charcoal', text_deg=3.1), geo, 1e-7)
    assert a == b
    c = label.build(label.LabelConfig('نفط', 107.5, 31.0, 21, 158, 'A', style='leader', ring_color=(1, 0, 0), side='n'), geo, 1e-7)
    d = label.build(label.LabelConfig('نفط', 107.5, 31.0, 21, 158, 'A', style='leader', ring_color=(1, 0, 0), side='n', text_deg=1.235), geo, 1e-7)
    assert c == d   # marker labels keep 1.235


def test_shadow_is_an_option():
    base = dict(text='نفط', lon=107.5, lat=31.0, frame=21, end=158, prefix='S', style='charcoal')
    on = label.build(label.LabelConfig(**base), geo, 1e-7)
    off = label.build(label.LabelConfig(**base, shadow=False), geo, 1e-7)
    assert 'S_Shadow' in on and 'S_Shadow' not in off
    assert 'S_Shadow' in label.build(label.LabelConfig(**{**base, 'style': 'outline', 'color': (1, 0, 0)}, shadow=True), geo, 1e-7)
