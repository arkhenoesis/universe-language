"""lam2 of the matrix P for n contacts on a mesh sheet, with an error for each case."""
import numpy as np, mpmath as mp
from scipy.optimize import least_squares
from sheet import *
mp.mp.dps=50
def rowscale(P):
    """d with sum_j d_i P_ij d_j = 1, fixed point steps, then Newton in log d"""
    n=len(P); u=-.5*np.log(P.max(1))
    for it in range(3000):
        d=np.exp(u); Q=P*np.outer(d,d); r=Q.sum(1)
        if abs(r-1).max()<1e-14: break
        if abs(r-1).max()<.3: u=u-np.linalg.solve(Q+np.diag(r),r-1)
        else: u=u-.5*np.log(r)
    return np.exp(u)
class Many:
    def __init__(s,P,T,c,hmax=.1,slope=.35,hmin=None,extra=(),rot=0):
        c=list(np.roll(c,rot)); s.c=c; s.n=len(c); s.P0,s.T0=P,T; s.nc=len(T); s.cen=P[T].mean(1); X=P[T]
        s.area=.5*abs((X[:,1,0]-X[:,0,0])*(X[:,2,1]-X[:,0,1])-(X[:,1,1]-X[:,0,1])*(X[:,2,0]-X[:,0,0]))
        size=np.ptp(P,0).max(); D=np.hypot(*(P[c][:,None]-P[c][None]).transpose(2,0,1))/size; near=D[D>0].min()
        s.args=(P,T,c,hmax,slope,extra); g=grade(P,T,c+list(extra),hmax*size,slope,(hmin or min(1e-3,near/20))*size)
        s.m=[Mesh(*g,c)]; s.ev={}; s.pt={}
        for m in s.m: s.fix(m)
    def fix(s,m):
        k=s.c[-1]; o=dissect(m.P,m.T,m.dof,m.n); m.keep=o[o!=k]; m.c=[*s.c[:3],k]      # lu() pins the last contact
    def mesh(s,l):
        while len(s.m)<=l: a=s.m[-1]; b=Mesh(*red(a.P,a.T,a.par),s.c); s.fix(b); s.m.append(b)
        return s.m[l]
    def G(s,sig,l,fields=False):
        """G_ij with the last contact as sink, i,j < n-1"""
        m=s.mesh(l); n=s.n; b=np.zeros((m.n,n-1)); b[s.c[:-1],range(n-1)]=1; b[s.c[-1]]=-1
        U=m.lu(sig)(b); g=U[s.c[:-1]]; g=(g+g.T)/2; return (g,U,m) if fields else g
    def even(s,l):
        if l not in s.ev: s.ev[l]=s.G(np.ones(s.nc),l)
        return s.ev[l]
    def angles(s,l):
        """points on the circle whose chords give the even matrix (levels l-1,l extrapolated)"""
        if l in s.pt: return s.pt[l]
        g=s.even(l)+(s.even(l)-s.even(l-1))/15 if l else s.even(0); n=s.n; I,J=np.triu_indices(n-1,1); y=-2*np.pi*g[I,J]
        # P_ij/(P_ik P_jk) = (1/x_i - 1/x_j)^2 for points x on a line with x_k at infinity: distances add up along the line
        d=np.exp(y/2); D=np.zeros((n-1,n-1)); D[I,J]=d; D=D+D.T; a=int(D.max(1).argmax()); o=np.argsort(D[a]); x=D[a].copy()
        scale=x.max(); x/=scale; f=lambda q:np.log(np.abs((lambda X:X[I]-X[J])(np.r_[q,][np.arange(n-1)])))*2+2*np.log(scale)-y
        r=least_squares(f,x,xtol=1e-15,ftol=1e-15,gtol=1e-15); s.fit=abs(r.fun).max(); s.pt[l]=r.x; return r.x
    def eig(s,x,dG,vec=False):
        """x: even points on the line, dG: G[sigma]-G[1]; last contact at infinity"""
        n=s.n; P=mp.matrix(n,n)
        for i in range(n-1):
            P[i,n-1]=P[n-1,i]=mp.mpf(1)
            for j in range(i): P[i,j]=P[j,i]=(mp.mpf(x[i])-mp.mpf(x[j]))**2*mp.exp(-2*mp.pi*mp.mpf(dG[i,j]))
        d=[mp.mpf(float(q)) for q in rowscale(np.array(P.tolist(),float))]
        for i in range(n):
            for j in range(n): P[i,j]*=d[i]*d[j]
        e,V=mp.eigsy(P); k=sorted(range(n),key=lambda i:-e[i])[1]
        Q=np.array(P.tolist(),float); y=np.array([float(V[i,k]) for i in range(n)]); y/=np.linalg.norm(y)
        return (float(e[k]),y,Q)
    def lam(s,sig,l=1,full=False):
        x=s.angles(l); a=s.G(sig,l-1)-s.even(l-1); b=s.G(sig,l)-s.even(l)
        e,y,Q=s.eig(x,b+(b-a)/15); e1,_,_=s.eig(x,b); e0,_,_=s.eig(x,a)
        dl=max(1e-13,3e-15*(abs(s.even(l)).max()+abs(b).max())); fl=float(2*np.pi*dl*(abs(np.outer(y,y))*Q).sum())
        return dict(lam=e,err=abs(e-e1)+fl,raw=abs(e1-e0),floor=fl)
    def grad(s,sig,l=0):
        """lam2 on one level and its change for each cell"""
        g,U,m=s.G(sig,l,True); e,y,Q=s.eig(s.angles(l),g-s.even(l)); n=s.n; z=np.linalg.solve(np.eye(n)+Q,y*y); Z=np.outer(y,y)-e*(z[:,None]+z[None])   # second part: the scaling moves too
        W=2*np.pi*(Q*Z)[:-1,:-1]; np.fill_diagonal(W,0)
        d=U[m.dof]; d=d-d[:,:1]; Kd=np.einsum('tij,tjk->tik',m.Ke,d)
        # dG_ij = - integral grad u_i grad u_j
        q=np.einsum('tik,kl,til->t',Kd,W,d,optimize=True); return e,np.bincount(m.par,q,s.nc)
def test(s,sig,l=1):
    """frozen rule, points 1 and 2; returns the verdict"""
    r=s.lam(sig,l); v=np.sign(r['lam'])*(abs(r['lam'])>5*r['err'])
    if v>=0: r=s.lam(sig,l+1); v=np.sign(r['lam'])*(abs(r['lam'])>5*r['err'])
    r['verdict']={-1:'holds',0:'unresolved',1:'POSITIVE'}[int(v)]; return r
