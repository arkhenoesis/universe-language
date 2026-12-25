# Checks of the proof. Strip 0<v<1, long in u, conductivity 1 along u and w(u,v) across (w = sigma^2). Contact 2 at the bottom, 4 at the top,
# 1 and 3 are the two far ends (current enters evenly). D = shift between 2 and 4.
# (i) Phi := (d13 + d24 - W)/2 is (2/pi) ln(2 cosh(pi D/2)) for w=1.  (ii) p: ends -> 4, q: 2 -> ends: both fall upwards everywhere.
# (iii) so Phi falls when any w rises. (iv) in the square sheet: the same sign, seen with the fields of 1 -> 3.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from sheet import *
r=np.random.default_rng(20261225)
def strip(n,X,w,a,b):                # n cells across, nodes (n+1) x (N+1), w per cell
    N=w.shape[1];I=np.arange((n+1)*(N+1)).reshape(n+1,N+1);H=np.ones((n+1,N));H[[0,-1]]=.5
    V=np.zeros((n,N+1));V[:,:-1]+=w/2;V[:,1:]+=w/2
    i=np.r_[I[:,:-1].ravel(),I[:-1].ravel()];j=np.r_[I[:,1:].ravel(),I[1:].ravel()];g=np.r_[H.ravel(),V.ravel()];M=I.size
    W=sp.coo_matrix((g,(i,j)),(M,M)).tocsr();W=W+W.T;K=(sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc();lu=sl.splu(K[1:,1:])
    e=np.zeros((M,4));e[I[1:-1,0],0]=e[I[1:-1,-1],2]=1/n;e[I[[0,-1],0],0]=e[I[[0,-1],-1],2]=.5/n;e[I[0,a],1]=1;e[I[-1,b],3]=1
    U=np.zeros((M,4));U[1:]=lu.solve(e[1:]);G=e.T@U;E=lambda c:np.array(c)@G@np.array(c)
    Phi=(E([1,0,-1,0])+E([0,1,0,-1])-E([1,-1,1,-1]))/2;dv=lambda c:np.diff((U@np.array(c,float)).reshape(n+1,N+1),axis=0)
    D=(np.array([1,0,-1,0])@G@np.array([0,1,0,-1]));return Phi,abs(D),dv([1,0,1,-2]),dv([-1,2,-1,0])
for n in(8,16,32):
    N=8*n;out=[strip(n,8,np.ones((n,N)),N//2-s*n//4,N//2+s*n//4) for s in(0,1,3)]
    print("even strip n=%d: Phi - (2/pi)ln(2cosh(pi D/2)) for D=%s :"%(n,[round(o[1],3) for o in out]),["%.1e"%(o[0]-2/np.pi*np.log(2*np.cosh(np.pi*o[1]/2))) for o in out])
n,N=12,96;bad=sg=0;least=9;dD=0
for k in range(300):
    a,b=r.integers(24,72,2);K=[2,100,1e6][k%3];w=K**(-r.random((n,N))*(r.random((n,N))<r.random()))
    P0,D0,_,_=strip(n,8,np.ones((n,N)),a,b);P,D,p,q=strip(n,8,w,a,b);bad+=P<P0-1e-9;least=min(least,P-P0);dD=max(dD,abs(D-D0));sg+=max(p.max(),q.max())>1e-8
print("300 uneven strips, w between 1/K and 1 (K up to 1e6): Phi below the even one: %d (least gain %.1e); shift D changed by at most %.0e; wrong sign of a field: %d"%(bad,least,dD,sg))
# square sheet, fields at cell centres
n=96;S=Sheet(n);neg=0;tot=0;mass=0
for k in range(20):
    c=np.kron(np.exp(r.uniform(0,3,(8,8))),np.ones((12,12)));C=[S.node(t) for t in np.sort(r.choice(48,4,replace=False))/12]
    H=np.zeros((n+1,n));H[:-1]+=c/2;H[1:]+=c/2;V=np.zeros((n,n+1));V[:,:-1]+=c/2;V[:,1:]+=c/2;g=np.r_[H.ravel(),V.ravel()];M=(n+1)**2
    W=sp.coo_matrix((g,(S.i,S.j)),(M,M)).tocsr();W=W+W.T;K=(sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc();lu=sl.splu(K[1:,1:])
    def grad(I):
        e=np.zeros(M);e[C]=I;u=np.r_[0,lu.solve(e[1:])].reshape(n+1,n+1);return ((u[:-1,1:]-u[:-1,:-1]+u[1:,1:]-u[1:,:-1])/2,(u[1:,:-1]-u[:-1,:-1]+u[1:,1:]-u[:-1,1:])/2)
    f=grad([1,0,-1,0]);p=grad([1,0,1,-2]);q=grad([-1,2,-1,0]);cr=lambda a:(f[0]*a[1]-f[1]*a[0])
    z=cr(p)*cr(q)/(f[0]**2+f[1]**2);neg+=(z<0).sum();tot+=z.size;mass=max(mass,-z[z<0].sum()/z[z>0].sum() if (z<0).any() else 0)
print("square sheets: cells with the wrong sign %d of %d, their share of the integral at most %.1e (grid effect)"%(neg,tot,mass))
