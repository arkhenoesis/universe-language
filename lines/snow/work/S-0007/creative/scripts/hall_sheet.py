# Uneven sheet in a magnetic field: A = [[s,h],[-h,s]] per cell, linear elements on triangles. v from the two van der Pauw resistances.
# Guess: least of s' <= v <= largest of 1/rho_xx, where s'=rho_xx/(rho_xx^2+(rho_xy-c)^2) for any fixed c.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
r=np.random.default_rng(20261225)
def value(a,b):
    if min(a,b)<=0:return np.nan
    lo,hi=1e-9,1e9
    for _ in range(100):
        m=(lo*hi)**.5
        if np.exp(-np.pi*m*a)+np.exp(-np.pi*m*b)>1:lo=m
        else:hi=m
    return lo
def vdp(s,h,C):
    n=len(s);I=np.arange((n+1)**2).reshape(n+1,n+1);a,b,c,d=I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,1:].ravel(),I[1:,:-1].ravel();S,H=s.ravel(),h.ravel();R,Q,V=[],[],[]
    def add(i,j,v):R.append(i);Q.append(j);V.append(v)
    for T in((a,b,d),(c,d,b)):
        p,q,t=T                     # right angle at p; ccw
        for i,j in((p,q),(p,t)):add(i,j,-S/2);add(j,i,-S/2);add(i,i,S/2);add(j,j,S/2)
        for i,j in((p,q),(q,t),(t,p)):add(i,j,H/2);add(j,i,-H/2)
    M=(n+1)**2;K=sp.coo_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(Q))),(M,M)).tocsc();lu=sl.splu(K[1:,1:])
    B=np.zeros((M,4));B[C,range(4)]=1;U=np.zeros((M,4));U[1:]=lu.solve(B[1:]-0);G=U[C]
    # current in at i out at j needs total zero: use differences of columns (node 0 is ground; its return current cancels)
    f=lambda i,j,k,l:(G[k,i]-G[k,j])-(G[l,i]-G[l,j]);return value(f(0,1,3,2),f(1,2,0,3))
def node(n,t):
    I=np.arange((n+1)**2).reshape(n+1,n+1);k=int(t);p=int(round((t-k)*n));return [I[0,p],I[p,n],I[n,n-p],I[n-p,0]][k]
if __name__=="__main__":
    for n in(24,48,96):print("even sheet, s=1, n=%d: h=0, 1, 5:"%n,[round(vdp(np.ones((n,n)),np.full((n,n),float(h)),[node(n,t) for t in(.25,1.25,2.75,3.5)]),5) for h in(0,1,5)],"expect 1, 2, 26")
    def bounds(s,h):
        D=s*s+h*h;rx,ry=s/D,-h/D;cs=np.linspace(ry.min()-1e-9,ry.max()+1e-9,81);return max((rx/(rx**2+(ry-c)**2)).min() for c in cs),(1/rx).max()
    k=6;f=8;up=dn=0;wu=wd=-9;sym=0
    for i in range(400):
        rx=np.exp(r.uniform(-1,1,(k,k))*r.choice([0,1]));ry=r.uniform(-1,1,(k,k))*10**r.uniform(-1,1);D=rx**2+ry**2;s,h=rx/D,-ry/D
        C=[node(k*f,t) for t in np.sort(r.choice(4*k*4,4,replace=False))/(4*k)];o=np.ones((f,f));v=vdp(np.kron(s,o),np.kron(h,o),C);lo,hi=bounds(s,h);sym+=np.isnan(v)
        if np.isnan(v):continue
        wu=max(wu,v/hi-1);wd=max(wd,1-v/lo);up+=v>hi*1.01;dn+=v<lo*.99
    print("400 uneven sheets in a field: no value %d ; v above the upper guess %d (worst %+.3f), below the lower guess %d (worst %+.3f)"%(sym,up,wu,dn,wd))
