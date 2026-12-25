import time,sys
from rings import *
W=[("habit",1),("account",1),("falls from start",.5),("falls from end",.5),("falls inside arm",.5),("moved inside",.7),("moved at end",.7),("wrong marks",1),("meet in long arm",1),("genes",1)]
print("slopes from 300 rings, arms ln(long/short) 0.2 to 0.8 (long arm 55 to 69 percent); in brackets: scatter of one ring's u/w");print("%-18s"%"world"," ".join("%-14s"%k for k in KEYS))
for i,(w,x) in enumerate(W):
    t=time.time();R=many(w,300,10+i,x=x);rng=np.random.default_rng(0);o=[]
    for k in KEYS:
        B=[slope(R["w"][j],R[k][j]) for j in rng.integers(0,300,(60,300))];o.append("%5.2f (%.2f)  "%(slope(R["w"],R[k]),np.std(B)*300**.5))
    print("%-18s"%w," ".join("%-14s"%v for v in o),"| turn off by >5%%: %.2f, %.0fs"%((R["turn off"]>.05).mean(),time.time()-t),flush=True)
