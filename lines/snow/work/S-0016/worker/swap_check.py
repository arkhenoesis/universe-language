"""Invented sheets, no measured data. Do the usual checks of a four-contact (van der Pauw) measurement notice an uneven sheet?
Finite elements on a square, tensor conductivity s*[[1,-b],[b,1]]/(1+b^2), b = mobility x field, also uneven.
Contacts 1..4 at the corners. Seeded."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.ndimage import gaussian_filter
from scipy.optimize import brentq
rng=np.random.default_rng(16); N=33
idx=np.arange(N*N).reshape(N,N)
a,b,c,d=idx[:-1,:-1].ravel(),idx[1:,:-1].ravel(),idx[:-1,1:].ravel(),idx[1:,1:].ravel()   # a(0,0) b(1,0) c(0,1) d(1,1)
T=np.r_[np.c_[a,b,c],np.c_[d,c,b]]; G1=np.array([[-1,1,0],[-1,0,1.]]); G2=-G1               # gradients on the two triangles
def table(s,m,B):
    """R[ab,cd] from the 4x4 matrix of potentials"""
    s=np.r_[s,s]; m=np.r_[m,m]*B; n=len(a); K=[]
    for G,sel in ((G1,slice(0,n)),(G2,slice(n,None))):
        S=G.T@G; A=G.T@np.array([[0,-1],[1,0.]])@G
        q=s[sel]/(1+m[sel]**2)/2; K.append(q[:,None,None]*S+(q*m[sel])[:,None,None]*A)
    K=np.concatenate(K); I=np.repeat(T,3,1).ravel(); J=np.tile(T,(1,3)).ravel()
    M=sp.csc_matrix((K.ravel(),(I,J)),shape=(N*N,N*N))[1:,1:]
    cn=[idx[0,0],idx[-1,0],idx[-1,-1],idx[0,-1]]; F=np.zeros((N*N,4))
    for k in range(4): F[cn[k],k]=1
    V=np.zeros((N*N,4)); V[1:]=sl.splu(M).solve(F[1:]); Z=V[cn]
    return lambda i,j,k,l: Z[k-1,i-1]-Z[k-1,j-1]-Z[l-1,i-1]+Z[l-1,j-1]                      # current i->j, voltage k minus l
def vdp(x,y): 
    x,y=abs(x),abs(y); return brentq(lambda r:np.exp(-np.pi*x/r)+np.exp(-np.pi*y/r)-1,1e-9*(x+y),20*(x+y))
def sheet(lc,size):
    f=lambda:(lambda g:(g-g.mean())/g.std())(gaussian_filter(rng.normal(size=(N-1,N-1)),size,mode='nearest'))
    return np.exp(lc*f()).ravel(), np.exp(lc/2*f()).ravel()
def readings(s,m,B,noise,leak=0):
    R=table(s,m,B); q=[(2,1,3,4),(3,2,4,1),(4,3,1,2),(1,4,2,3)]
    v=np.array([R(*k) for k in q])*(1+noise*rng.normal(size=4)); v[2]*=1+leak; return v
gap=lambda x,y:abs(x-y)/((abs(x)+abs(y))/2)
print('A. no noise: largest gap between the two halves over 40 sheets each')
for lc in (0,.5,1,2):
    g0=g1=g2=0; con=[]; ab=[]
    for _ in range(40):
        s,m=sheet(lc,3); con.append(s.max()/s.min()); v=readings(s,m,0,0)
        g0=max(g0,gap(vdp(v[0],v[1]),vdp(v[2],v[3]))); ab.append(max(v[0],v[1])/min(v[0],v[1]))
        P,Q=table(s,m,.5),table(s,m,-.5)
        w=[(P(*k)+Q(*k))/2 for k in ((2,1,3,4),(3,2,4,1),(4,3,1,2),(1,4,2,3))]; g1=max(g1,gap(vdp(w[0],w[1]),vdp(w[2],w[3])))
        h1=(P(1,3,2,4)-Q(1,3,2,4))/2; h2=(P(2,4,1,3)-Q(2,4,1,3))/2; g2=max(g2,abs(h1+h2)/abs(h1))
    print(f' unevenness {lc}: best/worst conductance (median) {np.median(con):.3g}; zero-field gap {g0:.1e}; in field, averaged over +B and -B {g1:.1e}; Hall gap {g2:.1e}; median R_A/R_B {np.median(ab):.2f}')
print('B. with noise: share of sheets sent back by the 10 percent rule (200 each)')
for noise in (.01,.03,.05):
    out=[]
    for lc,leak in ((0,0),(2,0),(0,.3)):
        k=0
        for _ in range(200):
            s,m=sheet(lc,3); v=readings(s,m,0,noise,leak); k+=gap(vdp(v[0],v[1]),vdp(v[2],v[3]))>.1
        out.append(k/200)
    print(f' noise {noise}: even {out[0]:.3f}, very uneven {out[1]:.3f}, even with one bad reading (+30 percent) {out[2]:.3f}')
