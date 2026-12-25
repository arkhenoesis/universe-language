"""Critic 1, for critique_N10.md. Twisted cubic whose places fall together as 2 + 1: K = c t^2 + a t + b + r/t, all K = 1 at t0 = tau.
Products have exponents -2..4, so the 7 functions are vectors of length 7 and the 21 weights are exact linear algebra (floating point).
Part 1, control: goals from random tables of this family with negative weights (as in pilot_plan4.py). Part 2, attack: all 21 weights >= 0 and
the wished weights of way I, II, III >= wish. Hand proof in critique_N10.md says part 2 finds nothing. Seeds 9700+. Light: 2 processes."""
import os, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'worker'))
from multiprocessing import Pool
from climb import climb, start, weights, cond, PAIRS
def lau(X):
    t=X[:,:1];P=X[:,1:].reshape(-1,3,3);c,a,r=P[...,0],P[...,1],P[...,2];b=1-c*t**2-a*t-r/t
    z=np.zeros_like(c);return np.stack([z,r,b,a,c,z,z],2)            # exponents -2..4
def mul(u,v):
    w=np.zeros(u.shape[:-1]+(7,))
    for i in range(7):
        for j in range(7):
            k=i+j-2
            if 0<=k<7 and (u[...,i]!=0).any() and (v[...,j]!=0).any():w[...,k]+=u[...,i]*v[...,j]
    return w
class F1d:
    n=10;lo=np.r_[-20.,np.full(9,-5.)];hi=-lo;kinds=3
    def sys(s,X):
        L=lau(X);one=np.zeros((len(X),7));one[:,2]=1;cols=[one]
        for K in range(3):cols+=[L[:,K],mul(L[:,K],L[:,K])]
        return np.stack(cols,2),np.stack([mul(L[:,a],L[:,b]) for a,b in PAIRS],2)
    def ok(s,x):return abs(x[0])>=1e-3 and np.abs(lau(x[None])).max()<=50
    def face(s,r):
        Z=r.integers(0,2,9).astype(bool)
        return [(np.eye(10)[1+i],0.) for i in range(9) if Z[i] and r.random()<.5]
F=F1d();WAY={'I':(0,7),'II':(0,10),'III':(0,11)}
def job(a):
    kind,i,n=a;r=np.random.default_rng(9700+i);best=-np.inf;got=0
    if kind=='control':
        while 1:
            x0=start(F,r);w=weights(F,x0)[0]
            if (w<-1e-9).sum()<=6 and min(w[0],w[7])>.01 and cond(F,x0)<1e4:break
    for z in range(n):
        if kind=='control':b=np.minimum(w,0);b[[0,7]]=.5*w[[0,7]]
        else:b=np.zeros(21);b[list(WAY[kind])]=10**r.uniform(-3,-.5,2)
        E=F.face(r) if z%2 else ();x,s=climb(F,start(F,r,E),b,E)
        if s<-1e-9 and len(E):x,s=climb(F,x,b)
        best=max(best,s);got+=s>=-1e-9 and cond(F,x)<=1e8
    return kind,i,n,got,best
if __name__=='__main__':
    L=[('control',i,30) for i in range(6)]+[(k,10+3*j+m,50) for j in range(3) for m,k in enumerate(WAY)]
    with Pool(2) as P:
        for kind,i,n,got,best in P.imap(job,L):print("%-8s job %2d: %d of %d starts reach the goal, best margin %.2e"%(kind,i,got,n,best),flush=True)
