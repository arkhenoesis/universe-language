"""Own full solve of the worker's sheet against the RIGHT side of Conjecture H. Orchestrator; the solver of hall_check.py on a long rectangle.
Rectangle a x 1, contacts in the corners, rho_xx = 1, rho_xy = +t above the middle line, -t below.
H allows 1/v <= 1 + t^2 (c = 0; no other constant c allows less, since the values are +t and -t). Hand limit of the worker: 1/(1 - (2/pi) arctan t)."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.optimize import brentq
def solve(L,N,hfun):
    Nx=int(round(L*N)); i,j=np.meshgrid(np.arange(Nx),np.arange(N),indexing='ij'); i=i.ravel(); j=j.ravel(); n=lambda a,b:a*(N+1)+b
    h=hfun((i+.5)/N,(j+.5)/N); alt=((i+j)%2==0)
    A,B,C,D=n(i,j),n(i+1,j),n(i+1,j+1),n(i,j+1)
    T=np.r_[np.where(alt[:,None],np.c_[A,B,C],np.c_[A,B,D]),np.where(alt[:,None],np.c_[A,C,D],np.c_[B,C,D])]
    H=np.r_[h,h]; X=np.c_[T//(N+1),T%(N+1)].reshape(-1,2,3).transpose(0,2,1)/N
    e=X[:,[2,0,1]]-X[:,[1,2,0]]; ar=.5*(e[:,0,0]*e[:,1,1]-e[:,0,1]*e[:,1,0]); g=np.stack([-e[:,:,1],e[:,:,0]],2)/(2*ar)[:,None,None]
    s=1/(1+H**2); S=np.empty((len(H),2,2)); S[:,0,0]=S[:,1,1]=s; S[:,0,1]=-H*s; S[:,1,0]=H*s
    K=np.einsum('tia,tab,tjb,t->tij',g,S,g,ar); q=(Nx+1)*(N+1)
    M=sp.csc_matrix((K.ravel(),(np.repeat(T,3,1).ravel(),np.tile(T,(1,3)).ravel())),(q,q))
    c=[n(0,0),n(Nx,0),n(Nx,N),n(0,N)]; lu=sl.splu(M[:-1,:-1])
    def V(a,b,p,m):
        r=np.zeros(q); r[c[a]]+=1; r[c[b]]-=1; x=lu.solve(r[:-1]); x+=lu.solve(r[:-1]-M[:-1,:-1]@x); u=np.r_[x,0]; return u[c[p]]-u[c[m]]
    R=((V(0,1,3,2)+V(3,2,0,1))/2,(V(1,2,0,3)+V(0,3,1,2))/2)
    f=lambda v:np.exp(-np.pi*v*max(R))+np.expm1(-np.pi*v*min(R))
    return R,(1/brentq(f,1e-3,1e3,xtol=1e-14) if min(R)>0 else np.nan)
for t in(.1,.5,1,2):
    print('t=%.1f  H allows 1/v <= %.4f   hand limit for endless length %.4f'%(t,1+t*t,1/(1-2/np.pi*np.arctan(t))))
    for L in(1,2,4,6,8):
        out=[]
        for N in(16,32,64):
            if L*N>400: continue
            R0,e0=solve(L,N,lambda x,y:0*x); R,e=solve(L,N,lambda x,y:np.where(y>.5,t,-t)); out.append((e/e0,min(R)))
        print('   length %d: 1/v on finer and finer grids '%L,' '.join('%.4f'%o[0] for o in out),'  R_b %.2e'%out[-1][1])
