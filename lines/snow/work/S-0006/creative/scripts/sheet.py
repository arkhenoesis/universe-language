# Square sheet, one conductivity per cell, linear finite elements on right triangles (a flat network by itself:
# link = mean of the two cells beside it, half a cell on the rim). value() = van der Pauw conductance, 1 for an even sheet of conductance 1.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def value(xA,xB):                      # xA=S13|24 - S12|34 , xB=S13|24 - S14|23 ; contacts 1,2,3,4 in order round the rim
    lo,hi=1e-12,1e12
    f=lambda q:np.exp(-q*np.pi/2*xA)+np.exp(-q*np.pi/2*xB)-1
    if min(xA,xB)<=0:return np.inf
    for _ in range(120):
        m=(lo*hi)**.5
        if f(m)>0:lo=m
        else:hi=m
    return (lo*hi)**.5
class Sheet:
    def __init__(s,n):
        s.n=n;I=np.arange((n+1)**2).reshape(n+1,n+1);s.I=I      # I[row y, column x]
        s.h=(I[:,:-1].ravel(),I[:,1:].ravel());s.v=(I[:-1].ravel(),I[1:].ravel())
        s.i=np.r_[s.h[0],s.v[0]];s.j=np.r_[s.h[1],s.v[1]]
    def solve(s,c,C,grad=False):       # c[n,n] cells, C four nodes in order round the rim
        n=s.n;H=np.zeros((n+1,n));H[:-1]+=c/2;H[1:]+=c/2;V=np.zeros((n,n+1));V[:,:-1]+=c/2;V[:,1:]+=c/2
        g=np.r_[H.ravel(),V.ravel()];M=(n+1)**2;W=sp.coo_matrix((g,(s.i,s.j)),(M,M)).tocsr();W=W+W.T
        K=(sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc();lu=sl.splu(K[1:,1:],permc_spec="MMD_AT_PLUS_A",options=dict(SymmetricMode=True))
        B=np.zeros((M,4));B[C,range(4)]=1;U=np.zeros((M,4));U[1:]=lu.solve(B[1:]);G=U[C];d=lambda a,b:G[a,a]+G[b,b]-G[a,b]-G[b,a]
        S1,S2,S3=d(0,2)+d(1,3),d(0,1)+d(2,3),d(1,2)+d(3,0);q=value(S1-S2,S1-S3)
        if not grad:return q
        E=[U[s.j,k]-U[s.i,k] for k in range(4)];D=lambda a,b:(E[a]-E[b])**2
        k=q*np.pi/2;a,b=S1-S2,S1-S3;ea,eb=np.exp(-k*a),np.exp(-k*b)
        d1=D(0,2)+D(1,3);da=-(d1-D(0,1)-D(2,3));db=-(d1-D(1,2)-D(3,0))
        ge=-q*(ea*da+eb*db)/(a*ea+b*eb);gh=ge[:n*(n+1)].reshape(n+1,n);gv=ge[n*(n+1):].reshape(n,n+1)
        return q,(gh[:-1]+gh[1:]+gv[:,:-1]+gv[:,1:])/2
    def node(s,t):                     # t in [0,4): place on the rim, bottom, right, top, left
        n=s.n;k,f=int(t)%4,t-int(t);p=int(round(f*n))
        return [s.I[0,p],s.I[p,n],s.I[n,n-p],s.I[n-p,0]][k]
