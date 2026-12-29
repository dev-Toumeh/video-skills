#!/usr/bin/env python3
"""Map labels: one engine, looks as config.

    from label import tag
    text = tag("أكبر مستورد للنفط", lon=107.5, lat=31.0, frame=22, end=159, prefix="E2_Tag", color=CN_RED)
    # Shadowed tags output 2D: wire with links(cfg), using the same LabelConfig (see LABELS.md).

How it is built (one structure for every style):
- Text+ draws the text AND its box (Element 3 = Border Fill), so the box always fits the text: nothing is measured.
- The Text+ canvas is fixed and wide (CANVAS), so long text is never clipped; on-screen size comes only from
  `text_deg` (letter height in map degrees) through the plane's scale, or `screen_text_px` in screen behaviour.
- On-map behaviour: the label is its own small ImagePlane3D pinned to lon/lat (rolls and zooms with the map), with an
  optional soft shadow on a second plane just under it, a pop on its frame and a slow float until `end`.
- Level behaviour adds camera roll compensation to each plane. Screen behaviour uses a Locator3D and a 2D pop.
- The whole label is one group named `prefix`: connect unshadowed 3D output to the scene; follow `links()` for 2D output.

A new look = a new entry in STYLES, its picture in ../assets/ and its page in ../references/. Nothing else.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path
from dataclasses import dataclass, field, replace

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "resolve-bridge"))
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "resolve-bridge/bridge"))

R = 6378137.0
IVORY = (0.984, 0.969, 0.933)
WHITE = (1.0, 1.0, 1.0)
CHARCOAL = (0.2588235294118, 0.2588235294118, 0.2588235294118)
GREY_BOX = (0.4745, 0.4745, 0.4745)
LIGHT = (0.9216, 0.9216, 0.9216)
CANVAS = (3000, 600)      # Text+ canvas in px: wide enough for ~30 Arabic letters at FONT_SIZE
FONT_SIZE = 0.052         # Text+ Size on CANVAS: 156 px, the same pixel scale as the E2 original (0.13 x 1200)

# ---------------- styles: the only place a look is defined ----------------
# Existing looks are measured at 1:1 in skill-tests; new leader e/w use source geometry (LABELS.md).
# box / text: colours (text None = the caller gives `color`, e.g. the country's colour)
# pad: Text+ ExtendHorizontal3 / ExtendVertical3; round: Round3; offset: box shift (x, y), all in letter-size units
# shadow: None, or blend (strength), blur (px at FONT_SIZE), offset (lon/lat degrees, right/down)
STYLES = {
    # ivory rounded box, text in the caller's colour. Reference: china sv usa / Timeline 1 / E2_Importer_map.png
    # matched 2026-11-29: box 1164x225 vs 1164x224, padding equal, corners within 2 px
    # 2026-11-29 (user): smaller box (was pad (0.81, 0.319)) and the text centred in it (was offset y 0.2096: text sat low)
    # tags (16:9): letters 3.1 map degrees = the live E2 tag, measured 2026-11-29 (user: make it the default)
    'pill': dict(text_deg=3.1, behaviour='on-map', screen_text_px=100 * 3840 / 2160, pop=(8, 12), made_for='16:9 long video: a short statement over a country', box=IVORY, text=None, pad=(0.50, 0.25), round=0.23, offset=(0.0, 0.0), center_ink=True,
                 shadow=dict(blend=0.35, blur=14, offset=(0.12, 0.35))),
    # dark grey square box, white text, no shadow. Reference: china sv usa / china-1 / Fusion Clip 6, group 'title'
    # matched 2026-11-29: box 154x69 = original, padding 6/8/4/6 px = original
    # level: user's choice from the 3D Test example, 2026-11-29
    'charcoal': dict(text_deg=3.1, behaviour='level', screen_text_px=100 * 3840 / 2160, pop=(8, 12), made_for='16:9 long video: country names', box=CHARCOAL, text=WHITE, pad=(-0.287, 0.01), round=0.0, offset=(-0.0122, 0.0239),
                     shadow=dict(blend=0.35, blur=14, offset=(0.12, 0.35))),   # soft shadow like the pill (user, 2026-11-29; china-1 had none)
    # coloured text with an ivory outline, no box. Reference: china sv usa / Timeline 1 / Military_map.png, S2S_Hormuz_Label
    # values copied from the original Text+ (Arial Bold, outline 0.16); size matched at the same letter size
    'outline': dict(text_deg=3.1, behaviour='on-map', screen_text_px=100 * 3840 / 2160, pop=(8, 12), made_for='16:9 long video: places named by the voice', box=None, text=None, font='Arial', outline=dict(color=IVORY, thickness=0.16), shadow=None),

    # ---- marker family: a ring + dot at the real place, the box on one side of it (all sizes in letter-size units) ----
    # anchor: where the box sits relative to the Text+ anchor point (edge_out: box edge beyond a left/right anchor;
    # below: box centre below the anchor); gap: marker centre -> box edge (x, e/w) and -> box centre (y, n/s)
    # grey rounded box beside a yellow ring. Reference: syria-railway / Timeline 2 / Fusion Composition 1, SYR_City_Homs
    # matched 2026-11-29 at 1:1: box 201x94 vs 200x94, padding 15/14/34/15 vs 14/14/34/15
    'screen-flat': dict(behaviour='screen', screen_text_px=100 * 3840 / 2160, made_for='9:16 short: stations and cities on a route', family='marker', box=GREY_BOX, text=LIGHT,
                        pad=(-0.197, 0.07), round=0.18, offset=(0.0, 0.07), box_h=0.94,
                        anchor=dict(edge_out=0.14, below=0.095), gap=dict(x=0.505, y=1.13),
                        ring=dict(diam=0.46, color=(1.0, 0.8, 0.1)), dot=dict(diam=0.28, color=WHITE),
                        leader=None, pop=(6, 10), sides=('e', 'w', 'n', 's')),  # Syria popped in (15, 25); same as the others (user, 2026-11-29)
    # same family, 1.1x, with a thin leader from the ring to the box. Reference: gulf_trains / Timeline 1 / main, SAU_City_Riyadh
    # matched 2026-11-29 at 1:1 (side n); e/w use the builder's explicit box geometry (see LABELS.md)
    'leader': dict(behaviour='level', screen_text_px=100 * 3840 / 2160, made_for='9:16 short: stations and cities on a route', family='marker', box=GREY_BOX, text=LIGHT,
                   pad=(-0.17, 0.077), round=0.18, offset=(0.0, 0.036), box_h=0.95,
                   anchor=dict(edge_out=None, below=0.127), gap=dict(x=1.369 - 0.95 / 2, y=1.369),
                   ring=dict(diam=0.418, color=None), dot=dict(diam=0.2545, color=WHITE),
                   leader=dict(thickness=0.0455, start=0.236, color=GREY_BOX), pop=(6, 10), sides=('n', 's', 'e', 'w')),
    # wide square grey box above a plain dot. Reference: skills/map-elements/references/labels/assets/city_label.setting (MacroTool1, «دمشق»)
    # matched 2026-11-29 at 1:1: box 344x125 vs 345x125, padding 61/60/9/22 vs 59/63/10/21 (original text 2 px off-centre)
    # the original dot is black, keyed to turn white at its frames 765-781: black by default; change it with dot_color or the "Dot Color" picker
    # level: user's choice from the 3D Test example, 2026-11-29
    'marker-box': dict(behaviour='level', screen_text_px=100 * 3840 / 2160, made_for='16:9 long video: cities, with extra info', family='marker', box=GREY_BOX, text=LIGHT,
                       pad=(0.102, 0.064), round=0.0, offset=(0.0, 0.0), box_h=0.927,
                       anchor=dict(edge_out=None, below=0.163), gap=dict(x=None, y=1.031),
                       ring=None, dot=dict(diam=0.512, color=(0.0, 0.0, 0.0)),
                       leader=None, pop=(6, 10), sides=('n',)),
}
MARKER_CANVAS = (3200, 1600)   # marker family canvas; the marker sits at its centre
MARKER_FONT = 0.05             # Text+ Size on MARKER_CANVAS (160 px letters)


@dataclass
class LabelConfig:
    text: str
    lon: float
    lat: float
    frame: int                      # comp frame the label starts to pop (a few frames before its word)
    end: int                        # last comp frame of the clip
    prefix: str                     # group name and prefix of every node inside, e.g. "E2_Tag"
    style: str = 'pill'
    color: tuple | None = None      # text colour when the style leaves it to the caller
    text_deg: float | None = None   # letter size in map degrees; None = the style's default (STYLES text_deg, else 1.235)
    z: float = 0.0076               # labels are the top layer (labels-planes-keys Z order)
    behaviour: str | None = None    # None = style default; 'on-map' | 'level' | 'screen'
    camera: str = 'Map_3D_Camera'
    screen_text_px: float | None = None  # letter height at 3840-wide output; None = style default
    shadow: bool | None = None      # tags: None = style default, True = soft shadow (the pill's), False = none
    pop: tuple | None = None        # (frames to the peak, frames to settled) from frame-1; None = style default
    drop: bool = False              # 3D labels: drop-in effect instead of the pop (waits under the map until frame)
    dot_color: tuple | None = None  # marker family: dot colour (None = style default); also a "Dot Color" picker on the group
    comp_size: tuple = (3840, 2160) # 2D output size (screen or shadowed 3D); must match the comp
    font: str = 'Damascus'
    side: str = 'e'                 # marker family: which side of the marker the box sits on
    ring_color: tuple | None = None # marker family: ring colour (the route's colour)
    pos: tuple = (0, 0)             # where the group sits in the flow
    extra: dict = field(default_factory=dict)


# ---------------- .setting writers ----------------
def num(v): return f'{v:.9g}'
def lua(s): return json.dumps(s, ensure_ascii=False)
def val(v): return f'Input {{ Value = {v}, }}'
def anim(src): return f'Input {{ SourceOp = "{src}", Source = "Value", }}'
def expr(e, v=0): return f'Input {{ Value = {v}, Expression = "{e}", }}'
def link(src, out='Output'): return f'Input {{ SourceOp = "{src}", Source = "{out}", }}'
def pt(x, y): return f'Input {{ Value = {{ {num(x)}, {num(y)} }}, }}'


def node(name, kind, inputs, pos):
    body = ', '.join(f'{k} = {v}' for k, v in inputs.items())
    return f'{name} = {kind} {{ NameSet = true, Inputs = {{ {body} }}, ViewInfo = OperatorInfo {{ Pos = {{ {pos[0]}, {pos[1]} }} }}, }},'


def spline(name, keys):
    ks = sorted(keys); parts = []
    for i, (fr, v) in enumerate(ks):
        h = []
        if i > 0: pf = ks[i - 1][0]; h.append(f'LH = {{ {num(fr - (fr - pf) / 3)}, {num(v)} }}')
        if i < len(ks) - 1: nf = ks[i + 1][0]; h.append(f'RH = {{ {num(fr + (nf - fr) / 3)}, {num(v)} }}')
        parts.append(f'[{fr}] = {{ {num(v)}, ' + ', '.join(h) + ' }')
    return (f'{name} = BezierSpline {{ SplineColor = {{ Red = 230, Green = 150, Blue = 50 }}, NameSet = true, '
            f'KeyFrames = {{ ' + ', '.join(parts) + ' } },')


HIDE_Z = -1      # parked under the map (the map plate covers it), waiting for its frame
DROP = 1.6       # the drop-in effect falls from layer Z + DROP ...
FALL = 10        # ... over this many frames


def z_keys(plane, z, frame):
    """Drop-in effect (an option, one way to show an element; fades and pops stay normal entrances): the plane waits
    parked under the map until `frame`, then falls from z + DROP to z over FALL frames.
    Name = what Fusion calls it on paste (<plane>ZOffset)."""
    return spline(f'{plane}ZOffset', [(frame - 1, HIDE_Z), (frame, z + DROP), (frame + FALL, z)])


def width_units(deg, k):
    return math.radians(deg) * R * k


# ---------------- engine ----------------
# Box centring on the letters (pill). Text+ centres its box on the text line, but Arabic words sit differently on it
# (ر و hang below the line, نفط doesn't), so the box is moved to each word's own ink centre, measured with the same font.
# Calibrated in skill-tests "Pill Design" 2026-11-29: offset 0 puts the box centre 1.3 canvas px below the line middle;
# 1 offset unit moves it 207 canvas px up. Font measurement matched the render within 1.2 px.
INK_FONTS = {'Damascus': ('/System/Library/Fonts/Supplemental/Damascus.ttc', 6),   # Bold face
             'Arial': ('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 0)}
BOX_CENTRE_AT_0, PX_PER_OFFSET = 1.3, 207.0


def ink_centre(text, font):
    """Vertical centre of the letters' ink, in canvas px below the middle of the text line (Text+ Size FONT_SIZE)."""
    if font not in INK_FONTS:
        raise ValueError(f"box centring needs the font file for '{font}': add it to INK_FONTS")
    from PIL import Image, ImageDraw, ImageFont, features
    if not features.check('raqm'):
        raise RuntimeError("Arabic box centring needs Pillow with RAQM: run with /opt/homebrew/bin/python3 or resolve-bridge/.venv")
    path, index = INK_FONTS[font]
    f = ImageFont.truetype(path, round(FONT_SIZE * CANVAS[0]), index=index, layout_engine=ImageFont.Layout.RAQM)
    if not text.strip():
        return 0.0
    _, top, _, bottom = ImageDraw.Draw(Image.new('L', (1, 1))).multiline_textbbox(
        (0, 0), text.strip('\n'), font=f, anchor='mm', direction='rtl', align='center')   # one line or several
    return (top + bottom) / 2


