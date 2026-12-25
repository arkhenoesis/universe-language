# Tuning, only on the tables already known: T1a, T1b (two kinds), T2a (swallowing), own poles with -3.19, the near-hit of critic 1.
import numpy as np,sys,time
from climb import *
def known():
    s1,s2=10*(1+np.sqrt(.82)),10*(1-np.sqrt(.82));s0=8/9;a,b=s0-s1,s0-s2;q=np.array([-1/a,-1/b])
    N=lambda t:18*t/(a*b);rA=np.array([N(q[0])/(q[0]-q[1]),N(q[1])/(q[1]-q[0])]);rB=(s0+1/q)*rA;d=q[1]-q[0]
    T={"T1a":(Two(),np.array([-2/3,0,0,2/3])),"T1b":(Two(),np.r_[rA,rB]/d),"T2a":(F2l(),np.array([0,1/3,2/3,2/3,1/3,0,0,0,0]))}
    return T
def bounds(F,x,eps=.02):w=weights(F,x)[0];return w-eps*np.where(np.abs(w)<1e-9,0,np.abs(w))
if __name__=="__main__":
    for nm,(F,x) in known().items():
        w=weights(F,x)[0];b=bounds(F,x);b=np.where(np.abs(w)<1e-9,0,b)
        for share in(0,1):
            r=np.random.default_rng(100+share);t=time.time();n=40;S=[]
            for z in range(n):
                E=F.face(r) if share else ();y,s=climb(F,start(F,r,E),b,E)
                if s<-1e-9 and len(E):y,s=climb(F,y,b)
                S.append(s)
            S=np.array(S);print("%s x=%s in box %s cond %.0f: %s starts, found %d of %d; best others %s; %.2f s each"%(nm,np.round(x,2),valid(F,x),cond(F,x),"face" if share else "free",(S>=-1e-9).sum(),n,np.round(np.sort(S[S<-1e-9])[::-1][:3],4),(time.time()-t)/n),flush=True)
