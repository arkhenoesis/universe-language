"""Other question: do the old and the new family stand at the same longitudes at the same time?
Counts only: pairs (old group, new group), same hemisphere, first seen within T days. No longitude read."""
import collections
import numpy as np
from sunlist import *
G,days,miss=load()
def fam(g):
    y=yr(g["d0"]); m=min(MINIMA,key=lambda q:abs(q-y)); f=family(g["d0"],g["lat0"]); return MINIMA.index(m),f
X=[(fam(g),g) for g in G]; X=[(i,f,g) for (i,f),g in X if f is not None]
print("min    old  new | on-disc births old new | pairs first seen within 7, 14, 27 days, same hemisphere | other hemisphere 27 | new groups with an old partner 27")
S=np.zeros(5,int)
for i,m in enumerate(MINIMA):
    o=[g for a,f,g in X if a==i and f==0]; n=[g for a,f,g in X if a==i and f==1]
    dt=np.array([[abs(a["t0"]-b["t0"]) for b in n] for a in o]); sh=np.array([[a["lat0"]*b["lat0"]>0 for b in n] for a in o])
    p=[int(((dt<=T)&sh).sum()) for T in (7,14,27)]; q=int(((dt<=27)&~sh).sum()); r=int(((dt<=27)&sh).any(0).sum())
    ob=sum(abs(a["c0"])<=60 for a in o); nb=sum(abs(a["c0"])<=60 for a in n)
    print(m,len(o),len(n),"|",ob,nb,"|",p,"|",q,"|",r); S+=np.array(p+[q,r])
print("sum",S)