def box_offset_y(cfg: LabelConfig, st: dict):
    """The style's fixed box offset, or (center_ink styles) the offset that puts this text in the middle of its box."""
    if not st.get('center_ink'):
        return st['offset'][1]
    return (BOX_CENTRE_AT_0 - ink_centre(cfg.text, st.get('font', cfg.font))) / PX_PER_OFFSET


def text_node(cfg: LabelConfig, st: dict, name: str, end: int, pos):
    color = cfg.color or st['text']
    if color is None:
        raise ValueError(f"style '{cfg.style}' takes its text colour from the caller: pass color=(r, g, b)")
    w, h = CANVAS
    ins = {'Width': val(w), 'Height': val(h), 'UseFrameFormatSettings': val(0), 'GlobalOut': val(end),
           'Center': pt(0.5, 0.5), 'StyledText': val(lua(cfg.text)), 'Font': val(lua(st.get('font', cfg.font))),
           'Style': val(lua('Bold')), 'Size': val(FONT_SIZE), 'VerticalJustificationNew': val(3),
           'HorizontalJustificationNew': val(3), 'Red1': val(color[0]), 'Green1': val(color[1]), 'Blue1': val(color[2])}
    ol = st.get('outline')
    if ol:   # Element 2 = outline around the letters (Text+ default shape for element 2)
        ins.update({'Enabled2': val(1), 'Thickness2': val(ol['thickness']),
                    'Red2': val(ol['color'][0]), 'Green2': val(ol['color'][1]), 'Blue2': val(ol['color'][2])})
    if st.get('box') is not None:   # Element 3 = the box (Border Fill, one per line, fitted to the text)
        ins.update({'Enabled3': val(1), 'ElementShape3': val(2), 'Level3': val(1), 'Softness3': val(0),
                    'SoftnessX3': val(0), 'SoftnessY3': val(0),   # Text+ blurs the box edge by 5 px by default
                    'Offset3': pt(st['offset'][0] * FONT_SIZE, box_offset_y(cfg, st) * FONT_SIZE),
                    'Red3': val(st['box'][0]), 'Green3': val(st['box'][1]), 'Blue3': val(st['box'][2]),
                    'Alpha3': val(1), 'Opacity3': val(1), 'ExtendHorizontal3': val(st['pad'][0]),
                    'ExtendVertical3': val(st['pad'][1]), 'Round3': val(st['round'])})
    return node(name, 'TextPlus', ins, pos)


