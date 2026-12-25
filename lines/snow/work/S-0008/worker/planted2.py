# Planted tables for plan_v4: how to put a table into a family and what the climb is asked for.
import numpy as np
from climb import *
SLACK=.2;FREE=-1e3
def target(F,x,pairs):
    "ask: in the planted pairs every weight at least 80 % of the planted one (0 stays 0); the other pairs are free"
    w=weights(F,x)[0].reshape(3,7);b=np.full((3,7),FREE)
    for q in pairs:v=np.where(np.abs(w[q])<1e-9,0,w[q]);b[q]=v-SLACK*np.abs(v)
    return b.ravel()
def swallow(p,q,flip,perm):
    k=np.array([[0,q,1-q],[1-p,p,0],[0,0,0]],float)
    if flip:k=k[:,::-1]
    return F2l(),k[perm].ravel(),(0,1,2)
def own(a,b):                                  # A = 1 + a/t, B = 1 + b/(t-1), t0 at infinity: places, residues
    return np.array([0.,1.]),np.array([[a,0],[0,b]],float)
def shared(p,q,al,be):                         # AB = g + al A + be B + p A^2 + q B^2, lines through (1,1); t0 goes to infinity
    u,v=2*p+al-1,2*q+be-1;m0=-u/v;ro=np.roots([q,-1,p]).real;T=1/(ro-m0)
    f=lambda t:(lambda m:-(u+v*m)/(p-m+q*m*m))(m0+1/t)
    z=np.array([2.,3.])*(1+np.abs(T).max());M=1/(z[:,None]-T);rA=np.linalg.solve(M,f(z));rB=np.linalg.solve(M,f(z)*(m0+1/z));return T,np.stack([rA,rB])
def into_F1r(T,R,places,px,rC,perm,i,j):
    "two-kind table to places i, j of (0,1,p) by the map of the line that keeps infinity; third kind C with residues rC"
    P=np.array([0,1,px]);lam=(P[j]-P[i])/(T[1]-T[0]);Z=np.zeros((3,3));Z[0,[i,j]]=R[0]*lam;Z[1,[i,j]]=R[1]*lam;Z[2]=rC
    pos=[perm.index(0),perm.index(1)];pr=PAIRS.index(tuple(sorted(pos)));return F1r(),np.r_[px,Z[perm].ravel()],(pr,)
def into_F2h(T,R,tau,sC,perm):
    "poles to 0 and infinity, t0 to tau, by a map of the line; A, B constant on the line, C = 1 on the hyperbola"
    t=np.array([.7,-1.3,2.1]);u=(T[0]-t/tau*T[1])/(1-t/tau);k=np.zeros((3,3));k[2,1]=1
    for K in range(2):k[K]=np.linalg.solve(np.stack([1/t,1+0*t,t],1),1+R[K,0]/(u-T[0])+R[K,1]/(u-T[1]))
    pr=PAIRS.index(tuple(sorted([perm.index(0),perm.index(1)])));l=np.array([0,0,sC])
    return F2h(),np.r_[tau,np.stack([k[:,0],k[:,2],l],1)[perm].ravel()],(pr,)
def hunt(F,b,r,n,face_every=2,first=True,ask=None):
    "n starts, every second one on a face; ask: positions of the weights of 0 whose wish is drawn anew. Returns start numbers that arrive"
    hits=[];S=[]
    for z in range(n):
        E=F.face(r) if z%face_every else ();bb=b.copy()
        if ask is not None:bb[list(ask)]=10**r.uniform(-3,-.5,len(ask))
        x,s=climb(F,start(F,r,E),bb,E)
        if s<-1e-9 and len(E):x,s=climb(F,x,bb)
        S.append((s,x))
        if s>=-1e-9 and cond(F,x)<=1e8:
            hits.append(z)
            if first:break
    return hits,S
