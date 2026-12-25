# Light trial. Four rings of three: 12 equal free bodies, ring axes along the space diagonals. Full pulls, no averaging.
# h = tide of all / tide of one body (mean square over a window). kick = size of random errors in places (speeds exact for a circle).
import sys,time
import numpy as np
from scipy.integrate import solve_ivp
from hold_itself import group,frame,full
def run(p,mu,kick,rounds,seed=1,cube=0,n=40):
    G=group(cube);N=len(G);a,b=frame(np.array(p,float));r=np.random.default_rng(seed)
    x=np.array([g@a for g in G])+kick*r.normal(size=(N,3));v=np.array([g@b for g in G])
    def f(t,y):
        x=y[:3*N].reshape(N,3);d=x[None]-x[:,None];r2=(d**2).sum(2)+np.eye(N);R3=(x**2).sum(1)[:,None]**1.5
        A=mu*(d/r2[:,:,None]**1.5).sum(1)-x/R3-mu*(x/R3).sum(0);return np.r_[y[3*N:],A.ravel()]
    te=2*np.pi*np.concatenate([np.linspace(q*.8,q,n) for q in rounds]);te=np.sort(te)
    s=solve_ivp(f,(0,te[-1]),np.r_[x.ravel(),v.ravel()],method='DOP853',rtol=1e-11,atol=1e-13,t_eval=te)
    X=s.y[:3*N].T.reshape(-1,N,3);R=np.linalg.norm(X,axis=2);U=X/R[...,None]
    T=np.einsum('ti,tij,tik->tjk',R**-3,U,U)*3;T-=np.eye(3)*np.trace(T,axis1=1,axis2=2)[:,None,None]/3
    h=np.sqrt((T**2).sum((1,2))/6);out=[]
    for q in rounds:k=(s.t>=2*np.pi*q*.8-1e-9)&(s.t<=2*np.pi*q+1e-9);out.append(np.sqrt((h[k]**2).mean()) if k.sum()==n else np.nan)
    return out
if __name__=="__main__":
    P=(1,1,1);H,g,dm=full(group(0),np.array(P));w=np.linalg.eigvalsh(H);print("four rings of three: least distance %.3f, curvatures"%dm,np.round(w,2))
    x0=np.array([.3,.5,.81]);x0/=np.linalg.norm(x0);v0=np.cross(x0,[.6,-.2,.7]);H,g,dm=full(group(0),np.cross(x0,v0));print("start of the digger: least distance %.3f, curvatures from %.2f to %.2f"%(dm,*np.linalg.eigvalsh(H)[[0,-1]]))
    rounds=[1,3,10,30,100];print("h after rounds",rounds)
    for mu,k in((0,1e-4),(1e-5,1e-4),(1e-4,1e-4),(1e-3,1e-4),(1e-3,1e-5),(3e-3,1e-5)):
        t=time.time();print("mass %.0e error %.0e:"%(mu,k)," ".join("%.1e"%v for v in run(P,mu,k,rounds)),"  (%.0f s)"%(time.time()-t),flush=True)