def plane_node(name, mat, x, y_input, z, scale_src, pos, camera=None, drop=None):
    """An image plane at `z`; with `drop` (a frame) it waits under the map and drops in on that frame."""
    s = anim(scale_src)
    ins = {
        '["Transform3DOp.Translate.X"]': val(num(x)), '["Transform3DOp.Translate.Y"]': y_input,
        '["Transform3DOp.Translate.Z"]': anim(f'{name}ZOffset') if drop is not None else val(num(z)), '["Transform3DOp.Scale.X"]': s, '["Transform3DOp.Scale.Y"]': s,
        '["Transform3DOp.Scale.Z"]': s, 'MaterialInput': link(mat), '["MtlStdInputs.UseTwoSidedLighting"]': val(1)}
    if camera is not None:
        ins['["Transform3DOp.Rotate.Z"]'] = expr(f'{camera}.Transform3DOp.Rotate.Z')
    plane = node(name, 'ImagePlane3D', ins, pos)
    return plane if drop is None else z_keys(name, z, drop) + '\n\t\t\t' + plane


SOFT_SHADOW = dict(blend=0.35, blur=14, offset=(0.12, 0.35))   # the pill's shadow (E2 original)


def shadow_of(cfg: LabelConfig, st: dict):
    """The shadow to draw: the style's, unless the caller turned it on (True) or off (False)."""
    if cfg.shadow is None:
        return st.get('shadow')
    return (st.get('shadow') or SOFT_SHADOW) if cfg.shadow else None


