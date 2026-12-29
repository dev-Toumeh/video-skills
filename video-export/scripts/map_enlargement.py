#!/usr/bin/env python3
"""Read-only: map enlargement through the open project's timeline.
Run: resolve-bridge/.venv/bin/python map_enlargement.py [--camera Camera3D1] [--plane Map_3D_Detail] [--source Map_Detail] [--step 2] [--limit 2.5]
Straight-on camera, landscape plate, no parent transform; see references/gulf-usa-2026-11.md."""
import argparse, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "resolve-bridge" / "bridge"))
import claude_bridge_client as c
a = argparse.ArgumentParser(); A = a.add_argument
A('--camera', default='Camera3D1'); A('--plane', default='Map_3D_Detail'); A('--source', default='Map_Detail')
A('--step', type=float, default=2); A('--limit', type=float, default=2.5); A('--track', type=int, default=1); A('--item', type=int, default=0)
o = a.parse_args()
t = c.studio().GetResolve().GetProjectManager().GetCurrentProject().GetCurrentTimeline()
it = t.GetItemListInTrack('video', o.track)[o.item]; cp = it.GetFusionCompByIndex(1)
cam, pl, src = (cp.FindTool(n) for n in (o.camera, o.plane, o.source))
if not all((cam, pl, src)): sys.exit('camera, plane or source not found; pass --camera/--plane/--source')
rend = list(cp.GetToolList(False, 'Renderer3D').values())[0]
H = rend.GetInput('Height', 0); w = src.GetAttrs()['TOOLI_ImageWidth']
if w < src.GetAttrs()['TOOLI_ImageHeight']: print('note: portrait plate, result untested')
pxu = w / pl.GetInput('Transform3DOp.Scale.X', 0); fps = float(t.GetSetting('timelineFrameRate'))
n = it.GetEnd() - it.GetStart(); rows = []; f = 0.0
while f < n:
    z = cam.GetInput('Transform3DOp.Translate.Z', f) - (pl.GetInput('Transform3DOp.Translate.Z', f) or 0)
    rows.append((f / fps, z, H / (2 * z * math.tan(math.radians(cam.GetInput('AoV', f)) / 2)) / pxu)); f += o.step * fps
for s, z, e in rows: print(f'{s:6.1f}s  Z {z:.3f}  x{e:.2f}{"  SOFT" if e > o.limit else ""}')
print(f'{sum(e > o.limit for *_, e in rows)} of {len(rows)} points above x{o.limit}; worst x{max(e for *_, e in rows):.1f}')
