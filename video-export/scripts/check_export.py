#!/usr/bin/env python3
"""Read-only check of finished videos: size, fps, bitrate. Usage: check_export.py FILE..."""
import json, subprocess, sys
from fractions import Fraction

def check(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
        'stream=codec_name,width,height,r_frame_rate,bit_rate', '-of', 'json', path],
        capture_output=True, text=True, check=True).stdout
    s = json.loads(out)['streams'][0]
    fps = float(Fraction(s['r_frame_rate'])); mbps = int(s.get('bit_rate') or 0) / 1e6
    need = 80 if fps > 30 else 40
    warn = []
    if {s['width'], s['height']} != {2160, 3840}: warn.append('not 2160x3840 / 3840x2160')
    if mbps == 0: warn.append('bitrate unknown')
    elif s['codec_name'] != 'prores' and mbps < need * .95: warn.append(f'low bitrate (want {need}+)')
    print(f"{path}: {s['codec_name']} {s['width']}x{s['height']} {fps:g} fps {mbps:.1f} Mbps -> {'WARN ' + '; '.join(warn) if warn else 'OK'}")
    return bool(warn)

if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    sys.exit(int(any([check(f) for f in sys.argv[1:]])))