def pop_frames(cfg: LabelConfig):
    """How fast the label pops in: (frames to the peak, frames to settled), counted from frame - 1."""
    a, b = cfg.pop if cfg.pop is not None else STYLES[cfg.style]['pop']
    if not (isinstance(a, int) and isinstance(b, int) and 0 < a < b):
        raise ValueError(f'pop must be two whole frame counts, peak before settled, e.g. (6, 10); got {cfg.pop}')
    return a, b


def dot_inputs(cfg: LabelConfig) -> str:
    """Marker family: the dot colour as one colour picker ("Dot Color") in the group's Inspector, so it can be
    changed in Fusion without code (user, 2026-11-29). Empty for styles without a marker."""
    if STYLES[cfg.style].get('family') != 'marker':
        return ''
    p = cfg.prefix
    rows = [f'Dot{c} = InstanceInput {{ SourceOp = "{p}_Dot", Source = "{c}", '
            + ('Name = "Dot Color", ' if c == 'Red' else '') + 'ControlGroup = 1, }, ' for c in ('Red', 'Green', 'Blue')]
    return ''.join(rows)


def on_its_place(cfg: LabelConfig, x, y):
    """A label plane floats cfg.z above the map, so it slid off its place with the camera (parallax: 6 px at a
    24-degree view, 12 px at 2x zoom, measured in the 3D test environment 2026-11-29). Shift the whole group onto the
    line from the camera through the place: (camera - place) * z / camera height. Exact for any pan, zoom or roll."""
    c = cfg.camera
    return {f'["Transform3DOp.Translate.{a}"]': expr(f'({c}.Transform3DOp.Translate.{a} - ({num(v)})) * {num(cfg.z)} / {c}.Transform3DOp.Translate.Z')
            for a, v in (('X', x), ('Y', y))}


