"""The three words. Line A: 97.5 % of worlds without link lie below. Line B: 2.5 % of worlds with share 0.3 lie below.
BLIND: the old family of one minimum is always set against the new family of
ANOTHER minimum, moved by whole Carrington rotations (so the window of the visible disc stays in step).
Noise, nests and selection are real; a true link between the two cannot exist. Links are then planted."""
import sys
import numpy as np
from sunlist import *
rng=np.random.default_rng(7); CR=27.2753
G,days,miss=load(); fams=[[[],[]] for _ in MINIMA]
def L(t,cmd): return (cmd-360*(((t-1721424.5+0)%CR)/CR))%360   # longitude in a frame turning once per CR
for g in G:
    f=family(g["d0"],g["lat0"])
    if f is None: continue
    i=min(range(len(MINIMA)),key=lambda k:abs(MINIMA[k]-yr(g["d0"])))
    fams[i][f].append((g["t0"],g["lat0"],g["c0"],L(g["t0"],g["c0"])))
F=[[np.array(a) for a in q] for q in fams]
M0=[D.date(int(m),1,1).toordinal()+(m%1)*365.25 for m in MINIMA]
wr=lambda x:(x+180)%360-180
def false_pair(i,j,s,p=0,lag=(0,14),shift=0,H=30,sep=10,hem=1):
    """near pairs, all pairs; old family of j moved to minimum i"""
    assert i!=j
    o=F[j][0].copy(); n=F[i][1]
    k=round((M0[i]-M0[j])/CR)+s; o[:,0]+=k*CR
    dt=np.abs(o[:,0][:,None]-n[:,0][None]); dl=np.abs(np.abs(o[:,1])[:,None]-np.abs(n[:,1])[None])
    ok=((o[:,1][:,None]*n[:,1][None]>0)==(hem>0))&(dl>=sep)
    x=n[:,3].copy()
    if p>0:
        src=ok&(dt<=14)
        for b in np.where((rng.random(len(x))<p)&src.any(0))[0]:
            for a in rng.permutation(np.where(src[:,b])[0]):
                new=o[a,3]+shift+rng.normal(0,12); c=wr(n[b,2]+new-n[b,3])
                if abs(c)<=80: x[b]=new; break
    use=ok&(dt>=lag[0])&(dt<=lag[1])
    near=np.abs(wr(o[:,3][:,None]-x[None]))<=H
    return (use&near).sum(),use.sum()
USE=range(len(MINIMA))
def world(p,**k):
    A=B=0
    for i in USE:
        j=rng.choice([q for q in range(len(MINIMA)) if q!=i]); a,b=false_pair(i,j,int(rng.integers(-4,5)),p,**k); A+=a; B+=b
    return A/B,B

import collections
N=300
for title,USE in (("ten minima 1878-1976",range(10)),("all thirteen",range(13))):
    k=dict(H=20); v={p:np.array([world(p,**k)[0] for _ in range(N)]) for p in (0,.05,.1,.15,.2,.3,.4)}
    A=np.quantile(v[0],.975); B=np.quantile(v[.3],.025)
    print("%s, border %+g deg, %+g years: A %.3f B %.3f"%(title,BORDER,SHIFT,A,B))
    for p,x in v.items():
        w=collections.Counter(("LINK" if a>A and a>=B else "WEAK LINK" if a>A else "NO LINK AS PRINTED" if a<B else "CANNOT TELL") for a in x)
        print("   true share %.2f: "%p,"  ".join("%s %d %%"%(q,round(100*n/N)) for q,n in w.most_common()))
