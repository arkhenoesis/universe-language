# Tuning, part 2: the old tests with the new climb, and three-kind targets in F1 (own poles, near-hit). Known tables only.
import numpy as np,time
from climb import *
np.set_printoptions(precision=4,suppress=True,linewidth=160)
def rule(F,pairs,free=None):
    n=2*F.kinds+1;b=np.zeros(n*F.kinds*(F.kinds-1)//2)
    for q in pairs:b[q*n]=1e-3
    if free is not None:b[free]=-1e3
    return b
def run(F,b,n,seed,faces,fixed=None):
    r=np.random.default_rng(seed);S=[];t=time.time()
    for z in range(n):
        E=fixed if fixed is not None else F.face(r) if faces else ();y,s=climb(F,start(F,r,E),b,E)
        if s<-1e-9 and len(E) and fixed is None:y,s=climb(F,y,b)
        S.append((s,y))
    s=np.array([v[0] for v in S]);best=max(S,key=lambda v:v[0])
    print("   found %d of %d, best miss %s, %.2f s each"%((s>=-1e-9).sum(),n,np.sort(s[s<-1e-9])[::-1][:3],(time.time()-t)/n),flush=True);return best
if __name__=="__main__":
    own=[(np.eye(10)[1+3*K+i],0.) for K in range(3) for i in range(3) if i!=K]
    F=Two();print("T1c two kinds, rule");run(F,rule(F,(0,)),20,101,0)
    F=F2l();print("T2c F2 line, one cancelling pair, free / face starts");run(F,rule(F,(0,)),20,102,0);run(F,rule(F,(0,)),20,103,1)
    F=F1r();print("T3b own poles, all weights >= 0");run(F,rule(F,(0,1)),10,104,0,own)
    print("T3a' own poles, one weight free (all 21 choices, 2 starts each)")
    hit=[]
    for j in range(21):
        r=np.random.default_rng(105+j)
        for z in range(2):
            b=rule(F,(0,1),j);y,s=climb(F,start(F,r,own),b,own)
            if s>=-1e-9:hit.append((j,y,s))
    print("   found with free weight no.",[h[0] for h in hit])
    for j,y,s in hit[:3]:
        w=weights(F,y)[0];print("   no. %d x=%s\n      least %.4f, least of the others %.2e, weights of 0 %s cond %.0f"%(j,y,w.min(),np.delete(w,j).min(),w[::7],cond(F,y)))