def build_on_map(cfg: LabelConfig, geo, k):
    st = STYLES[cfg.style]
    p, t, end = cfg.prefix, cfg.frame, cfg.end
    out_end = end + 40
    W = []
    W.append(text_node(cfg, st, f'{p}_Text', out_end, (0, -110)))
    # plane scale: letter height text_deg -> canvas world width = letter / FONT_SIZE; a plane is sized by px against 3840
    canvas_w = width_units(cfg.text_deg, k) / FONT_SIZE
    scale = canvas_w * 3840 / CANVAS[0]
    x, y = geo(cfg.lon, cfg.lat)
    a, b = pop_frames(cfg)
    if cfg.drop:   # the drop is the entrance: no pop on top of it
        W.append(spline(f'{p}_Scale', [(t - 1, scale), (end + 30, scale * 1.06)]))
    else:
        W.append(spline(f'{p}_Scale', [(t - 1, 0), (t - 1 + a, scale * 1.03), (t - 1 + b, scale), (end + 30, scale * 1.06)]))
    W.append(spline(f'{p}_Y', [(t, y - width_units(0.6, k)), (t - 1 + b, y), (end + 30, y + width_units(0.5, k))]))
    planes = []
    sh = shadow_of(cfg, st)
    if sh:
        W.append(node(f'{p}_ShBlack', 'BrightnessContrast', {'Input': link(f'{p}_Text'), 'Gain': val(0)}, (110, -110)))
        W.append(node(f'{p}_ShBlur', 'Blur', {'Input': link(f'{p}_ShBlack'), 'XBlurSize': val(sh['blur'])}, (220, -110)))
        W.append(node(f'{p}_ShEmpty', 'Background', {'Width': val(CANVAS[0]), 'Height': val(CANVAS[1]),
                      'UseFrameFormatSettings': val(0), 'GlobalOut': val(out_end), 'TopLeftAlpha': val(0)}, (330, -165)))
        W.append(node(f'{p}_ShFade', 'Merge', {'Background': link(f'{p}_ShEmpty'), 'Foreground': link(f'{p}_ShBlur'),
                      'Blend': val(sh['blend'])}, (330, -110)))
        dx, dy = width_units(sh['offset'][0], k), -width_units(sh['offset'][1], k)
        W.append(plane_node(f'{p}_Shadow', f'{p}_ShFade', x + dx, expr(f'{p}_Plane.Transform3DOp.Translate.Y{dy:+.6f}', y),
                            cfg.z - 0.0001, f'{p}_Scale', (330, 0), camera=level_camera(cfg), drop=t if cfg.drop else None))
        planes.append(f'{p}_Shadow')
    W.append(plane_node(p + '_Plane', f'{p}_Text', x, anim(f'{p}_Y'), cfg.z, f'{p}_Scale', (110, 0), camera=level_camera(cfg), drop=t if cfg.drop else None))
    planes.append(p + '_Plane')
    W.append(node(f'{p}_Merge3D', 'Merge3D', {**{f'SceneInput{i + 1}': link(n) for i, n in enumerate(planes)},
                                              **on_its_place(cfg, x, y)}, (440, 0)))
    output = f'{p}_Merge3D'
    inputs = ''
    if sh:
        fw, fh = comp_size(cfg)
        # Keep the camera outside the parallax transform on _Merge3D: only the label moves.
        # SceneInput2 is supplied through the group's Camera input after paste.
        W.append(node(f'{p}_Scene', 'Merge3D', {'SceneInput1': link(output)}, (550, 0)))
        # OpenGL, as on the map; explicit frame dimensions prevent a texture-sized output.
        # Leave map-renderer transparency/depth settings untouched: this image is merged in 2D.
        W.append(node(f'{p}_Renderer', 'Renderer3D', {'SceneInput': link(f'{p}_Scene'),
                      'RendererType': val('FuID { "RendererOpenGL" }'), 'Width': val(fw), 'Height': val(fh),
                      'UseFrameFormatSettings': val(0)}, (660, 0)))
        inputs = f'Inputs = ordered() {{ Camera = InstanceInput {{ SourceOp = "{p}_Scene", Source = "SceneInput2", }}, }}, '
        output = f'{p}_Renderer'
    grp = (f'{p} = GroupOperator {{ NameSet = true, {inputs}Outputs = {{ Output1 = InstanceOutput {{ SourceOp = "{output}", Source = "Output", }}, }}, '
           f'ViewInfo = GroupInfo {{ Pos = {{ {cfg.pos[0]}, {cfg.pos[1]} }}, Flags = {{ Expanded = false, }} }}, '
           'Tools = ordered() {\n\t\t\t' + '\n\t\t\t'.join(W) + '\n\t\t} },')
    import layout
    return layout.group_text('{\n\tTools = ordered() {\n\t\t' + grp + '\n\t}\n}\n', p)


# ---------------- marker family (ring + dot at the place, box beside it) ----------------
def shape(name, kind, ins, pos):
    return node(name, kind, ins, pos)


