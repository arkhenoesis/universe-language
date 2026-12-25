# How wrong is the solver? Exact case: left half conductance 1, right half s. Map the square to the upper half plane by sn;
# the middle line becomes the upward axis, and image charges solve that case exactly.
import numpy as np
from scipy.special import ellipk,ellipj
from scipy.optimize import brentq
from sheet import *
m=brentq(lambda m:ellipk(1-m)-2*ellipk(m),1e-6,.5);K,K1=ellipk(m),ellipk(1-m)
def rim(t):                           # rim place -> point on the real axis (sn on the four sides)
    k,f=int(t),t-int(t);n=lambda u,mm:ellipj(u,mm)
    if k==0:return n(-K+2*K*f,m)[0]
    if k==2:
        s=n(K-2*K*f,m)[0];return 1/(np.sqrt(m)*s) if s else np.inf
    y=K1*f if k==1 else K1*(1-f);d=n(y,1-m)[2];return (1 if k==1 else -1)/d
def exactG(x,y,s):                    # potential at x, current in at y (constants drop out)
    if x*y<0:return -2/(1+s)/np.pi*np.log(abs(x-y))
    c,k=(s,(s-1)/(s+1)) if x>0 else (1,(1-s)/(s+1));return -(np.log(abs(x-y))+k*np.log(abs(x+y)))/np.pi/c
def exact(x,s):
    V=lambda a,b,c,d:exactG(c,a,s)-exactG(c,b,s)-exactG(d,a,s)+exactG(d,b,s)
    # S13|24-S12|34 = 2*(voltage 4-3... ) written with G only
    g=lambda a,b:exactG(x[a],x[b],s);A=2*(g(0,1)+g(2,3)-g(0,2)-g(1,3));B=2*(g(1,2)+g(0,3)-g(0,2)-g(1,3));return value(A,B)
if __name__=="__main__":
    Q=[(.25,1.25,2.75,3.5),(.125,.375,1.5,2.25),(.25,.625,.875,3.75)]
    for s in(1,10,1e4):
        for q in Q:
            r=[]
            for n in(16,32,64,128,256):
                S=Sheet(n);c=np.ones((n,n));c[:,n//2:]=s;r.append(S.solve(c,[S.node(t) for t in q]))
            e=exact([rim(t) for t in q],s);print("s=%-6g contacts %s exact %.6f  error at n=16..256:"%(s,q,e),["%.1e"%(v/e-1) for v in r])
