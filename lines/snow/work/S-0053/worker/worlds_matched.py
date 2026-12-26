"""As worlds_again.py, but in each invented world the step of each finder is chosen so that it finds as many events a year as the
finder found in the practice years at the new step (1188 and 1122). INVENTED worlds are livelier than the Earth; this makes the numbers alike.
python3 worlds_matched.py FIRSTSEED LASTSEED OUT.npy"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, worlds_again as G
from multiprocessing import Pool
W=G.W; GOAL=(1188,1122); MASK=None
def fit(rule,b,goal):
    lo,hi=20.,1500.
    for _ in range(11):
        s=np.sqrt(lo*hi); ev=rule(b,s)
        if len(ev)/G.Y>goal: lo=s
        else: hi=s
        if abs(len(ev)/G.Y/goal-1)<.02: break
    return ev
def one(a):
    k,seed=a; d=W.make(k,seed,G.Y); m=np.resize(MASK,len(d['b'])); out=[G.K.index(k),seed]
    for rule,goal in zip((W.ruleA,W.ruleB),GOAL):
        ev=fit(rule,d['b'],goal)
        for bad in (d['bad'],m): out+=[len(ev)/G.Y,*G.U.core(d['Q'],bad,d['b'],ev)]
    return out
if __name__=='__main__':
    MASK=np.concatenate([np.isnan(q)|np.isnan(b) for q,b in map(G.U.O.year,G.U.PRACTICE)]).astype(float)
    with Pool(3) as p: o=np.array(p.map(one,[(k,s) for s in range(int(sys.argv[1]),int(sys.argv[2])) for k in G.K],chunksize=1))
    np.save(sys.argv[3],o)
