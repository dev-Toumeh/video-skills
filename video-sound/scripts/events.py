import numpy as np
from scipy.ndimage import gaussian_filter1d as G
from scipy.signal import argrelextrema
S=np.load('../camera/S.npy');L=np.log(np.linalg.norm(S[2:5]-np.vstack([S[0:2],0*S[0]]),axis=0))
m=np.load('measured.npy');k=-(L[2::2]-L[:-2:2])[:len(m)]
def events(L,thr=.22):
    v=-np.gradient(L)  # + = zoom in
    s=np.sign(v);ev=[];i=0
    while i<len(v):
        j=i
        while j<len(v) and s[j]==s[i]:j+=1
        d=-(L[min(j,len(L)-1)]-L[i])
        if abs(d)>=.04:ev.append([i,j,d])
        i=j
    out=[]
    for a,b,d in ev:
        if abs(d)<thr:continue
        w=np.abs(v[a:b]);c=np.cumsum(w)/w.sum();q=lambda x:a+int(np.searchsorted(c,x))
        out.append(dict(a=a,b=b,amt=d,peak=a+int(w.argmax()),vmax=float(w.max()*60),q10=q(.1),q50=q(.5),q90=q(.9),
            nloc=len([x for x in argrelextrema(w,np.greater,order=8)[0] if w[x]>.4*w.max()])))
    return out
if __name__=='__main__':
    ok=np.isfinite(m[:,0]);x=m[ok,0];y=k[ok];lag=[]
    X=np.where(ok,m[:,0],0)
    X=G(np.clip(X,-.06,.06),2)
    for l in range(-10,11):lag.append((round(float(np.corrcoef(np.roll(X,l),k)[0,1]),3),l*2))
    print('corr, shift frames',sorted(lag)[-3:],'slope',np.polyfit(k,X,1),'total',X.sum(),k.sum())
    for e in events(L):
        a,b=e['a']//2,e['b']//2
        print(e['a'],e['b'],'%.2f'%e['amt'],'real %.2f'%X[a:b].sum(),'peak',e['peak'],'v %.2f/s'%e['vmax'],e['q10'],e['q50'],e['q90'],e['nloc'])
