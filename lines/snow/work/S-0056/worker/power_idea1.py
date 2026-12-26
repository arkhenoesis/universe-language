"""Idea 1 on invented Suns: real dates, latitudes, gaps and place of the last group; the longitude of the
next group is always invented. Words are given by a simple rule with 95 % limits."""
import collections,sys
import numpy as np
from sunlist import *
rng=np.random.default_rng(56)
G,days,miss=load(); first=collections.defaultdict(list); last=collections.defaultdict(list)
for g in G: first[g["d0"]].append(g); last[g["d1"]].append(g)
sd=sorted(days); W=60; H=20
P=[]
for a,b in zip(sd,sd[1:]):
    n=b-a-1
    if n<1 or any(x in miss for x in range(a+1,b)): continue
    D_=[g for g in last[a] if abs(g["c1"])<=W]; B_=[g for g in first[b] if abs(g["c0"])<=W]
    for g in D_[:1]:
        for h in B_[:1]:
            place=(g["c1"]+syn(g["lat1"])*(h["t0"]-g["t1"])+180)%360-180
            if abs(place)>W or g["lat1"]*h["lat0"]<0: continue
            f=(family(a,g["lat1"]),family(b,h["lat0"]))
            if None in f: continue
            P.append((n,place,g["lat1"],h["lat0"],"same" if f[0]==f[1] else "other"))
def est(pl,x,q):     # share p by likelihood: near = p+(1-p)q
    near=np.abs(x-pl)<=H; ps=np.linspace(0,.99,100)
    L=np.array([np.where(near,p+(1-p)*q,(1-p)*(1-q)).clip(1e-9) for p in ps]); L=np.log(L).sum(1); ok=L>L.max()-1.92
    return ps[ok].min(),ps[ok].max()
def run(P,ps,po,drift=0,N=1000):
    c=collections.Counter()
    pl=np.array([p[1] for p in P]); n=np.array([p[0] for p in P]); same=np.array([p[4]=="same" for p in P])
    q=(np.minimum(pl+H,W)-np.maximum(pl-H,-W))/(2*W)
    for _ in range(N):
        x=rng.uniform(-W,W,len(P)); m=rng.random(len(P))<np.where(same,ps,po)
        x=np.where(m,np.clip(pl+drift*n+rng.uniform(-H,H,len(P))*.8,-W,W),x)
        r=[est(pl[s],x[s],q[s]) if s.sum()>0 else (0,1) for s in (same,~same)]
        w=["yes" if a>0 else "no" if b<.2 else "?" for a,b in r]
        c[{("yes","no"):"nest",("yes","yes"):"fixed sides",("no","no"):"forgotten"}.get(tuple(w),"cannot tell" if w[0]!="yes" else "same family yes, other ?")]+=1
    return "  ".join("%s %d%%"%(k,round(100*v/N)) for k,v in c.most_common())
for mn in (1,3,10):
    Q=[p for p in P if p[0]>=mn]
    print("\nempty days >=",mn,": pairs same family",sum(p[4]=="same" for p in Q),"other family",sum(p[4]!="same" for p in Q))
    for name,a,b in [("forgotten",0,0),("nest .1",.1,0),("nest .2",.2,0),("nest .4",.4,0),("fixed .2",.2,.2),("fixed .4",.4,.4),("between .4/.2",.4,.2)]:
        print("  %-14s"%name,run(Q,a,b))
    print("  nest .4, places drift 0.5 deg a day more:",run(Q,.4,0,.5))
