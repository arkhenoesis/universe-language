"""Ten minima 1878-1976 only (the three later ones are in print), moved settings, and a known thing: nests.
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

N=300
USE=range(10)          # test part: minima 1878.96 to 1976.2
for name,k in [("lag 0-14, 20 deg",dict(H=20)),("latitude apart 6, 20 deg",dict(H=20,sep=6)),("latitude apart 14, 20 deg",dict(H=20,sep=14)),("late lag 60-200 days, 20 deg",dict(H=20,lag=(60,200))),("other hemisphere, 20 deg",dict(H=20,hem=-1))]:
    z=np.array([world(0,**k) for _ in range(N)]); up=np.quantile(z[:,0],.975)
    s="  ".join("p=%.2f: %3.0f %%"%(p,100*np.mean([world(p,**k)[0]>up for _ in range(100)])) for p in (.1,.15,.2,.4)) if "lag 60" not in name else ""
    print("%-30s pairs %5d, no link %.4f +- %.4f, line %.4f | seen: %s"%(name,z[:,1].mean(),z[:,0].mean(),z[:,0].std(),up,s))
# known thing: nests, old family 1.5 to 3 years before a minimum, both groups with no empty day between them
emp=np.array(sorted(set(range(min(days),max(days)))-days)); A=[]
for g in G:
    y=yr(g["d0"]); d=min(y-m for m in MINIMA if abs(y-m)==min(abs(y-q) for q in MINIMA))
    if -3<d<-1.5 and y<1976: A.append((g["t0"],g["lat0"],L(g["t0"],g["c0"]),g["d1"],g["d0"]))
A=np.array(A); r=[]
i,j=np.triu_indices(len(A),1); dt=A[j,0]-A[i,0]
clean=np.searchsorted(emp,A[i,3])==np.searchsorted(emp,A[j,4])
ok=clean&(dt>=1)&(dt<=14); same=ok&(np.abs(A[i,1]-A[j,1])<=5); far=ok&(A[i,1]*A[j,1]<0)
near=np.abs(wr(A[i,2]-A[j,2]))<=20
print("known nests, 1.5-3 years before minimum: near share, same hemisphere and latitude within 5: %.3f of %d pairs; opposite hemispheres %.3f of %d; even chance 0.111"%(near[same].mean(),same.sum(),near[far].mean(),far.sum()))
