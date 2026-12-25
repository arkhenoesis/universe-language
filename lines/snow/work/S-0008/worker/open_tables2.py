# Does openness exactly 1 survive larger tables? (UNSAT = no whole-size world with the triangle rule.) And what do the tables look like?
from open_tables import *
t0=time.time()
for alls in(0,1):
    for M in(6,7,8):
        for w in(F(1),F(6,5),F(4,3),F(3,2)):
            if time.time()-t0>95:break
            t=time.time();q=solve(M,w,alls);print("opposites %s, table to %d, openness at most %s: %s (%.0f s)"%("in all pairs" if alls else "A-B, A-C",M,w,"possible" if q else "IMPOSSIBLE",time.time()-t),flush=True)
for alls in(0,1):
    for M in(4,5):
        hi=sum(map(len,solve(M,F(1),alls).values()));best=None;t=time.time()
        while time.time()-t<15:
            q=solve(M,F(1),alls,hi)
            if not q:break
            best=q;hi=sum(map(len,q.values()))-1
        print("\nopenness at most 1, fewest members, opposites %s, table to %d%s:"%("in all pairs" if alls else "A-B, A-C",M,"" if not q else " (search cut)"));print("; ".join(nm(k[0])+"+"+nm(k[1])+"={"+" ".join(map(nm,v))+"}" for k,v in best.items()),flush=True)
