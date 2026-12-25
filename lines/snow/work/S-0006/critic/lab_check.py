"""Critic 2, S-0006 conclusion. Own small network solver (bond conductances on a square grid, half bonds on the rim).
1 a single four-contact value can leave the local range; 2 holes in UNEVEN sheets keep v <= M, islands keep v >= m;
3 an even sheet with holes shows v below every spot of the material; 4 contacts set back from the rim (exact, half plane);
5 a wrong order of the contacts shows itself by a negative resistance."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, time, itertools
t0=time.time(); rng=np.random.default_rng(20261225); n=48
I=np.arange((n+1)**2).reshape(n+1,n+1)
def solve(c,C):                                       # c: n x n cells; returns matrix of two-contact resistances
    H=np.zeros((n+1,n)); H[:-1]+=c/2; H[1:]+=c/2; V=np.zeros((n,n+1)); V[:,:-1]+=c/2; V[:,1:]+=c/2
    i=np.r_[I[:,:-1].ravel(),I[:-1].ravel()]; j=np.r_[I[:,1:].ravel(),I[1:].ravel()]; g=np.r_[H.ravel(),V.ravel()]
    N=(n+1)**2; W=sp.coo_matrix((g,(i,j)),(N,N)).tocsr(); W=W+W.T; L=(sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc()
    lu=sl.splu(L[1:,1:]); B=np.zeros((N,len(C))); B[C,range(len(C))]=1; U=np.zeros((N,len(C))); U[1:]=lu.solve(B[1:]); G=U[C]; d=np.diag(G); return d[:,None]+d-2*G
def Rs(d,a=0,b=1,c=2,e=3): return (d[a,c]+d[b,e]-d[a,e]-d[b,c])/2,(d[a,c]+d[b,e]-d[a,b]-d[c,e])/2
def val(A,B):
    lo,hi=1e-9,1e9
    for _ in range(90):
        m=(lo*hi)**.5
        if np.exp(-np.pi*m*A)+np.exp(-np.pi*m*B)>1: lo=m
        else: hi=m
    return lo
rim=[I[0,k] for k in range(n)]+[I[k,n] for k in range(n)]+[I[n,n-k] for k in range(n)]+[I[n-k,0] for k in range(n)]
def quartet(): 
    while True:
        t=np.sort(rng.choice(4*n,4,replace=False))
        if min(np.diff(np.r_[t,t[0]+4*n]))>=5: return t
one=np.ones((n,n)); Y,X=(np.mgrid[:n,:n]+.5)/n; near=lambda t:[(rim[k]%(n+1)/n,rim[k]//(n+1)/n) for k in t]
def discs(t,off):
    m=np.zeros((n,n),bool)
    for _ in range(int(rng.integers(1,5))):
        x,y,r=rng.random(),rng.random(),rng.uniform(.05,.2)
        if off: r=min(r,x-.05,y-.05,.95-x,.95-y)
        if r>.03: m|=(X-x)**2+(Y-y)**2<r*r
    for x,y in near(t): m&=(X-x)**2+(Y-y)**2>.1**2
    return m
single=[9,-9]; out=[0]*3; ends=[-9,9]; seen=0; ex=9; wrong=0; tot=0
for _ in range(120):
    t=quartet(); C=[rim[k] for k in t]; e=Rs(solve(one,C)); ve=val(*e)
    s=np.kron(rng.uniform(1,10,(6,6)) if rng.random()<.5 else rng.choice([1.,10.],(6,6)),np.ones((8,8))); d=solve(s,C); R=Rs(d); m,M=s.min(),s.max()
    a=e[0]/R[0]; single=[min(single[0],a/m),max(single[1],a/M)]; v=val(*R)/ve; out[0]+=not m*(1-1e-3)<=v<=M*(1+1e-3)
    h=discs(t,True); dd=solve(np.where(h,1e-9,s),C); v=val(*Rs(dd))/ve; M1=s[~h].max(); out[1]+=v>M1*(1+1e-3); ends[0]=max(ends[0],v/M1)
    dd=solve(np.where(h,1e9,s),C); v=val(*Rs(dd))/ve; m1=s[~h].min(); out[2]+=v<m1*(1-1e-3); ends[1]=min(ends[1],v/m1)
    ex=min(ex,val(*Rs(solve(np.where(h,1e-9,one),C)))/ve)
    for p in ((0,2,1,3),(0,1,3,2)): tot+=1; wrong+=min(Rs(d,*p))<0
print("1 single value / least spot, smallest %.3f ; single value / best spot, largest %.3f ; v outside %d of 120"%(*single,out[0]))
print("2 uneven sheets: with holes v above M: %d (largest v/M %.3f); with islands v below m: %d (smallest v/m %.3f)"%(out[1],ends[0],out[2],ends[1]))
print("3 even sheet with holes, every spot of material = 1: smallest v %.3f"%ex)
print("5 wrong order: a negative resistance in %d of %d"%(wrong,tot))
def G(a,b): return -(np.log(abs(a-b))+np.log(abs(a-b.conjugate())))/(2*np.pi)
lo=9; hi=0; neg=0; K=20000
for depth in (.01,.1,.3):
    lo=9; hi=0; neg=0
    for _ in range(K):
        x=np.cumsum(rng.uniform(.3,1.5,4)); z=x+1j*depth*rng.random(4)*.3*2
        A=G(z[3],z[0])-G(z[2],z[0])-G(z[3],z[1])+G(z[2],z[1]); B=G(z[0],z[1])-G(z[3],z[1])-G(z[0],z[2])+G(z[3],z[2])
        if min(A,B)<=0: neg+=1; continue
        if max(A,B)>50: continue
        lo=min(lo,v:=val(A,B)); hi=max(hi,v)
    print("4 even half plane, contacts set back by up to %.3f (gaps .3 to 1.5): v from %.4f to %.4f, no value in %d of %d"%(depth*.6,lo,hi,neg,K))
print("seconds",round(time.time()-t0,1))
