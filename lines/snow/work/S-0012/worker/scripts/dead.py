# Part 2: all stays shorter than a dead time are lost. Two ways to join what is left:
#   READING ORDER: the level changes when a long enough stay in the other level BEGINS (the usual rule for channel records).
#   EVEN: a row of short stays between two long ones of different level is shared half and half (the same forwards and backwards).
from bit import *
import sys
r=np.random.default_rng(8)
def join(T,delta,even):
    x=T.T.ravel();lev=np.tile(1-np.arange(T.shape[0])%2,T.shape[1]);e=np.cumsum(x);b=e-x;i=np.flatnonzero(x>=delta);l=lev[i];g=np.flatnonzero(np.r_[True,l[1:]!=l[:-1]]);first=i[g];last=i[np.r_[g[1:]-1,len(i)-1]]
    cut=(e[last[:-1]]+b[first[1:]])/2 if even else b[first[1:]];return np.diff(cut),l[g][1:-1]
def arrow(y,l,c=6):
    "nats per jump from tables of pairs in c x c classes, and its error"
    k=np.empty(len(y),int)
    for v in(0,1):z=y[l==v];k[l==v]=np.searchsorted(np.quantile(z,np.arange(1,c)/c),z)
    up=l[:-1]==1;H=lambda i,a,b:np.bincount(a[i]*c+b[i],minlength=c*c).astype(float);A=H(up,k[:-1],k[1:]);B=H(~up,k[1:],k[:-1]);N=up.sum();f=(c-1)**2;return (((A-B)**2/(A+B)).sum()-f)/N,np.sqrt(2*f)/N
def show(nm,m,ds=(0,.05,.2,.5,1.)):
    T=simulate(m,2000,1000,r);ms=T.mean();print("%-34s heat %.3f"%(nm,m.heat),end=" |")
    for D in ds:
        o=[]
        for even in(1,0):
            y,l=join(T,D*ms,even);o.append("%+.1e"%arrow(y,l)[0])
        print(" %.2f: %s %s"%(D,*o),end=" |")
    print(" kept %.2f, error %.0e"%(len(y)/T.size,arrow(y,l)[1]),flush=True)
print("dead time in mean stays : arrow (nats per jump) with rule EVEN, with READING ORDER")
show("memoryless",M(np.array([1.,1]),np.array([1.,1]),np.ones((2,2))))
show("blind, u 2,1 d 1,2",M(np.array([2.,1]),np.array([1.,2]),np.array([[1,3.],[3,1]])))
show("bursts in balance",M(np.array([20.,.5]),np.array([10.,1]),np.array([[1,1.],[1,1*20*1/(10*.5)]])))
for i in range(9):show("balance, random %d"%i,M(*make(r,True)))
for i in range(9):
    m=M(*make(r))
    while m.heat<.1:m=M(*make(r))
    show("driven, random %d"%i,m)
# memoryless switch, rule READING ORDER: law of the joined stays at 1 above the dead time, as a mixture of falling exponentials?
print("\nmemoryless switch a = b = 1, stays that remain: distance of their law from every mixture of falling exponentials with weights >= 0")
for D in(.05,.2,.5,1.):
    h=D/200;n=int(40/h*max(1,np.exp(D)/2));A=np.empty(n+1);A[0]=1;q=np.exp(-h);S=0.;K=int(round(D/h));ker=np.exp(-h*K)
    for i in range(n):                                                   # A' = -A + S, S(t) = int_0^D A(t-s) e^(-s) ds
        A[i+1]=A[i]+h*(-A[i]+S);S=S*q+h*A[i]*q-(h*ker*A[i-K] if i>=K else 0)
    f=A/A.sum()/h;t=np.arange(n+1)*h;ix=np.unique(np.r_[0:2000:4,np.geomspace(1,n,700).astype(int)]);ix=ix[ix<=n];tt=t[ix];ww=np.gradient(tt);ff=f[ix];ff=ff/(ww@ff);R=np.geomspace(.05,60,90);H=np.exp(-np.outer(tt,R));H/=ww@H;v=np.ones(90)/90
    for _ in range(5000):v=v*(H.T@(ww*ff/(H@v)))**1.8;v/=v.sum()
    d=(ww*ff)@np.log(ff/(H@v))-np.log((H.T@(ww*ff/(H@v))).max());print("  dead time %.2f: at least %.1e nats per stay, stays needed for 3 errors %.0e"%(D,max(d,0),4.5/max(d,1e-12)),flush=True)