def marker_image(cfg: LabelConfig):
    st = STYLES[cfg.style]; p, t, end = cfg.prefix, cfg.frame, cfg.end
    if cfg.side not in st['sides']:
        raise ValueError(f"style '{cfg.style}' is measured for sides {st['sides']}, not '{cfg.side}'")
    CW, CH = MARKER_CANVAS; F = MARKER_FONT * CW; out_end = end + 40
    def u(px): return px / CW                       # shape units: fraction of the canvas width (both axes)
    ring = st.get('ring')
    ring_c = (cfg.ring_color or ring['color']) if ring else None
    if ring and ring_c is None:
        raise ValueError(f"style '{cfg.style}' takes its ring colour from the route: pass ring_color=(r, g, b)")
    gx, gy, below = st['gap']['x'], st['gap']['y'], st['anchor']['below']
    side = cfg.side
    source_box = cfg.style == 'leader' and side in ('e', 'w')
    if source_box:
        # Gulf builder: width=(.0363*N+.044)*1000, F=110; box-centred text.
        # No measured left/right Text+ Border Fill anchor exists: retain the source sRectangle.
        bw = (36.3 * len(cfg.text.replace(' ', '')) + 44) / 110 * F
        sign = 1 if side == 'e' else -1
        bx = sign * (gx * F + bw / 2)
        ax, ay, hj = bx, 15 / 110 * F, 0  # (.50375-(.5-.01275/.6))*600 = 15 px
        box_edge = (sign * gx * F, 0)
    elif side in ('e', 'w'):
        sign = 1 if side == 'e' else -1
        ax, ay, hj = sign * (gx + st['anchor']['edge_out']) * F, below * F, -sign
        box_edge = (sign * gx * F, 0)                # where the leader would meet the box
    else:
        sign = 1 if side == 'n' else -1
        ax, ay, hj = 0, (sign * gy + below) * F, 0
        box_edge = (0, sign * (gy - st['box_h'] / 2) * F)
    W = []
    W.append(node(f'{p}_Text', 'TextPlus', {
        'Width': val(CW), 'Height': val(CH), 'UseFrameFormatSettings': val(0), 'GlobalOut': val(out_end),
        'Center': pt(0.5 + ax / CW, 0.5 + ay / CH), 'HorizontalLeftCenterRight': val(hj),
        'StyledText': val(lua(cfg.text)), 'Font': val(lua(cfg.font)), 'Style': val(lua('Bold')), 'Size': val(MARKER_FONT),
        'VerticalJustificationNew': val(3), 'HorizontalJustificationNew': val(3),
        'Red1': val(st['text'][0]), 'Green1': val(st['text'][1]), 'Blue1': val(st['text'][2]),
        'Enabled3': val(1), 'ElementShape3': val(2), 'Level3': val(1), 'Softness3': val(0), 'SoftnessX3': val(0), 'SoftnessY3': val(0),
        'Offset3': pt(st['offset'][0] * MARKER_FONT, st['offset'][1] * MARKER_FONT),
        'Red3': val(st['box'][0]), 'Green3': val(st['box'][1]), 'Blue3': val(st['box'][2]), 'Alpha3': val(1), 'Opacity3': val(1),
        'ExtendHorizontal3': val(st['pad'][0]), 'ExtendVertical3': val(st['pad'][1]), 'Round3': val(st['round'])}, (0, -165)))
    shapes = []
    if source_box:
        # Disable the automatic backing only for the new horizontal sides.
        W[0] = W[0].replace('Enabled3 = ' + val(1), 'Enabled3 = ' + val(0))
        W.append(shape(f'{p}_Box', 'sRectangle', {'["Translate.X"]': val(num(u(bx))),
                 'Width': val(num(u(bw))), 'Height': val(num(u(st['box_h'] * F))),
                 'CornerRadius': val(0.394), 'Red': val(st['box'][0]), 'Green': val(st['box'][1]),
                 'Blue': val(st['box'][2])}, (0, -275)))
    ld = st.get('leader')
    if ld:
        x0, y0 = 0.0, 0.0; x1, y1 = box_edge; L = math.hypot(x1, y1)
        start = 26 / 110 if source_box else ld['start']  # retain measured n/s rounding
        sx, sy = x1 * start * F / L, y1 * start * F / L
        cx, cy = (sx + x1) / 2, (sy + y1) / 2; ln = math.hypot(x1 - sx, y1 - sy)
        wd, ht = (ln, ld['thickness'] * F) if side in ('e', 'w') else (ld['thickness'] * F, ln)
        W.append(shape(f'{p}_Leader', 'sRectangle', {'["Translate.X"]': val(num(u(cx))), '["Translate.Y"]': val(num(u(cy))),
                 'Width': val(num(u(wd))), 'Height': val(num(u(ht))), 'Red': val(ld['color'][0]), 'Green': val(ld['color'][1]),
                 'Blue': val(ld['color'][2])}, (110, -275))); shapes.append(f'{p}_Leader')
    if source_box:
        shapes.append(f'{p}_Box')  # source order: leader behind box
    if ring:
        rd = ring['diam'] * F
        W.append(shape(f'{p}_Ring', 'sEllipse', {'Width': val(num(u(rd))), 'Height': val(num(u(rd))), 'Red': val(ring_c[0]),
                 'Green': val(ring_c[1]), 'Blue': val(ring_c[2])}, (220, -275))); shapes.append(f'{p}_Ring')
    dd = st['dot']['diam'] * F
    dc = cfg.dot_color or cfg.extra.get('dot_color') or st['dot']['color']
    W.append(shape(f'{p}_Dot', 'sEllipse', {'Width': val(num(u(dd))), 'Height': val(num(u(dd))), 'Red': val(dc[0]),
             'Green': val(dc[1]), 'Blue': val(dc[2])}, (330, -275))); shapes.append(f'{p}_Dot')
    W.append(node(f'{p}_Shapes', 'sMerge', {f'Input{i + 1}': link(n) for i, n in enumerate(shapes)}, (220, -220)))
    W.append(node(f'{p}_Render', 'sRender', {'Width': val(CW), 'Height': val(CH), 'UseFrameFormatSettings': val(0),
             'GlobalOut': val(out_end), 'Input': link(f'{p}_Shapes')}, (220, -165)))
    W.append(node(f'{p}_Label', 'Merge', {'Background': link(f'{p}_Render'), 'Foreground': link(f'{p}_Text')}, (220, -110)))
    return W


def build_marker_on_map(cfg: LabelConfig, geo, k):
    st = STYLES[cfg.style]; p, t, end = cfg.prefix, cfg.frame, cfg.end
    F = MARKER_FONT * MARKER_CANVAS[0]
    W = marker_image(cfg)
    # The ring and dot have no Translate inputs: shape origin = canvas centre = plane centre.
    # Rotating this plane around its centre leaves the marker at the same map position.
    scale = width_units(cfg.text_deg, k) * 3840 / F   # plane sized by px against 3840; F px of letters = text_deg
    a, b = pop_frames(cfg)
    if cfg.drop:   # the drop is the entrance: no pop on top of it
        W.append(spline(f'{p}_Scale', [(t - 1, scale), (end + 30, scale)]))
    else:
        W.append(spline(f'{p}_Scale', [(t - 1, 0), (t - 1 + a, scale * 1.15), (t - 1 + b, scale)]))
    x, y = geo(cfg.lon, cfg.lat)
    W.append(plane_node(f'{p}_Plane', f'{p}_Label', x, val(num(y)), cfg.z, f'{p}_Scale', (220, 0), camera=level_camera(cfg), drop=t if cfg.drop else None))
    W.append(node(f'{p}_Merge3D', 'Merge3D', {'SceneInput1': link(f'{p}_Plane'), **on_its_place(cfg, x, y)}, (330, 0)))
    grp = (f'{p} = GroupOperator {{ NameSet = true, Inputs = ordered() {{ {dot_inputs(cfg)}}}, Outputs = {{ Output1 = InstanceOutput {{ SourceOp = "{p}_Merge3D", Source = "Output", }}, }}, '
           f'ViewInfo = GroupInfo {{ Pos = {{ {cfg.pos[0]}, {cfg.pos[1]} }}, Flags = {{ Expanded = false, }} }}, '
           'Tools = ordered() {\n\t\t\t' + '\n\t\t\t'.join(W) + '\n\t\t} },')
    import layout
    return layout.group_text('{\n\tTools = ordered() {\n\t\t' + grp + '\n\t}\n}\n', p)


