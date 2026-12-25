"""Own check of the digger's counterexample to Conjecture H. Orchestrator. Written without reading the digger's or the
creative researcher's solver. Triangles with linear potentials on an N x N square, contacts at the four corners.
Local resistivity [[1, h],[-h, 1]], conductivity its inverse. R_a, R_b averaged over swapping current and voltage pairs."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.optimize import brentq
def solve(N,hfun):
    i,j=np.meshgrid(np.arange(N),np.arange(N),indexing='ij'); i=i.ravel(); j=j.ravel(); n=lambda a,b:a*(N+1)+b
    h=hfun((i+.5)/N,(j+.5)/N)
    # two triangles per cell, diagonal direction alternating so that the mesh has the symmetry of the square
    alt=((i+j)%2==0)
    A,B,C,D=n(i,j),n(i+1,j),n(i+1,j+1),n(i,j+1)
    T=np.r_[np.where(alt[:,None],np.c_[A,B,C],np.c_[A,B,D]),np.where(alt[:,None],np.c_[A,C,D],np.c_[B,C,D])]
    H=np.r_[h,h]; X=np.c_[T//(N+1),T%(N+1)].reshape(-1,2,3).transpose(0,2,1)/N
    e=X[:,[2,0,1]]-X[:,[1,2,0]]; ar=.5*(e[:,0,0]*e[:,1,1]-e[:,0,1]*e[:,1,0]); g=np.stack([-e[:,:,1],e[:,:,0]],2)/(2*ar)[:,None,None]
    s=1/(1+H**2); S=np.empty((len(H),2,2)); S[:,0,0]=S[:,1,1]=s; S[:,0,1]=-H*s; S[:,1,0]=H*s
    K=np.einsum('tia,tab,tjb,t->tij',g,S,g,ar)
    M=sp.csc_matrix((K.ravel(),(np.repeat(T,3,1).ravel(),np.tile(T,(1,3)).ravel())),((N+1)**2,)*2)
    c=[n(0,0),n(N,0),n(N,N),n(0,N)]; lu=sl.splu(M[:-1,:-1]); q=(N+1)**2
    def V(a,b,p,m):
        r=np.zeros(q); r[c[a]]+=1; r[c[b]]-=1; u=np.r_[lu.solve(r[:-1]),0]; return u[c[p]]-u[c[m]]
    one=(V(0,1,3,2),V(1,2,0,3)); swap=(V(3,2,0,1),V(0,3,1,2))
    v=lambda R:brentq(lambda v:np.exp(-np.pi*v*R[0])+np.exp(-np.pi*v*R[1])-1,1e-6,1e6) if min(R)>0 else float('nan')
    return v(((one[0]+swap[0])/2,(one[1]+swap[1])/2)),v(one),v(swap)
corner=lambda a,w,off=0:(lambda x,y:off+a*np.where((np.minimum(x,1-x)<w)&(np.minimum(y,1-y)<w),np.where((x<.5)==(y<.5),-1.,1.),0.))
print('even sheets, must be 1 after averaging:',[tuple(round(z,5) for z in solve(64,lambda x,y,h=h:h+0*x)) for h in(0,1,4)])
for a in(.25,1,4,16):
    print('pattern a=%g: averaged, one way, swapped'%a,[tuple(round(z,4) for z in solve(N,corner(a,3/8))) for N in(32,64,128)])
print('rho_xy between 1 and 3:',tuple(round(z,4) for z in solve(128,corner(1,3/8,2))))
print('turned sign a=-1:',tuple(round(z,4) for z in solve(128,corner(-1,3/8))))
for w in(.125,.25,.3125,.4375,.5): print('width %.4f, a=1 and 4:'%w,[round(solve(64,corner(a,w))[0],4) for a in(1,4)])
