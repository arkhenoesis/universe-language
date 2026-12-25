# For four contacts: S = sums of two-point resistances for the three pairings. L solves e^(L Smax) = e^(L Smid) + e^(L Smin).
# Flat sheet, contacts on the rim: L = pi/2 in units of 1/sheet resistance (van der Pauw). Printed: L/(pi/2), 1 = flat sheet.
# Tree: infinite. Networks: square lattice sheets, 16 contacts evenly on the rim.
import numpy as np, itertools
import scipy.sparse as sp, scipy.sparse.linalg as sl
rng=np.random.default_rng(20261225);N=61
def solve(gx,gy,layers=1,gz=1.):
    n=N*N*layers;I=np.arange(n).reshape(layers,N,N);r=[];c=[];g=[]
    def add(a,b,w):
        r.append(a.ravel());c.append(b.ravel());g.append(np.broadcast_to(w,a.shape).ravel())
    add(I[:,:,:-1],I[:,:,1:],gx);add(I[:,:-1],I[:,1:],gy)
    if layers>1:add(I[:-1],I[1:],gz)
    r,c,g=map(np.concatenate,(r,c,g));W=sp.coo_matrix((g,(r,c)),(n,n));W=W+W.T
    Lp=sp.diags(np.asarray(W.sum(1)).ravel())-W;rim=[I[0,0,k] for k in range(N-1)]+[I[0,k,N-1] for k in range(N-1)]+[I[0,N-1,k] for k in range(N-1,0,-1)]+[I[0,k,0] for k in range(N-1,0,-1)]
    C=[rim[int((i+.5)*len(rim)/16)] for i in range(16)]
    lu=sl.splu((Lp+sp.coo_matrix(([1e-3],([n//2],[n//2])),(n,n))).tocsc())
    B=np.zeros((n,16));B[C,range(16)]=1;G=lu.solve(B)[C];d=np.diag(G);return d[:,None]+d[None]-2*G
def number(D):
    out=[]
    for a,b,c,d in itertools.combinations(range(16),4):
        if min(b-a,c-b,d-c,16+a-d)<2: continue
        s=np.sort([D[a,b]+D[c,d],D[a,c]+D[b,d],D[a,d]+D[b,c]])[::-1];x,y=s[0]-s[1],s[0]-s[2]
        lo,hi=1e-6,1e6
        for _ in range(100):
            m=(lo*hi)**.5
            if np.exp(-m*x)+np.exp(-m*y)>1:lo=m
            else:hi=m
        out.append(lo/(np.pi/2))
    return np.percentile(out,[0,10,50,90,100]).round(3)
one=np.ones;gx=one((1,N,N-1));gy=one((1,N-1,N))
def disc(v,x0,y0,R):
    a,b=gx.copy(),gy.copy();Y,X=np.mgrid[:N,:N]
    a[0][(X[:,:-1]+.5-x0)**2+(Y[:,:-1]-y0)**2<R*R]=v;b[0][(X[:-1]-x0)**2+(Y[:-1]+.5-y0)**2<R*R]=v;return a,b
print("all quartets of 16 rim contacts, neighbours left out: least, 10%, median, 90%, most")
print("plain sheet              ",number(solve(gx,gy)))
for nm,v in(("insulating disc",1e-6),("metal disc",1e6)):
    for x0,y0,R in((30,30,12),(30,18,9)):print("%-16s R=%2d at %d,%d"%(nm,R,x0,y0),number(solve(*disc(v,x0,y0,R))))
print("thick block, 15 layers (sheet resistance 1/15)",(number(solve(one((15,N,N-1)),one((15,N-1,N)),15))/15).round(3))
for w in(1,3,6,10):print("random sheet, ln g uniform +-%d"%w,number(solve(np.exp(rng.uniform(-w,w,gx.shape)),np.exp(rng.uniform(-w,w,gy.shape)))))
