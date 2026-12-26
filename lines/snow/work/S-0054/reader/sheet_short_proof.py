"""Check of a shorter proof for the uneven sheet (two-sided bound).
Strip in stream coordinates (u,w) of the current 1 -> 3: conductance 1 along u, T = sigma^2 along w.
Contact 1 = whole left end, 3 = whole right end, 2 = a node on the lower edge, 4 = a node on the upper edge.
Resistor grid. Claims:
 (I) Ra(T)-Ra(1) = - sum (T-1) * d_w phi12(T) * d_w psi43(1), the same for Rb with phi23, psi14
 (S) every product of the two slopes is > 0
 (D) Ra-Rb does not depend on T
 (B) v (from exp(-pi v Ra)+exp(-pi v Rb)=1) lies between min sigma and max sigma, up to the grid error at T=1
"""
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import splu
from scipy.optimize import brentq
rng=np.random.default_rng(54)
nu,nw=72,19                      # nodes along u (inner) and w
h=1.0/(nw-1)
def nid(i,j): return i*nw+j       # i=0..nu-1, j=0..nw-1
N=nu*nw; A1,A3=N,N+1              # the two end contacts
hu=[];hv=[];hc=[]
for j in range(nw):
    c=0.5 if j in(0,nw-1) else 1.0
    hu.append(A1);hv.append(nid(0,j));hc.append(c)
    for i in range(nu-1): hu.append(nid(i,j));hv.append(nid(i+1,j));hc.append(c)
    hu.append(nid(nu-1,j));hv.append(A3);hc.append(c)
vu=[nid(i,j) for i in range(nu) for j in range(nw-1)]
vv=[nid(i,j+1) for i in range(nu) for j in range(nw-1)]
hu,hv,hc,vu,vv=map(np.array,(hu,hv,hc,vu,vv)); M=N+2
def solver(T):
    a=np.r_[hu,vu];b=np.r_[hv,vv];c=np.r_[hc,T]
    L=sp.coo_matrix((np.r_[c,c,-c,-c],(np.r_[a,b,a,b],np.r_[a,b,b,a])),shape=(M,M)).tocsc()
    keep=np.arange(M-1); lu=splu(L[keep][:,keep])   # contact 3 is grounded
    def s(p,q):
        r=np.zeros(M);r[p]+=1;r[q]-=1
        return np.r_[lu.solve(r[:-1]),0.0]
    return s
def vdp(Ra,Rb): return brentq(lambda v:np.exp(-np.pi*v*Ra)+np.exp(-np.pi*v*Rb)-1,1e-6,1e6)
def field(kind,lo,hi):
    n=len(vu)
    if kind=="noise": return np.exp(rng.uniform(np.log(lo),np.log(hi),n))
    if kind=="two": return np.where(rng.random(n)<rng.random(),lo,hi)
    x=np.repeat(np.arange(nu),nw-1)/nu;y=np.tile(np.arange(nw-1),nu)/(nw-1)
    f=sum(rng.normal()*np.cos(2*np.pi*(rng.uniform(0,4)*x+rng.uniform(0,2)*y+rng.random())) for _ in range(6))
    f=(f-f.min())/(f.max()-f.min()); return lo*(hi/lo)**f
worst_id=0;worst_prod=np.inf;worst_diff=0;up=down=0;out=0;cnt=0;v1=[]
res=[]
one=np.ones(len(vu))
for t in range(300):
    i2,i4=rng.integers(12,nu-12,2); c2,c4=nid(i2,0),nid(i4,nw-1)
    s1=solver(one);psi43=s1(c4,A3);psi14=s1(A1,c4);p12=s1(A1,c2);p23=s1(c2,A3)
    Ra1=p12[c4]-p12[A3];Rb1=p23[A1]-p23[c4]; v0=vdp(Ra1,Rb1); v1.append(v0)
    mode=t%3; lo,hi=[(1,30),(1/30,1),(1/10,10)][mode]
    T=field(["noise","two","smooth"][(t//3)%3],lo,hi)
    s=solver(T);f12=s(A1,c2);f23=s(c2,A3)
    Ra=f12[c4]-f12[A3];Rb=f23[A1]-f23[c4]
    dw=lambda f:f[vv]-f[vu]
    pa=dw(f12)*dw(psi43);pb=dw(f23)*dw(psi14)
    worst_id=max(worst_id,abs(Ra-Ra1+((T-1)*pa).sum()),abs(Rb-Rb1+((T-1)*pb).sum()))
    worst_prod=min(worst_prod,(pa/np.abs(pa).max()).min(),(pb/np.abs(pb).max()).min())
    worst_diff=max(worst_diff,abs((Ra-Rb)-(Ra1-Rb1)))
    if mode==0: up+= (Ra<Ra1 and Rb<Rb1)
    if mode==1: down+= (Ra>Ra1 and Rb>Rb1)
    v=vdp(Ra,Rb); sm,sM=np.sqrt(T.min()),np.sqrt(T.max())
    cnt+=1; out+= not (sm*min(v1)<=v<=sM*max(v1))
print("cases",cnt)
print("(I) largest error of the two identities      %.1e"%worst_id)
print("(S) smallest product of slopes / largest     %.1e  (0 up to rounding, far from the contacts the slopes die out)"%worst_prod)
print("(D) largest change of Ra-Rb                  %.1e"%worst_diff)
print("T>=1: both resistances lower in %d of 100;  T<=1: both higher in %d of 100"%(up,down))
print("grid value of v for the even strip           %.4f to %.4f (exact: 1)"%(min(v1),max(v1)))
print("(B) cases with v outside [min sigma, max sigma]:",out)