BEHAVIOURS = ('on-map', 'level', 'screen')


def behaviour(cfg: LabelConfig) -> str:
    if cfg.style not in STYLES:
        raise ValueError(f"unknown style '{cfg.style}'; styles: {', '.join(STYLES)}")
    if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', cfg.prefix):
        raise ValueError(f"prefix '{cfg.prefix}' must be an ASCII tool name (letters, digits, _, no leading digit)")
    result = STYLES[cfg.style]['behaviour'] if cfg.behaviour is None else cfg.behaviour
    if result not in BEHAVIOURS:
        raise ValueError(f"unknown behaviour '{result}'; allowed values: {', '.join(BEHAVIOURS)}")
    return result


def level_camera(cfg):
    return cfg.camera if behaviour(cfg) == 'level' else None


def comp_size(cfg):
    if not (len(cfg.comp_size) == 2 and all(isinstance(v, int) and v > 0 for v in cfg.comp_size)):
        raise ValueError('comp_size must be (width, height) in whole pixels, the comp size')
    return cfg.comp_size


def build_screen(cfg: LabelConfig, geo):
    st = STYLES[cfg.style]; p, t = cfg.prefix, cfg.frame
    marker = st.get('family') == 'marker'
    W = marker_image(cfg) if marker else [text_node(cfg, st, f'{p}_Text', cfg.end + 40, (0, -110))]
    image = f'{p}_Label' if marker else f'{p}_Text'
    cw, ch = MARKER_CANVAS if marker else CANVAS
    letter = MARKER_FONT * cw if marker else FONT_SIZE * cw
    sh = shadow_of(cfg, st)
    if sh:
        W.append(node(f'{p}_ShBlack', 'BrightnessContrast', {'Input': link(image), 'Gain': val(0)}, (110, -110)))
        W.append(node(f'{p}_ShBlur', 'Blur', {'Input': link(f'{p}_ShBlack'), 'XBlurSize': val(sh['blur'])}, (220, -110)))
        W.append(node(f'{p}_ShEmpty', 'Background', {'Width': val(cw), 'Height': val(ch),
                      'UseFrameFormatSettings': val(0), 'GlobalOut': val(cfg.end + 40), 'TopLeftAlpha': val(0)}, (330, -165)))
        # Preserve the measured shadow offset/letter-height ratio, converting degrees to canvas pixels.
        dx, dy = (v / cfg.text_deg * letter for v in sh['offset'])
        W.append(node(f'{p}_ShFade', 'Merge', {'Background': link(f'{p}_ShEmpty'), 'Foreground': link(f'{p}_ShBlur'),
                      'Blend': val(sh['blend']), 'Center': pt(0.5 + dx / cw, 0.5 - dy / ch)}, (330, -110)))
        W.append(node(f'{p}_Label', 'Merge', {'Background': link(f'{p}_ShFade'), 'Foreground': link(image)}, (440, -110)))
        image = f'{p}_Label'
    # Syria: F=100 on CW=1000, PopSize settles at 1, output width=2160.
    # 3840-wide reference letter height = 100 * 3840 / 2160 pixels (all styles' screen default).
    # Scale the unchanged label canvas to that pixel height, then place it on the Locator's frame.
    pixels = st['screen_text_px'] if cfg.screen_text_px is None else cfg.screen_text_px
    if not math.isfinite(pixels) or pixels <= 0:
        raise ValueError('screen_text_px must be a positive finite letter height')
    fw, fh = comp_size(cfg)   # Locator Position is a fraction of this frame
    W.append(node(f'{p}_Frame', 'Background', {'Width': val(fw), 'Height': val(fh),
                  'UseFrameFormatSettings': val(0), 'GlobalOut': val(cfg.end + 40), 'TopLeftAlpha': val(0)}, (440, -220)))
    W.append(node(f'{p}_Canvas', 'Merge', {'Background': link(f'{p}_Frame'), 'Foreground': link(image),
                  'Size': val(num(pixels * fw / 3840 / letter))}, (550, -110)))
    x, y = geo(cfg.lon, cfg.lat)
    # Z 0, not the Syria 0.002: on the map plane itself, so the marker lands on its place (0.002 = 3 px off at 2x zoom).
    W.append(node(f'{p}_Locator', 'Locator3D', {
        '["Transform3DOp.Translate.X"]': val(num(x)), '["Transform3DOp.Translate.Y"]': val(num(y)),
        '["Transform3DOp.Translate.Z"]': val(0), 'Width': val(fw), 'Height': val(fh),
        'UseFrameFormatSettings': val(0)}, (550, -220)))
    a, b = pop_frames(cfg)
    W.append(spline(f'{p}_PopSize', [(t - 1, 0), (t - 1 + a, 1.15 if marker else 1.03), (t - 1 + b, 1)]))
    W.append(node(f'{p}_Pop', 'Transform', {'Input': link(f'{p}_Canvas'), 'Size': anim(f'{p}_PopSize'),
                  'Center': link(f'{p}_Locator', 'Position')}, (660, -110)))
    grp = (f'{p} = GroupOperator {{ NameSet = true, Inputs = ordered() {{ SceneInput = InstanceInput {{ SourceOp = "{p}_Locator", Source = "SceneInput", }}, {dot_inputs(cfg)}}}, '
           f'Outputs = {{ Output1 = InstanceOutput {{ SourceOp = "{p}_Pop", Source = "Output", }}, }}, '
           f'ViewInfo = GroupInfo {{ Pos = {{ {cfg.pos[0]}, {cfg.pos[1]} }}, Flags = {{ Expanded = false, }} }}, '
           'Tools = ordered() {\n\t\t\t' + '\n\t\t\t'.join(W) + '\n\t\t} },')
    import layout
    return layout.group_text('{\n\tTools = ordered() {\n\t\t' + grp + '\n\t}\n}\n', p)


