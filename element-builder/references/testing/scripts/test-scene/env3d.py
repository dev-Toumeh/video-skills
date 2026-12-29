#!/usr/bin/env python3
"""3D test environment (skill-tests project, timeline "3D Test", clip "Fusion Composition").

Scene: scene.py over the Middle East (--lon 41.5 --lat 30 --width-deg 24). Standard camera move, never changed
(comp frames): 0-10 hold | 10-30 pan right 1/4 frame | 35-55 zoom in 2x | 60-80 roll 10 deg | 85-110 return.
One still per phase at PHASES; each test label is measured against a reference Locator3D at its place.

    python3 env3d.py labels <outdir>   # writes one .setting per test label + the screen merge
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "map-elements/references/labels/scripts"))
import label

PHASES = {'hold': 8, 'pan': 32, 'zoom': 57, 'roll': 82, 'back': 115}
CAMERA = 'Map_3D_Camera'
# prefix: (style, behaviour, text, lon, lat)
TESTS = {
    # all inside the zoomed view (lon 41.5-53.5, lat 26.6-33.4) so every phase keeps them in frame
    'X_Screen': ('screen-flat', 'screen', 'الأهواز', 48.67, 31.32),
    'X_Level':  ('leader', 'level', 'حفر الباطن', 45.97, 28.43),
    'X_OnMap':  ('pill', 'on-map', 'النجف', 44.33, 32.0),
}


def label_settings(prefix):
    style, beh, text, lon, lat = TESTS[prefix]
    kw = dict(text=text, lon=lon, lat=lat, frame=-40, end=119, prefix=prefix, style=style, behaviour=beh, camera=CAMERA)  # popped in before frame 0
    if style in ('screen-flat', 'leader'):
        kw['ring_color'] = (0.85, 0.22, 0.2)
        kw['side'] = 'n' if style == 'leader' else 'e'
    if style == 'pill':
        kw['color'] = (0.843, 0.149, 0.180)
    return label.build(label.LabelConfig(**kw))


def ref_locator(prefix):
    """A Locator3D at the label's place: the exact screen point the label should mark (read, not rendered)."""
    from kit.map_geo import geo
    _, _, _, lon, lat = TESTS[prefix]
    x, y = geo(lon, lat)
    return ('{ Tools = ordered() { ' + f'{prefix}_Ref = Locator3D {{ Inputs = {{ '
            f'["Transform3DOp.Translate.X"] = Input {{ Value = {x:.9g}, }}, ["Transform3DOp.Translate.Y"] = Input {{ Value = {y:.9g}, }}, '
            'Width = Input { Value = 3840, }, Height = Input { Value = 2160, }, UseFrameFormatSettings = Input { Value = 0, }, '
            '}, ViewInfo = OperatorInfo { Pos = { 0, 0 } }, }, } }')


if __name__ == '__main__':
    if sys.argv[1] == 'labels':
        out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
        for p in TESTS:
            (out / f'{p}.setting').write_text(label_settings(p))
            (out / f'{p}_Ref.setting').write_text(ref_locator(p))
            print(out / f'{p}.setting')
        print('screen links:', label.screen_links(label.LabelConfig('x', 0, 0, 2, 119, 'X_Screen', style='screen-flat', camera=CAMERA)))
