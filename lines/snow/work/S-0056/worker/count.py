"""Counts only. No longitude difference is formed."""
import sys,collections
import numpy as np
from sunlist import *
G,days,miss=load()
print("groups",len(G),"days with groups",len(days),"missing days",len(miss))
lo,hi=min(days),max(days)
first=collections.defaultdict(list); last=collections.defaultdict(list)
for g in G: first[g["d0"]].append(g); last[g["d1"]].append(g)
sd=sorted(days); sp=[]
for a,b in zip(sd,sd[1:]):
    n=b-a-1
    if n<1 or any(x in miss for x in range(a+1,b)): continue
    sp.append((a,b,n))
print("spells without any group:",len(sp),"days",sum(s[2] for s in sp))
W=60
tab=collections.Counter()
bins=[(1,2),(3,5),(6,9),(10,20),(21,35),(36,60),(61,999)]
for a,b,n in sp:
    B=next(i for i,(p,q) in enumerate(bins) if p<=n<=q)
    dead=[g for g in last[a] if abs(g["c1"])<=W]
    born=[g for g in first[b] if abs(g["c0"])<=W]
    tab[B,"spells"]+=1
    if dead: tab[B,"last died on disc"]+=1
    if born: tab[B,"next born on disc"]+=1
    if dead and born:
        tab[B,"both"]+=1
        # is the old place itself in view on the day of the new birth?
        v=[g for g in dead if abs((g["c1"]+syn(g["lat1"])*(born[0]["t0"]-g["t1"])+180)%360-180)<=W]
        if v:
            tab[B,"both, old place in view"]+=1
            for g in v[:1]:
                h=born[0]; f1,f2=family(a,g["lat1"]),family(b,h["lat0"])
                ss=g["lat1"]*h["lat0"]>0
                near=ss and abs(g["lat1"]-h["lat0"])<=7
                tab[B,"in view: %s->%s"%({0:"old",1:"new",None:"?"}[f1],{0:"old",1:"new",None:"?"}[f2])]+=1
                if ss: tab[B,"in view, same hemisphere"]+=1
                if near: tab[B,"in view, same hemisphere, latitude within 7"]+=1
                if ss and f1==0 and f2==1: tab[B,"in view, same hem., old->new"]+=1
                if ss and f1==0 and f2==0: tab[B,"in view, same hem., old->old"]+=1
                if ss and f1==1 and f2==1: tab[B,"in view, same hem., new->new"]+=1
keys=[]
for k in ["spells","last died on disc","next born on disc","both","both, old place in view","in view: old->old","in view: old->new","in view: new->old","in view: new->new","in view, same hemisphere","in view, same hemisphere, latitude within 7","in view, same hem., old->old","in view, same hem., new->new","in view, same hem., old->new"]:
    r=[tab[i,k] for i in range(len(bins))]
    print("%-46s"%k," ".join("%5d"%x for x in r),"| all %5d | >=3 days %4d | >=10 %4d"%(sum(r),sum(r[1:]),sum(r[3:])))
print("bins of empty days:",bins)
