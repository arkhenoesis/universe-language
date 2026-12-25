"""Joint gradient search (L-BFGS) for real or complex models of the 3 x 6 x 3 test with failure.
Written new for S-0044; does not use seesaw.py.
Only the two halves held by B matter: a (outer x dp), c (outer x dq) are the pure source states,
A_x = sign(MA_x), C_z = sign(MC_z), B_hb = X^+ X with X = Y (sum Y^+ Y)^(-1/2); outcome 4 = failed.
J = sum_h w_h sum_{b<4} tr B_hb (K_hb - kap/6 rho).   F, P are reported without w for the active settings."""
import numpy as np, time
from scipy.optimize import minimize
PERMS=[(0,1,2),(1,2,0),(2,0,1),(2,1,0),(1,0,2),(0,2,1)]; SGN=[1,1,1,-1,-1,-1]   # first three even
R6=6*6**.5; C0=18-R6; KS=2*R6-18                      # line: F = C0 + KS*P
TT=np.zeros((24,9))
for h in range(6):
    for b in range(4):
        for z in range(3): TT[4*h+b,3*PERMS[h][z]+z]=SGN[h]*(-1)**((b==z+1)+(b==0))
T_=lambda M:np.conj(np.swapaxes(M,-1,-2))
sym=lambda M:(M+T_(M))/2
def sgn(M):
    w,V=np.linalg.eigh(sym(M)); s=np.where(w>=0,1.,-1.)
    return (V*s[...,None,:])@T_(V),(w,V,s)
def sgn_back(G,t):
    w,V,s=t; g=T_(V)@sym(G)@V; d=abs(w)[...,:,None]+abs(w)[...,None,:]+1e-300
    return V@(g*np.where(s[...,:,None]!=s[...,None,:],2/d,0))@T_(V)
