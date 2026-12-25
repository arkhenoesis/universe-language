# Rings are chosen by their MARKS. If most true arms are nearly equal, the chosen "unequal" ones are mostly wrong marks. True ln(L1/L2) normal with spread 0.08; chosen: read ln 0.2 to 0.8.
import time
from rings import *
from multiprocessing import Pool
def one(a):
    w,x,seed=a;r=np.random.default_rng(seed);R=[]
    for _ in range(3000):
        q=ring(r,.08*r.normal(),w,x=x);n=len(q[0]);v=(2*(q[3]-q[2])-n)/n
        if .0997<abs(v)<.38:R.append(readings(*q))
    R={k:np.array([q[k] for q in R]) for k in R[0]};o="%-12s chosen %d of 3000"%(w,len(R["w"]))
    for nm,k in(("all",R["w"]>-9),("marks agree within 10%",R["turn off"]<=.1),("within 3%",R["turn off"]<=.03)):o+=" | %s: n %d "%(nm,k.sum())+(" ".join("%s %5.2f"%(z,slope(R["w"][k],R[z][k])) for z in("middle","from start","S","E")) if k.sum()>20 else "")
    return o
if __name__=="__main__":
    t=time.time()
    with Pool(2) as P:
        for l in P.imap(one,[("wrong marks",1,1),("wrong marks",.3,2)]):print(l,flush=True)
    print("%.0f s; all worlds here are a habit"%(time.time()-t))
