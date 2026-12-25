# Does the curvature limit survive nested sums? Danger: a tiny turn e^(-t q) after a sum, then doubling the distance.
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from curvature_sum import *
mp.dps=1500
def show(name,f,zipval):
    print(name,"zip:",zipval,"|",*["t=%d: %s"%(t,mp.nstr(f(t)[0],5)) for t in(10,30,100,300)])
a=lambda r:(mpf(r)/10,mpf(0)); b=(mpf(6)/10,2*pi/3)
show("(a1+b.6)",lambda t:add(a(10),b,t),0.4)
show("(a1+b.6)+a1",lambda t:add(add(a(10),b,t),a(10),t),1.4)
show("((a1+b.6)+a1)+a2",lambda t:add(add(add(a(10),b,t),a(10),t),a(20),t),3.4)
show("(a.4+a1)+a2, no b",lambda t:add(add(a(4),a(10),t),a(20),t),3.4)
# repaired version: keep the crowd, take its mean (least sum of squared distances), no doubling
import numpy as np
def frechet(v,t):
    # all points in the plane, common factor removed for stability: minimise along polar grid by descent in mp-free floats
    from math import cosh,sinh,acosh,cos,sin,pi,log,exp
    pts=[(r,th) for r,th in v]
    def d(r,th,s,ph):
        # stable hyperbolic distance for large t
        R,S=t*r,t*s;h=sin((th-ph)/2)**2
        x=2*(sinh((R-S)/2)**2+h*sinh(R)*sinh(S))   # cosh d - 1
        return (log(1+x+(x*(x+2))**.5))/t
    f=lambda r,th:sum(d(r,th,*p)**2 for p in pts)
    best=min((f(r,th),r,th) for r in np.linspace(0,1.2,121) for th in np.linspace(0,2*pi,61))
    F,r,th=best;s=.02;rng=np.random.default_rng(1)
    for _ in range(20000):
        q=abs(r+s*rng.normal());p=th+s*10*rng.normal();g=f(q,p)
        if g<F:F,r,th,s=g,q,p,s*1.2
        else:s=max(1e-9,s*.98)
    return r
for v in([(1,0),(.6,2*np.pi/3),(.2,4*np.pi/3)],[(1,0),(.9,0),(.6,2*np.pi/3),(.5,4*np.pi/3)],[(1,0),(.9,2*np.pi/3),(.8,4*np.pi/3)]):
    w={}
    for r,th in v:w[th]=w.get(th,0)+r
    Q=max(0,2*max(w.values())-sum(w.values()))/len(v)
    print("crowd mean, zip rest/N %.4f"%Q,*["t=%d: %.4f"%(t,frechet(v,t)) for t in(1,10,50,150)])
