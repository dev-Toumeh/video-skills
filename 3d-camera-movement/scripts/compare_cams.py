"""Compare camera motion: Pakistan (optical flow of the finished video), syria-railway (its keyed camera S.npy),
Egypt S1 (mkcam.py). All in px per SECOND on a 2160-wide frame, so 24 and 60 fps compare."""
import math, runpy, sys
import numpy as np, cv2

def stats(name, sp, fps):
    s = np.convolve(sp, np.ones(max(1, int(fps * .15))) / max(1, int(fps * .15)), 'same') * fps   # px/s
    win = int(3 * fps); step = int(fps / 2)
    even = np.median([s[i:i + win].max() / max(s[i:i + win].min(), 1) for i in range(0, len(s) - win, step)])
    # speed cycles: how often speed rises and falls by 2x (one "stop-and-go" each)
    peaks = 0; lo = s[0]; hi = s[0]; up = True
    for v in s:
        if up:
            hi = max(hi, v)
            if v < hi / 2 and hi > 60: peaks += 1; up = False; lo = v
        else:
            lo = min(lo, v)
            if v > lo * 2 and v > 60: up = True; hi = v
    dur = len(s) / fps
    print(f'{name:10s} median {np.median(s):6.0f} px/s  p90 {np.percentile(s, 90):6.0f}  max {s.max():6.0f}  '
          f'slow(<40 px/s) {np.mean(s < 40) * 100:4.1f}%  evenness {even:4.1f}  speed cycles per 10 s {peaks / dur * 10:4.1f}')
    return s

# Pakistan: optical flow on the finished video
cap = cv2.VideoCapture(sys.argv[1]); prev = None; sp = []
while True:
    ok, f = cap.read()
    if not ok: break
    g = cv2.cvtColor(cv2.resize(f, (270, 480)), cv2.COLOR_BGR2GRAY)
    if prev is not None:
        fl = cv2.calcOpticalFlowFarneback(prev, g, None, .5, 3, 15, 3, 5, 1.2, 0)
        sp.append(float(np.median(np.hypot(fl[..., 0], fl[..., 1]))) * 8)
    prev = g
pak = stats('Pakistan', np.array(sp), 24)

# grid motion for a keyed camera: tx, ty, roll, visible width per frame
def grid(tx, ty, ro, w):
    gx, gy = np.meshgrid(np.linspace(-.45, .45, 5), np.linspace(-.8, .8, 9)); gx, gy = gx.ravel(), gy.ravel(); out = []
    for f in range(len(tx) - 1):
        r = math.radians(ro[f]); c, s_ = math.cos(r), math.sin(r)
        X, Y = tx[f] + (c * gx - s_ * gy) * w[f], ty[f] + (s_ * gx + c * gy) * w[f]
        r2 = -math.radians(ro[f + 1]); c2, s2 = math.cos(r2), math.sin(r2); X, Y = X - tx[f + 1], Y - ty[f + 1]
        out.append(np.mean(np.hypot((c2 * X - s2 * Y) / w[f + 1] - gx, (s2 * X + c2 * Y) / w[f + 1] - gy)) * 2160)
    return np.array(out)

S = np.load(sys.argv[2])                     # syria: tx, ty, x, y, z, roll
w = np.hypot(S[4], S[1] - S[3]) * 0.191
syr = stats('Syria', grid(S[0], S[1], S[5], w), 60)

g = runpy.run_path(sys.argv[3], run_name='lib'); d = g['dense']
egy = stats('Egypt S1', grid(d['tx'], d['ty'], d['ro'], g['w'])[48:48 + 1905], 60)
