#!/usr/bin/env python3
"""Country photo: a cut-out photo of people (or a place) standing on a country, with a soft shadow, that comes in
before the country's number and stays on the map.

    from country_photo import country_photo
    text = country_photo("/path/crowd.png", media_id, lon=105.0, lat=33.0, frame=37, end=242, prefix="S1_PopPhoto")

How it is built (copied from the original, see ../COUNTRY-PHOTO.md):
- MediaIn (media pool image, a transparent PNG cut-out) -> Shadow node (same node and values as the original)
  -> material of one ImagePlane3D pinned to lon/lat, in a small Merge3D that removes parallax (label.on_its_place).
- Entrance 'fade': the plane's material opacity 0 -> 1, linear, over the style's frames.
The image must be in the media pool (MediaIn, never Loader): import it first and pass its media id.

A new look = a new entry in STYLES, its picture in ../assets/ and its page in ../references/. Nothing else.
"""
from __future__ import annotations

import sys
from pathlib import Path
from dataclasses import dataclass

sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "map-elements/references/labels/scripts"))
import label as L

# ---------------- styles ----------------
STYLES = {
    # cut-out photo, soft black shadow to its left, fades in over 19 frames (linear).
    # Reference: syria_v3.0 / Timeline 1 / world-map-white-blue.png (V2), group lebanon_gr (MediaIn10 1.png,
    # Shadow7, MultiMerge6 Layer2 Blend 279 -> 298), saved in ../../country-number/assets/original_lebanon_gr.setting
    'fade': dict(made_for='16:9 long video: the people behind a country statistic, before its number',
                 shadow=dict(offset=(0.469, 0.5), softness=0.03425), entrance='fade', frames=19),
}
NOT_BUILT = {'slide': 'slides up inside the country, clipped to its shape (Syria_01 Path5, jordan_gr Path8): needs a country mask, not built yet'}
Z = 0.0077   # under the number (0.0078), above the labels (0.0076) and the paper (0.006)
# The original pair, measured in one group (lebanon_gr): number window height = 0.175 x photo canvas height
WINDOW_PER_PHOTO = 0.175


@dataclass
class PhotoConfig:
    path: str                   # the PNG (for the record; the comp reads it through media_id)
    media_id: str               # media pool id of the PNG
    size: tuple                 # the PNG's pixel size (w, h)
    lon: float
    lat: float
    frame: int                  # comp frame the entrance starts
    end: int
    prefix: str
    style: str = 'fade'
    height_deg: float = 17.0    # the PNG's full height on the map, in degrees (pair: number window_deg = 0.175 x this)
    z: float = Z
    camera: str = 'Map_3D_Camera'
    pos: tuple = (0, 0)


def media_in(name, cfg: PhotoConfig, out_end, pos) -> str:
    w, h = cfg.size
    return (f'{name} = MediaIn {{ NameSet = true, CustomData = {{ MEDIA_ID = "{cfg.media_id}", MediaProps = {{ '
            f'MEDIA_FORMAT_TYPE = "PNG", MEDIA_HEIGHT = {h}, MEDIA_ID = "{cfg.media_id}", MEDIA_IS_SOURCE_RES = true, '
            f'MEDIA_LAYER_DESC = {{ }}, MEDIA_MARK_IN = 0, MEDIA_MARK_OUT = 0, MEDIA_NAME = {L.lua(cfg.path.split("/")[-1])}, '
            f'MEDIA_NUM_FRAMES = 1, MEDIA_NUM_LAYERS = 0, MEDIA_PAR = 1, MEDIA_PATH = {L.lua(cfg.path)}, '
            f'MEDIA_SRC_FRAME_RATE = 24, MEDIA_START_FRAME = 0, MEDIA_WIDTH = {w} }}, }}, '
            f'Inputs = {{ GlobalOut = Input {{ Value = {out_end}, }}, MediaSource = Input {{ Value = FuID {{ "MediaPool" }}, }}, '
            f'MediaID = Input {{ Value = "{cfg.media_id}", }}, Layer = Input {{ Value = "", }}, ClipTimeEnd = Input {{ Value = 0, }}, '
            f'Loop = Input {{ Value = 1, }}, }}, ViewInfo = OperatorInfo {{ Pos = {{ {pos[0]}, {pos[1]} }} }}, Version = 1 }},')


