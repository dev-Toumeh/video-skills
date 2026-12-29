#!/usr/bin/env python3
"""Country number: a statistic inside a country (a big number and a small word, «722 الفاً») that rolls up into
place through a window and stays on the map.

    from country_number import country_number
    text = country_number("18%", "من سكان العالم", lon=105.0, lat=33.0, frame=56, end=242, prefix="S1_Pop")

How it is built (copied node for node from the original, see ../COUNTRY-NUMBER.md):
- StyledTextCLS sets the word smaller than the number; Text+ draws both, masked by a RectangleMask (the window);
  a 2-point vertical PolyPath drives Text+ CharacterOffset, so the text rolls up from below the window and stops.
- A Shadow node gives the soft black drop shadow (same node and values as the original).
- The 2D result is the material of one ImagePlane3D pinned to lon/lat, inside a small Merge3D that removes parallax
  (label.on_its_place), so it zooms and rolls with the map.
All 2D values are in the original's normalised units, so the look does not depend on the canvas resolution.

A new look = a new entry in STYLES, its picture in ../assets/ and its page in ../references/. Nothing else.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "map-elements/references/labels/scripts"))
import label as L   # shared .setting writers and the on-map plane helpers

# ---------------- styles: the only place a look is defined ----------------
# Values copied from the original's nodes (normalised to its 16:9 canvas). The window is re-centred on the canvas;
# text centre and mask centre move together, so nothing changes in the look.
STYLES = {
    # white Tahoma Bold number, word at 0.3x, soft black shadow to the left, rolls up 14 frames.
    # Reference: syria_v3.0 / Timeline 1 / world-map-white-blue.png (V2), group lebanon_gr (Text2, Rectangle2,
    # Path7, Shadow6, CharacterLevelStyling3), saved in ../assets/original_lebanon_gr.setting
    'white': dict(
        made_for='16:9 long video: a statistic inside a country, after its photo',
        font='Tahoma', style='Bold', color=(1.0, 1.0, 1.0),
        number_size=0.08, word_size=0.024,
        text_center=(0.526264971538849, 0.600801418422937),
        window_center=(0.504056085790117, 0.607687541286106), window_size=(0.218701923895886, 0.102213060440751),
        roll=((-0.5, -0.554), (-0.5, -0.494)), roll_frames=14,
        shadow=dict(offset=(0.488, 0.503), softness=0.01496),
    ),
}
NOT_BUILT = {'red-glass': 'large semi-transparent red number (turkey_gr in the same reference): not measured yet'}
CANVAS = (3840, 2160)   # 16:9 like the original (6000x3375); 3840 keeps a 250 px number sharp in 4K
Z = 0.0078              # above the photo (0.0077) and the labels (0.0076), above the paper (0.006)


@dataclass
class NumberConfig:
    number: str                 # "722", "18%"
    word: str                   # "الفاً", "من سكان العالم" (may be "")
    lon: float
    lat: float
    frame: int                  # comp frame the roll starts (after the photo has finished coming in)
    end: int                    # last comp frame of the clip
    prefix: str                 # group name and prefix of every node inside
    style: str = 'white'
    window_deg: float = 3.0     # height of the window (≈ the number's height) in map degrees
    z: float = Z
    camera: str = 'Map_3D_Camera'
    canvas: tuple = CANVAS
    pos: tuple = (0, 0)


def styled(cfg: NumberConfig, st: dict, name: str, pos) -> str:
    """StyledTextCLS: «<number> <word>», the word (with its leading space) at word_size. Property 102 = Size,
    ranges inclusive (as in the original: {102, 3, 7} on «722 الفاً»)."""
    text = f'{cfg.number} {cfg.word}'.strip()
    rows = [f'{{ 102, 0, {len(cfg.number) - 1}, Value = {L.num(st["number_size"])} }}']
    if cfg.word:
        rows.append(f'{{ 102, {len(cfg.number)}, {len(text) - 1}, Value = {L.num(st["word_size"])} }}')
    return (f'{name} = StyledTextCLS {{ NameSet = true, Inputs = {{ Text = {L.val(L.lua(text))}, '
            f'CharacterLevelStyling = Input {{ Value = StyledText {{ Array = {{ {", ".join(rows)} }}, Value = "" }}, }}, }}, '
            f'ViewInfo = OperatorInfo {{ Pos = {{ {pos[0]}, {pos[1]} }} }}, }},')


def roll_path(name, st, frame) -> str:
    (x0, y0), (x1, y1) = st['roll']; dy = (y1 - y0) / 3
    return (f'{name}Displacement = BezierSpline {{ SplineColor = {{ Red = 230, Green = 150, Blue = 50 }}, NameSet = true, '
            f'KeyFrames = {{ [{frame}] = {{ 0, RH = {{ {L.num(frame + st["roll_frames"] / 3)}, 0.333333333 }}, Flags = {{ Linear = true, LockedY = true }} }}, '
            f'[{frame + st["roll_frames"]}] = {{ 1, LH = {{ {L.num(frame + 2 * st["roll_frames"] / 3)}, 0.666666667 }}, Flags = {{ Linear = true, LockedY = true }} }} }} }},\n\t\t\t'
            f'{name} = PolyPath {{ NameSet = true, DrawMode = "InsertAndModify", Inputs = {{ '
            f'Displacement = Input {{ SourceOp = "{name}Displacement", Source = "Value", }}, '
            f'PolyLine = Input {{ Value = Polyline {{ Points = {{ '
            f'{{ Linear = true, LockY = true, X = {L.num(x0)}, Y = {L.num(y0)}, RX = 0, RY = {L.num(dy)} }}, '
            f'{{ Linear = true, LockY = true, X = {L.num(x1)}, Y = {L.num(y1)}, LX = 0, LY = {L.num(-dy)} }} }} }}, }}, }}, '
            f'ViewInfo = OperatorInfo {{ Pos = {{ 0, -165 }} }}, }},')


DEFAULT_TAHOMA = Path("/System/Library/Fonts/Supplemental/Tahoma Bold.ttf")


def tahoma_font():
    configured = os.environ.get("VIDEO_SKILLS_TAHOMA_BOLD")
    if configured:
        return str(Path(configured).expanduser())
    return str(DEFAULT_TAHOMA) if DEFAULT_TAHOMA.is_file() else "tahomabd.ttf"

REF_TEXT = ('722', 'الفاً')   # the original's text: its window fits it with the original margins
REF_TEXT_W = 497 / 3840       # its rendered width, canvas fraction (look test 2026-12-07)


def text_width(number, word, st) -> float:
    """Width of «number word» as a fraction of the canvas width (Pillow + RAQM, Tahoma Bold, sizes as Text+)."""
    from PIL import ImageFont, features
    if not features.check('raqm'):
        raise RuntimeError('needs Pillow with RAQM: run with resolve-bridge/.venv/bin/python')
    font = tahoma_font()
    big = ImageFont.truetype(font, 1000, layout_engine=ImageFont.Layout.RAQM)
    small = ImageFont.truetype(font, round(1000 * st['word_size'] / st['number_size']), layout_engine=ImageFont.Layout.RAQM)
    w = big.getlength(number) + (small.getlength(' ' + word, direction='rtl') if word else 0)
    return w


def window_width(cfg, st) -> float:
    """The original window, widened for longer text (it clips only vertically, so this does not change the look):
    the same margin around the text as the original has around «722 الفاً»."""
    ref = text_width(*REF_TEXT, st); new = text_width(cfg.number, cfg.word, st)
    tw = REF_TEXT_W * new / ref                                     # this text's width, canvas fraction
    off = abs(st['text_center'][0] - st['window_center'][0])        # text sits off the window centre
    margin = st['window_size'][0] / 2 - off - REF_TEXT_W / 2        # the original's margin on the far side
    return max(st['window_size'][0], 2 * (off + tw / 2 + margin))


def build(cfg: NumberConfig, geo=None, k=None) -> str:
    if cfg.style in NOT_BUILT:
        raise ValueError(f"style '{cfg.style}' is not built yet: {NOT_BUILT[cfg.style]}")
    if cfg.style not in STYLES:
        raise ValueError(f"unknown style '{cfg.style}'; built: {sorted(STYLES)}")
    if geo is None:
        from kit.map_geo import geo, K as k
    st = STYLES[cfg.style]; p = cfg.prefix; W, H = cfg.canvas; out_end = cfg.end + 40
    if abs(W / H - 16 / 9) > 1e-3:
        raise ValueError('the canvas must stay 16:9: every value is normalised to the original 16:9 canvas')
    # re-centre: window centre -> canvas centre, text moves with it
    dx, dy = 0.5 - st['window_center'][0], 0.5 - st['window_center'][1]
    tc = (st['text_center'][0] + dx, st['text_center'][1] + dy)
    N = []
    N.append(styled(cfg, st, f'{p}_Styled', (0, -110)))
    N.append(roll_path(f'{p}_Roll', st, cfg.frame))
    N.append(L.node(f'{p}_Window', 'RectangleMask', {
        'MaskWidth': L.val(W), 'MaskHeight': L.val(H), 'UseFrameFormatSettings': L.val(0), 'PixelAspect': L.pt(1, 1),
        'ClippingMode': L.val('FuID { "None" }'), 'Center': L.pt(0.5, 0.5),
        'Width': L.val(L.num(window_width(cfg, st))), 'Height': L.val(L.num(st['window_size'][1]))}, (110, -165)))
    N.append(L.node(f'{p}_Text', 'TextPlus', {
        'Width': L.val(W), 'Height': L.val(H), 'UseFrameFormatSettings': L.val(0), 'GlobalOut': L.val(out_end),
        'EffectMask': L.link(f'{p}_Window', 'Mask'), 'Wrap': L.val(1), 'Center': L.pt(*tc),
        'LayoutRotation': L.val(1), 'TransformRotation': L.val(1), 'Softness1': L.val(1),
        'CharacterOffset': L.link(f'{p}_Roll', 'Position'), 'StyledText': L.link(f'{p}_Styled', 'StyledText'),
        'Font': L.val(L.lua(st['font'])), 'Style': L.val(L.lua(st['style'])), 'Size': L.val(st['number_size']),
        'Red1': L.val(st['color'][0]), 'Green1': L.val(st['color'][1]), 'Blue1': L.val(st['color'][2]),
        'VerticalJustificationNew': L.val(3), 'HorizontalJustificationNew': L.val(3)}, (110, -110)))
    sh = st['shadow']
    N.append(L.node(f'{p}_Shadow', 'Shadow', {'Input': L.link(f'{p}_Text'), 'ShadowOffset': L.pt(*sh['offset']),
                                               'Softness': L.val(sh['softness'])}, (220, -110)))
    # plane: window height (window_size[1] of the canvas height) = window_deg on the map
    win_world = L.width_units(cfg.window_deg, k)
    canvas_world_w = win_world / st['window_size'][1] * W / H
    scale = canvas_world_w * 3840 / W
    x, y = geo(cfg.lon, cfg.lat)
    N.append(L.node(f'{p}_Plane', 'ImagePlane3D', {
        '["Transform3DOp.Translate.X"]': L.val(L.num(x)), '["Transform3DOp.Translate.Y"]': L.val(L.num(y)),
        '["Transform3DOp.Translate.Z"]': L.val(L.num(cfg.z)), '["Transform3DOp.Scale.X"]': L.val(L.num(scale)),
        '["Transform3DOp.Scale.Y"]': L.val(L.num(scale)), '["Transform3DOp.Scale.Z"]': L.val(L.num(scale)),
        'MaterialInput': L.link(f'{p}_Shadow'), '["MtlStdInputs.UseTwoSidedLighting"]': L.val(1)}, (330, -110)))
    place = L.LabelConfig(text='', lon=cfg.lon, lat=cfg.lat, frame=cfg.frame, end=cfg.end, prefix=p, z=cfg.z, camera=cfg.camera)
    N.append(L.node(f'{p}_Merge3D', 'Merge3D', {'SceneInput1': L.link(f'{p}_Plane'), **L.on_its_place(place, x, y)}, (440, -110)))
    grp = (f'{p} = GroupOperator {{ NameSet = true, Outputs = {{ Output1 = InstanceOutput {{ SourceOp = "{p}_Merge3D", Source = "Output", }}, }}, '
           f'ViewInfo = GroupInfo {{ Pos = {{ {cfg.pos[0]}, {cfg.pos[1]} }}, Flags = {{ Expanded = false, }} }}, '
           'Tools = ordered() {\n\t\t\t' + '\n\t\t\t'.join(N) + '\n\t\t} },')
    import layout
    return layout.group_text('{\n\tTools = ordered() {\n\t\t' + grp + '\n\t}\n}\n', p)


def country_number(number, word, lon, lat, frame, end, prefix, style='white', geo=None, k=None, **kw) -> str:
    """A number + word inside a country, rolling up on `frame` (start it when the photo has finished).
    geo, k: the map's lon/lat converter (kit.map_geo.for_package); default = the china sv usa world plate."""
    return build(NumberConfig(number=number, word=word, lon=lon, lat=lat, frame=frame, end=end, prefix=prefix,
                              style=style, **kw), geo, k)


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('number'); ap.add_argument('word'); ap.add_argument('--lon', type=float, required=True)
    ap.add_argument('--lat', type=float, required=True); ap.add_argument('--frame', type=int, required=True)
    ap.add_argument('--end', type=int, required=True); ap.add_argument('--prefix', required=True)
    ap.add_argument('--style', default='white'); ap.add_argument('--window-deg', type=float, default=3.0)
    a = ap.parse_args()
    print(build(NumberConfig(a.number, a.word, a.lon, a.lat, a.frame, a.end, a.prefix, a.style, a.window_deg)))
