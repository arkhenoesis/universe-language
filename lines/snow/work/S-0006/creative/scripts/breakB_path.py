# Would the value rise steadily on a path from the even sheet to the uneven one? Slopes d ln(value) along two paths:
# (a) sigma^t ; (b) cut at level c: min(sigma,c). For two materials (1 and K) both are "raise K". Search for a negative slope by flipping blocks.
import numpy as np,time
from sheet import *
r=np.random.default_rng(20261225);b=8;f=3;S={k:Sheet(b*f*k) for k in(1,2,4)}
def slope(A,K,q,k=1,weight=None):
    c=np.where(A,K,1.) if weight is None else A;C=[S[k].node(t) for t in q]
    v,g=S[k].solve(np.kron(c,np.ones((f*k,f*k))),C,True);g=g.reshape(b,f*k,b,f*k).sum((1,3))*c/v
    return (g*(A if weight is None else weight)).sum(),v
t0=time.time();rq=lambda:np.sort(r.choice(4*b*f,4,replace=False))/(b*f)
for K in(1.5,5,100):
    neg=0;worst=9
    for _ in range(400):
        q=rq();A=r.random((b,b))<r.uniform(.1,.9);s,_v=slope(A,K,q);neg+=s<-1e-3;
        if s<worst:worst=s;W=(A,q)
    A,q=W;A=A.copy();best=worst
    for _ in range(500):
        i=r.integers(b,size=2);A[tuple(i)]^=1;s,_v=slope(A,K,q)
        if A.any() and s<best:best=s
        else:A[tuple(i)]^=1
    fine=[slope(A,K,q,k) for k in(2,4)]
    print("K=%g two materials: 400 random, negative slope %d, least %.4f ; after flipping %.4f, finer grids %.4f %.4f, value there %.4f"%(K,neg,worst,best,fine[0][0],fine[1][0],fine[1][1]),"contacts",q.round(2),flush=True)
for K in(5.,1e3):
    na=nb=0;wa=wb=9
    for _ in range(400):
        q=rq();c=np.exp(r.uniform(0,np.log(K),(b,b))*(r.random((b,b))<r.uniform(.2,1)));s,_v=slope(c,0,q,weight=np.log(c));na+=s<-1e-3;wa=min(wa,s)
        lev=np.exp(r.uniform(0,np.log(c.max())));c2=np.minimum(c,lev);s,_v=slope(c2,0,q,weight=(c>=lev)*1.);nb+=s<-1e-3;wb=min(wb,s)
    print("many values up to %g: path sigma^t negative in %d of 400 (least %.4f) ; level path negative in %d (least %.4f)"%(K,na,wa,nb,wb))
print("seconds",round(time.time()-t0))