def links(cfg: LabelConfig) -> list[tuple[str, str]]:
    """Caller wiring after paste. Renderer3D and Merge are caller-owned tool-name placeholders.

    Create/reuse a 2D Merge after the renderer, replace those two placeholders with its actual
    tool names, connect the pairs (destination input, source output), and route Merge downstream.
    The camera input is deliberately left unconnected in the portable group.
    Unshadowed 3D labels return no pairs: connect their output to the map's scene.
    """
    mode = behaviour(cfg)
    if mode == 'screen':
        camera_input = 'SceneInput'
    elif STYLES[cfg.style].get('family') != 'marker' and shadow_of(cfg, STYLES[cfg.style]):
        camera_input = 'Camera'
    else:
        return []
    return [(f'{cfg.prefix}.{camera_input}', f'{cfg.camera}.Output'),
            ('Merge.Background', 'Renderer3D.Output'), ('Merge.Foreground', f'{cfg.prefix}.Output')]


def screen_links(cfg: LabelConfig) -> list[tuple[str, str]]:
    """Backward-compatible name for links(), including shadowed 3D labels."""
    return links(cfg)


def build(cfg: LabelConfig, geo=None, k=None) -> str:
    """Engine: returns the .setting text of one label group; see links for 2D wiring."""
    mode = behaviour(cfg)
    if cfg.text_deg is None:
        cfg = replace(cfg, text_deg=STYLES[cfg.style].get('text_deg', 1.235))
    if geo is None:
        from kit.map_geo import geo, K as k
    if mode == 'screen':
        return build_screen(cfg, geo)
    if STYLES[cfg.style].get('family') == 'marker':
        return build_marker_on_map(cfg, geo, k)
    return build_on_map(cfg, geo, k)


def in_frame(cam, lon, lat, geo, k, margin_deg=0.0):
    """cam = {'tx','ty','w','roll'} at one frame; True if lon/lat is inside the 16:9 frame minus a margin."""
    x, y = geo(lon, lat); dx, dy = x - cam['tx'], y - cam['ty']
    rr = math.radians(-cam['roll'])
    rx = dx * math.cos(rr) - dy * math.sin(rr); ry = dx * math.sin(rr) + dy * math.cos(rr)
    m = width_units(margin_deg, k)
    return abs(rx) < cam['w'] / 2 - m and abs(ry) < cam['w'] * 9 / 32 - m


def check_in_frame(cfg: LabelConfig, cams: dict, frames, geo=None, k=None, margin_deg=2.0):
    """Raise if the label's lon/lat leaves the frame on any of `frames` (cams: frame -> cam dict)."""
    if geo is None:
        from kit.map_geo import geo, K as k
    bad = [f for f in frames if f in cams and not in_frame(cams[f], cfg.lon, cfg.lat, geo, k, margin_deg)]
    if bad:
        raise ValueError(f"label '{cfg.prefix}' is out of frame on comp frames {bad[0]}..{bad[-1]} ({len(bad)} frames)")


# ---------------- wrappers ----------------
def city_label(text, lon, lat, frame, end, prefix, style='screen-flat', side='e', ring_color=None, **kw) -> str:
    """A city or station: ring + dot at the exact place, the name in a box on one side (marker family styles)."""
    return build(LabelConfig(text=text, lon=lon, lat=lat, frame=frame, end=end, prefix=prefix, style=style,
                             side=side, ring_color=ring_color, **kw))


def tag(text, lon, lat, frame, end, prefix, style='pill', color=None, **kw) -> str:
    """A short statement over a country or place ("أكبر مستورد للنفط"), popping on its word."""
    return build(LabelConfig(text=text, lon=lon, lat=lat, frame=frame, end=end, prefix=prefix, style=style,
                             color=color, **kw))


if __name__ == '__main__':
    print(tag('أكبر مستورد للنفط', 107.5, 31.0, 22, 159, 'Demo_Tag', color=(0.843, 0.149, 0.180))[:400])