class Prob:
    def __init__(s,dp,dq,kap=0.,fail=True,on=range(6),cx=False,oa=None,oc=None,P0=None,mu=0.):
        s.P0,s.mu=P0,mu   # optional: pull P to P0 by the penalty mu (P-P0)^2, to follow the edge at every P
        s.dp,s.dq,s.kap,s.cx=dp,dq,kap,cx; s.on=list(on); s.no=5 if fail else 4; s.n=dp*dq; s.oa=oa or dp; s.oc=oc or dq
        s.tt=TT.reshape(6,4,9)[s.on].reshape(-1,9); m=len(s.on)
        s.sh=[(s.oa,dp),(s.oc,dq),(3,s.oa,s.oa),(3,s.oc,s.oc),(m,s.no,s.n,s.n)]; s.sz=[int(np.prod(q)) for q in s.sh]
    def unpack(s,v):
        if s.cx: k=len(v)//2; v=v[:k]+1j*v[k:]
        out=[];i=0
        for q,z in zip(s.sh,s.sz): out.append(v[i:i+z].reshape(q)); i+=z
        return out
    def pack(s,L):
        v=np.concatenate([np.ravel(x) for x in L]); return np.concatenate([v.real,v.imag]) if s.cx else v
    def parts(s,v):
        a,c,MA,MC,Y=s.unpack(v); na,nc=np.linalg.norm(a),np.linalg.norm(c); a=a/na;c=c/nc
        A,tA=sgn(MA);C,tC=sgn(MC); S=np.einsum('hbij->hij',T_(Y)@Y); w,V=np.linalg.eigh(S)
        return a,c,A,C,Y,na,nc,tA,tC,w,V
    def fg(s,v,grad=True):
        a,c,A,C,Y,na,nc,tA,tC,w,V=s.parts(v); dp,dq,n=s.dp,s.dq,s.n; m=len(s.on)
        R=T_(a)@A@a; Z=T_(c)@C@c; rP=T_(a)@a; rQ=T_(c)@c
        k9=np.einsum('xpr,zqs->xzpqrs',R,Z).reshape(9,-1); rho=np.kron(rP,rQ)
        K=(s.tt@k9).reshape(m,4,n,n)
        r=np.sqrt(np.maximum(w,1e-300)); M=(V/r[:,None,:])@T_(V); X=Y@M[:,None]
        X4=X[:,:4]; B=T_(X4)@X4
        F=np.einsum('hbij,hbji->',B,K).real; P=np.einsum('hbij,ji->',B,rho).real/6; J=F-s.kap*P; kap=s.kap
        if s.P0 is not None: J-=s.mu*(P-s.P0)**2; kap=s.kap+2*s.mu*(P-s.P0)
        D=K-kap/6*rho
        if not grad: return F,P,(a,c,A,C,X,B,rho,K)
        XD=X4@D; gX=np.zeros_like(X); gX[:,:4]=2*XD
        gY=gX@M[:,None]; N=sym(np.einsum('hbij->hij',T_(Y[:,:4])@XD))*2
        g=T_(V)@N@V; g=g*(-1/(r[:,:,None]*r[:,None,:]*(r[:,:,None]+r[:,None,:]))); W=V@g@T_(V)
        gY=gY+2*Y@W[:,None]
        Bt=B.reshape(-1,n*n); G9=(s.tt.T@Bt).reshape(3,3,dp,dq,dp,dq); BS=B.sum((0,1)).reshape(dp,dq,dp,dq)
        # J = sum tr(B (R x Z)); G[p q r s] pairs with R[r p] Z[s q]
        gR=np.einsum('xzpqrs,zsq->xpr',G9,Z,optimize=True); gZ=np.einsum('xzpqrs,xrp->zqs',G9,R,optimize=True)
        gP=-kap/6*np.einsum('pqrs,sq->pr',BS,rQ); gQ=-kap/6*np.einsum('pqrs,rp->qs',BS,rP)
        ga=2*(A@a@sym(gR)).sum(0)+2*a@sym(gP); gc=2*(C@c@sym(gZ)).sum(0)+2*c@sym(gQ)
        ga=(ga-np.vdot(a,ga).real*a)/na; gc=(gc-np.vdot(c,gc).real*c)/nc
        s.gA=a@sym(gR)@T_(a); s.gC=c@sym(gZ)@T_(c)
        return -J,-s.pack([ga,gc,sgn_back(s.gA,tA),sgn_back(s.gC,tC),gY])
    def norm(s,v,flip=True):
        """rescale; put A and C at their exact best for the rest (value cannot fall)"""
        for who in (0,1):
            s.fg(v); a,c,A,C,Y,*_=s.parts(v); _,_,(a,c,A,C,X,*_)=s.fg(v,False)
            if flip:
                e=1e-13
                if who==0: A=np.where(np.ones_like(A.real)>0,sgn(s.gA)[0] if np.linalg.norm(s.gA)>e else A,A)
                else: C=sgn(s.gC)[0] if np.linalg.norm(s.gC)>e else C
            v=s.pack([a,c,A,C,X])
        return v
    def rand(s,rng,proj=False):
        r=lambda q:rng.normal(size=q)+(1j*rng.normal(size=q) if s.cx else 0)
        L=[r(q) for q in s.sh]
        for i in (0,1):
            t=rng.random(); q=s.sh[i]; L[i]=t*L[i]/np.linalg.norm(L[i])+(1-t)*np.eye(*q)/min(q)**.5
        if proj:
            for h in range(len(s.on)):
                Q=np.linalg.qr(r((s.n,s.n)))[0]; lab=rng.integers(0,s.no,s.n)
                for b in range(s.no): L[4][h,b]=(Q*(lab==b))@T_(Q)+.02*L[4][h,b]
        return s.pack(L)
    def solve(s,v,stages=(60,60,60),last=600):
        for it in (*stages,last):
            v=s.norm(v); v=minimize(s.fg,v,jac=True,method='L-BFGS-B',options=dict(maxiter=it,maxfun=2*it,maxcor=20,ftol=1e-14,gtol=1e-9)).x
        F,P,_=s.fg(v,False); return F,P,s.norm(v,False)
def over(F,P): return F-C0-KS*P
