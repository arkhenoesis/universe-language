# Guess Q on square sheets uneven in both directions: 1/v <= mean of 1/sigma. Weights = response of v at the even sheet, from the same grid.
import sys,time,numpy as np
sys.path.insert(0,"../../../S-0006/creative/scripts")
from sheet import Sheet
rng=np.random.default_rng(31);t0=time.time();n=24;S=Sheet(n)
def quartet():
    while True:
        t=np.sort(rng.uniform(0,4,4));C=[int(S.node(x))for x in t]
        if min(np.diff(np.r_[t,t[0]+4]))>.25 and len(set(C))==4:return C
def rnd(b):return np.kron(rng.uniform(-1,1,(b,b))*rng.choice([1,1,3]),np.ones((n//b,n//b)))
def margins(h,C,v0,w):v=S.solve(np.exp(h),C)/v0;return np.log(v*(w@np.exp(-h).ravel())),np.log((w@np.exp(h).ravel())/v)
def base(C):v,g=S.solve(np.ones((n,n)),C,True);return v,(g/g.sum()).ravel()
N=bl=bh=0;L=H=9
while time.time()-t0<40:
    C=quartet();v0,w=base(C)
    for _ in range(5):
        c=10**rng.uniform(-1,.6);h=c*rnd(int(rng.choice([2,3,4,6,8])));a,b=margins(h,C,v0,w);k=np.var(h);N+=1;bl+=a<0;bh+=b<0;L=min(L,a/k);H=min(H,b/k)
print("random: %d sheets; 1/v above mean(1/sigma): %d (smallest margin/variance %.3f); v above mean(sigma): %d (smallest %.3f); most negative weight %.1e"%(N,bl,L,bh,H,w.min()))
best=[]
while time.time()-t0<100:
    C=quartet();v0,w=base(C);b=int(rng.choice([2,4,6]));c=10**rng.uniform(-.5,.5);up=lambda q:np.kron(q,np.ones((n//b,n//b)));q=rng.normal(size=(b,b))
    f=lambda q:margins(c*up(q/np.std(q)),C,v0,w)[0]/c**2
    x=f(q);x0=x;st=.5
    for _ in range(150):
        r=q/np.std(q)+st*rng.normal(size=(b,b))*(rng.random((b,b))<.4);y=f(r)if np.std(r)>0 else 9
        if y<x:q,x=r,y;st*=1.15
        else:st*=.96
    best.append((x,x0,c,b))
best.sort();print("climbs %d, broken %d; four smallest margins/c^2 (end, start, c, blocks):"%(len(best),sum(z[0]<0 for z in best)),[tuple(round(float(y),4)for y in z)for z in best[:4]])
