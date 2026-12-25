# My own check of three examples of worker/push.md, written from the text alone. State = 2h+x. W[to,from].
import numpy as np
from scipy.linalg import expm
def gen(u,d,o0,o1,f=0,a=(.5,.5),g=(0,0)):
    "o0[x], o1[x]: flips out of h=0, h=1 while the switch is at x; g[x]: side effect of the push on both flips at x"
    W=np.zeros((4,4))
    for h in(0,1):W[2*h+1,2*h]=u[h]*np.exp(a[h]*f);W[2*h,2*h+1]=d[h]*np.exp(-(1-a[h])*f)
    for x in(0,1):W[2+x,x]=o0[x]*np.exp(g[x]*f);W[x,2+x]=o1[x]*np.exp(g[x]*f)
    return W-np.diag(W.sum(0))
def rest(W):A=W.copy();A[-1]=1;return np.linalg.solve(A,[0,0,0,1.])
X=np.array([0,1,0,1.])
def look(u,d,o0,o1,**k):
    W=gen(u,d,o0,o1);p=rest(W);J=u[0]*p[0]-d[0]*p[1];v=X@p-(X@p)**2
    heat=sum((W[i,j]*p[j]-W[j,i]*p[i])*np.log(W[i,j]/W[j,i]) for i in range(4) for j in range(i) if W[i,j]>0);ev=sum(u[h]*p[2*h]+d[h]*p[2*h+1] for h in(0,1))
    e=1e-5;y=(gen(u,d,o0,o1,e,**k)-gen(u,d,o0,o1,-e,**k))@p/(2*e);D=W@(X*p)
    m=[X@expm(W*t)@(y+D) for t in np.r_[0,np.logspace(-5,2,120)]]
    # integral of the misfit (answer to a steady push against the variance), largest over time
    A=[np.trapezoid([X@expm(W*s)@(y+D) for s in np.linspace(0,T,400)],np.linspace(0,T,400)) for T in(3/max(map(max,(u,d,o0,o1))),1,5)]
    return J,heat,heat/ev,max(map(abs,m)),max(map(abs,A))/v
print("hole, push with side effect g=(1,0):   J %.4f heat %.3f per event %.3f  misfit %.1e  steady %.1e"%look((2,1),(1,2),(1,3),(3,1),a=(.5,.5),g=(1,0)))
print("same engine, no side effect:           J %.4f heat %.3f per event %.3f  misfit %.1e  steady %.1e"%look((2,1),(1,2),(1,3),(3,1)))
print("useless push (all leaving rates of a visible state by one factor): J %.4f heat %.3f per event %.3f  misfit %.1e  steady %.1e"%look((2,.3),(1,5),(1,3),(.2,4),a=(.4,.4),g=(.4,-.6)))
for s in(1,10,100,1000):print("fast hidden flips x%d: heat per event %.3f, steady misfit %.1e"%((s,)+look((2,1),(1,2),(1*s,3*s),(3*s,1*s))[2::2]))
# no arrow needs equal products: difference of the densities of down-up-down and up-down-up in one instant
r=np.random.default_rng(8);g=0
for _ in range(3000):
    u,d,a,b=np.exp(r.normal(0,1,(4,2)));p=rest(gen(u,d,a,b));J=u[0]*p[0]-d[0]*p[1]
    g=max(g,abs(sum(p[2*h+1]*d[h]**2*u[h]-p[2*h]*u[h]**2*d[h] for h in(0,1))+J*(u[0]*d[0]-u[1]*d[1])))
print("three jumps in one instant, 3000 machines, largest gap %.1e"%g)
