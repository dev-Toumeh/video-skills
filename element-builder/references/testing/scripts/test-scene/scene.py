#!/usr/bin/env python3
"""Test map scene for the Resolve project "skill-tests": a map base (world plate, borders, paper,
camera, scene, renderer) with a still camera over one lon/lat. Shared by every map-element test.

    python3 scene.py base.setting --lon 107.5 --lat 31 --width-deg 60 > /tmp/scene.setting
    fusion_place_paste(item="Fusion Composition", settings="@text:/tmp/scene.setting", connect=["MediaOut1.Input=Map_3D_Renderer"])

Supply an exported base scene. Use --media-map with a JSON object mapping source IDs to IDs in the test project.
"""
import argparse, json, math, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[6] / "resolve-bridge"))
sys.path.insert(0, str(Path(__file__).resolve().parents[6] / 'resolve-bridge' / 'bridge'))
from kit.map_geo import geo, K
from layout import match_brace

R = 6378137.0


def scene(base, lon, lat, width_deg, end=119, media_map=None):
    s = base.read_text()
    for a, b in (media_map or {}).items():
        s = s.replace(a, b)
    s = re.sub(r'GlobalOut = Input \{ Value = \d+, \}', f'GlobalOut = Input {{ Value = {end}, }}', s)
    x, y = geo(lon, lat)
    w = math.radians(width_deg) * R * K          # visible width in world units
    z = w / 0.595                                 # visible width = 0.595 x distance (3d-camera-movement)
    cam = (f'["Transform3DOp.Translate.X"] = Input {{ Value = {x:.9g}, }}, ["Transform3DOp.Translate.Y"] = Input {{ Value = {y:.9g}, }}, '
           f'["Transform3DOp.Target.X"] = Input {{ Value = {x:.9g}, }}, ["Transform3DOp.Target.Y"] = Input {{ Value = {y:.9g}, }}, '
           f'["Transform3DOp.Translate.Z"] = Input {{ Value = {z:.9g}, }}')
    camera = re.search(r'Map_3D_Camera\s*=\s*Camera3D\s*\{', s)
    if camera is None:
        raise ValueError("The base scene must contain Map_3D_Camera")
    end_camera = match_brace(s, camera.end() - 1) + 1
    old = '["Transform3DOp.Translate.Z"] = Input { Value = 8, }'
    original = s[camera.start():end_camera]
    if old not in original:
        raise ValueError("Supply the generated base camera at Z=8 before keying")
    s = s[:camera.start()] + original.replace(old, cam, 1) + s[end_camera:]
    return s


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('base', type=Path)
    ap.add_argument('--media-map', type=Path)
    ap.add_argument('--lon', type=float, required=True); ap.add_argument('--lat', type=float, required=True)
    ap.add_argument('--width-deg', type=float, default=60); ap.add_argument('--end', type=int, default=119)
    a = ap.parse_args()
    media_map = json.loads(a.media_map.read_text()) if a.media_map else None
    sys.stdout.write(scene(a.base, a.lon, a.lat, a.width_deg, a.end, media_map))
