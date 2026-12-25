"""Check of the exact line in theorem.md, step 4, on resistor strips. Orchestrator, S-0006.
Strip: along-links conduct 1, across-links conduct T (rough, jumps anywhere, also at contacts 2 and 4).
R_a and R_b are 'measured' directly from their definitions, not through p and q.
Tested: D does not move; F(T)-F(1) = -2 sum (T-1) p_w^T q_w^1; signs of p_w, q_w; order of v."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.optimize import brentq
rng=np.random.default_rng(20261225)
def net(T,nx,ny,hx,hy):
    N=nx*ny; idx=np.arange(N).reshape(nx,ny)
    wy=np.full(ny,hy); wy[[0,-1]]/=2; wx=np.full(nx,hx); wx[[0,-1]]/=2
    a=idx[:-1].ravel(); b=idx[1:].ravel(); g=np.tile(wy/hx,(nx-1,1)).ravel()
    c=idx[:,:-1].ravel(); d=idx[:,1:].ravel(); k=(wx[:,None]/hy*T).ravel()
    i=np.r_[a,c]; j=np.r_[b,d]; w=np.r_[g,k]
    L=sp.coo_matrix((np.r_[w,w,-w,-w],(np.r_[i,j,i,j],np.r_[i,j,j,i])),(N,N)).tocsc()
    return idx,wy,wx,L
def run(kind):
    ny=int(rng.integers(9,22)); hy=1/(ny-1); L=rng.uniform(1.5,3); nx=int(round(2*L/hy))+1; hx=2*L/(nx-1)
    i2,i4=rng.integers(nx//4,3*nx//4,2)
    lc=rng.uniform(0,3); b=int(rng.integers(1,5))
    f=np.kron(rng.uniform(0,1,(nx//b+1,ny//b+1)),np.ones((b,b)))[:nx,:ny-1]
    e=rng.integers(0,2,f.shape)*f*lc if kind!='mixed' else (2*f-1)*lc
    T=10**(e if kind!='down' else -e)
    out=[]
    for t in (np.ones_like(T),T):
        idx,wy,wx,Lp=net(t,nx,ny,hx,hy); N=nx*ny
        E=np.zeros((N,4)); E[idx[0],0]=wy; E[idx[i2,-1],1]=1; E[idx[-1],2]=wy; E[idx[i4,0],3]=1
        lu=sl.splu(Lp[1:,1:]); S=lambda s:np.r_[0,lu.solve((E@s)[1:])]
        V=lambda x,s:x@(E@s)
        x12=S(np.array([1,-1,0,0.])); x23=S(np.array([0,1,-1,0.])); x13=S(np.array([1,0,-1,0.]))
        Ra=V(x12,np.array([0,0,-1,1.])); Rb=V(x23,np.array([1,0,0,-1.]))
        D=V(x13,np.array([0,1,0,-1.]))
        # D here is potential(2)-potential(4) = u4-u2, since u is MINUS the potential; the text says u2-u4 = Ra-Rb
        p=S(np.array([.5,0,.5,-1])).reshape(nx,ny); q=S(np.array([-.5,1,-.5,0])).reshape(nx,ny)
        v=brentq(lambda v:np.exp(-np.pi*v*Ra)+np.exp(-np.pi*v*Rb)-1,1e-9,1e9) if min(Ra,Rb)>0 else np.nan
        out.append((Ra,Rb,D,np.diff(p,axis=1)/hy,np.diff(q,axis=1)/hy,v,wx))
    (a0,b0,d0,_,q0,v0,wx),(a,b1,d1,pT,qT,v,_)=out
    pred=-2*np.sum((T-1)*pT*q0*wx[:,None]*hy); act=(a+b1)-(a0+b0)
    s=max(1,abs(act))
    return (abs(act-pred)/s,abs(d1-d0),abs(-d1-(a-b1)),abs(d1-(a-b1)),min(pT.min()/abs(pT).max(),qT.min()/abs(qT).max()),
            v0,v,np.sqrt(T.min()),np.sqrt(T.max()))
for kind in('up','down','mixed'):
    r=np.array([run(kind) for _ in range(150)])
    print(kind,'150 strips  worst: identity %.1e  D moves %.1e  (u2-u4)-(Ra-Rb) %.1e  (with the opposite sign: %.1e)  most negative p_w,q_w (relative) %.1e'%(r[:,0].max(),r[:,1].max(),r[:,2].max(),r[:,3].max(),r[:,4].min()))
    print('   even strip v on these grids %.4f to %.4f; v/v_even below min or above max: %d'%(r[:,5].min(),r[:,5].max(),
      np.sum((r[:,6]/r[:,5]<np.minimum(1,r[:,7])-1e-9)|(r[:,6]/r[:,5]>np.maximum(1,r[:,8])+1e-9))), ' nan:',np.isnan(r[:,6]).sum(),
      ' order wrong:',int(np.sum(r[:,6]<r[:,5]-1e-9)) if kind=='up' else int(np.sum(r[:,6]>r[:,5]+1e-9)) if kind=='down' else '-')
