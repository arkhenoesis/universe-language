# Light first look. Switch x = 0/1, hidden bit h = 0/1. Leaving rates of the switch: up u_h, down d_h, with u_0 d_0 = u_1 d_1 (the perfect blind spot).
# The hidden bit flips with rates that may depend on x, so a loop can run. Push f: all up rates times e^(f/2), all down rates times e^(-f/2).
# Any system in balance, whatever is hidden, answers by the rule: d<x>/df = variance of x (static), and R(t) = -dC/dt (in time).
import numpy as np
from scipy.linalg import expm
from numpy.linalg import solve
r=np.random.default_rng(1)
def gen(u,d,k,f=0):
    W=np.zeros((4,4))                       # state = 2h+x ; W[to,from]
    for h in(0,1):
        W[2*h+1,2*h]=u[h]*np.exp(f/2);W[2*h,2*h+1]=d[h]*np.exp(-f/2)
        for x in(0,1):W[2*(1-h)+x,2*h+x]=k[h][x]
    return W-np.diag(W.sum(0))
def rest(W):
    A=W.copy();A[-1]=1;return solve(A,np.array([0,0,0,1.]))
X=np.array([0,1,0,1.])
def look(u,d,k):
    W=gen(u,d,k);p=rest(W);J=W[1,0]*p[0]-W[0,1]*p[1]                    # loop current
    heat=sum((W[i,j]*p[j]-W[j,i]*p[i])*np.log(W[i,j]/W[j,i]) for i in range(4) for j in range(i) if W[i,j]>0)
    # arrow in the record: probability of stay-length pairs forwards and backwards, by kernels: K(t)= d-weighted flow; compare P(up, stay s, down, stay t, up) with reverse
    def seq(xs,ts):
        v=p*(X==xs[0])
        for i,t in enumerate(ts):
            m=X==xs[i];G=(W*np.outer(m,m));np.fill_diagonal(G,np.diag(W)*m);v=expm(G*t)@v*m
            if i+1<len(xs):v=(W*np.outer(X==xs[i+1],m))@v
        return v.sum()
    arrow=0
    for _ in range(4):
        n=6;x0=r.integers(2);xs=[(x0+i)%2 for i in range(n)];ts=r.exponential(1,n);a,b=seq(xs,ts),seq(xs[::-1],ts[::-1]);arrow=max(arrow,abs(np.log(a/b)))
    e=1e-4;chi=(X@rest(gen(u,d,k,e))-X@rest(gen(u,d,k,-e)))/(2*e);m=X@p;var=m-m*m
    # in time: step response after t against var - C(t)
    dW=(gen(u,d,k,e)-gen(u,d,k,-e))/(2*e);worst=0
    for t in(.1,.3,1,3,10):
        s=np.linspace(0,t,401);y=np.array([X@expm(W*q)@dW@p for q in s]);resp=np.trapezoid(y,s);C=X@expm(W*t)@(X*p)-m*m;worst=max(worst,abs(resp-(var-C))/var)
    return J,heat,arrow,chi/var,worst
print("              loop current   heat    arrow in record   answer/variance   largest misfit in time")
for name in("blind","blind","blind","blind","blind","balanced","balanced","not blind","not blind"):
    u=np.exp(r.normal(0,1,2));d=np.exp(r.normal(0,1,2));k=np.exp(r.normal(0,1,(2,2)))
    if name=="blind":d[1]=u[0]*d[0]/u[1]
    if name=="balanced":k[1][1]=k[0][1]*k[1][0]*u[0]*d[1]/(k[0][0]*d[0]*u[1])
    print("%-12s %10.4f %9.4f %14.1e %15.4f %18.4f"%((name,)+look(u,d,k)))
