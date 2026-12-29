import av,re
from fractions import Fraction
disp=[int(l.split(',')[0]) for l in open('fr.csv') if l.strip()]; rank={p:i for i,p in enumerate(disp)}
pk=[int(x) for x in open('pk.csv').read().split()]
assert len(rank)==len(pk)==6253 and set(rank)==set(pk),(len(rank),len(pk),len(set(rank)&set(pk)))
pts=[rank[p] for p in pk]; D=max(i-x for i,x in enumerate(pts)); print('reorder',D,'cut ok',max(pts[:5021])==5020 and min(pts[5021:])==5021)
I=av.open('ab.h264',format='h264'); O=av.open('v2.mp4','w'); s=I.streams.video[0]; o=O.add_stream_from_template(s) if hasattr(O,'add_stream_from_template') else O.add_stream(template=s)
tb=Fraction(1,60); o.time_base=Fraction(1,60000); n=0
for q in I.demux(s):
    if not q.size: continue
    q.stream=o; q.time_base=tb; q.pts=pts[n]; q.dts=n-D; q.duration=1; n+=1; O.mux(q)
O.close(); print('muxed',n)