def build(cfg: PhotoConfig, geo=None, k=None) -> str:
    if cfg.style in NOT_BUILT:
        raise ValueError(f"style '{cfg.style}' is not built yet: {NOT_BUILT[cfg.style]}")
    if cfg.style not in STYLES:
        raise ValueError(f"unknown style '{cfg.style}'; built: {sorted(STYLES)}")
    if geo is None:
        from kit.map_geo import geo, K as k
    st = STYLES[cfg.style]; p = cfg.prefix; out_end = cfg.end + 40; w, h = cfg.size
    N = [media_in(f'{p}_Image', cfg, out_end, (0, -110))]
    sh = st['shadow']
    N.append(L.node(f'{p}_Shadow', 'Shadow', {'Input': L.link(f'{p}_Image'), 'ShadowOffset': L.pt(*sh['offset']),
                                               'Softness': L.val(sh['softness'])}, (110, -110)))
    N.append(L.spline(f'{p}_Opacity', [(cfg.frame, 0), (cfg.frame + st['frames'], 1)]))
    world_h = L.width_units(cfg.height_deg, k)
    # A media-pool image reaches Fusion already fitted into the 3840x2160 frame (measured 2026-12-07: the scale was
    # 2x too big when sized by its own pixels), so the plane spans the fitted width: 3840 for images wider than 16:9.
    fit_w = 3840 if w / h >= 16 / 9 else 2160 * w / h
    scale = world_h * w / h * 3840 / fit_w
    x, y = geo(cfg.lon, cfg.lat)
    N.append(L.node(f'{p}_Plane', 'ImagePlane3D', {
        '["Transform3DOp.Translate.X"]': L.val(L.num(x)), '["Transform3DOp.Translate.Y"]': L.val(L.num(y)),
        '["Transform3DOp.Translate.Z"]': L.val(L.num(cfg.z)), '["Transform3DOp.Scale.X"]': L.val(L.num(scale)),
        '["Transform3DOp.Scale.Y"]': L.val(L.num(scale)), '["Transform3DOp.Scale.Z"]': L.val(L.num(scale)),
        '["MtlStdInputs.Diffuse.Opacity"]': L.anim(f'{p}_Opacity'),
        'MaterialInput': L.link(f'{p}_Shadow'), '["MtlStdInputs.UseTwoSidedLighting"]': L.val(1)}, (220, -110)))
    place = L.LabelConfig(text='', lon=cfg.lon, lat=cfg.lat, frame=cfg.frame, end=cfg.end, prefix=p, z=cfg.z, camera=cfg.camera)
    N.append(L.node(f'{p}_Merge3D', 'Merge3D', {'SceneInput1': L.link(f'{p}_Plane'), **L.on_its_place(place, x, y)}, (330, -110)))
    grp = (f'{p} = GroupOperator {{ NameSet = true, Outputs = {{ Output1 = InstanceOutput {{ SourceOp = "{p}_Merge3D", Source = "Output", }}, }}, '
           f'ViewInfo = GroupInfo {{ Pos = {{ {cfg.pos[0]}, {cfg.pos[1]} }}, Flags = {{ Expanded = false, }} }}, '
           'Tools = ordered() {\n\t\t\t' + '\n\t\t\t'.join(N) + '\n\t\t} },')
    import layout
    return layout.group_text('{\n\tTools = ordered() {\n\t\t' + grp + '\n\t}\n}\n', p)


def country_photo(path, media_id, size, lon, lat, frame, end, prefix, style='fade', geo=None, k=None, **kw) -> str:
    """A cut-out photo on a country, coming in on `frame`; its number should start when it has finished
    (frame + STYLES[style]['frames'])."""
    return build(PhotoConfig(path=path, media_id=media_id, size=size, lon=lon, lat=lat, frame=frame, end=end,
                             prefix=prefix, style=style, **kw), geo, k)
