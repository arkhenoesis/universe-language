# Checks of the two statements in orchestrator/proof.md. States: (h,x), x = switch. W[to,from].
import numpy as np
from scipy.linalg import expm
r=np.random.default_rng(3)
def gen(u,d,K,f=0.,a=None):
    "K[x][to,from] = hidden flips while the switch is at x; a[h] = share of the push in the up rate"
    n=len(u);a=np.full(n,.5) if a is None else a;W=np.zeros((2*n,2*n))
    for h in range(n):
        W[2*h+1,2*h]=u[h]*np.exp(a[h]*f);W[2*h,2*h+1]=d[h]*np.exp(-(1-a[h])*f)
        for g in range(n):
            if g!=h:
                for x in(0,1):W[2*g+x,2*h+x]=K[x][g,h]
    return W-np.diag(W.sum(0))
def rest(W):
    A=W.copy();A[-1]=1;b=np.zeros(len(W));b[-1]=1;return np.linalg.solve(A,b)
def heat(W,p):
    n=len(W);return sum((W[i,j]*p[j]-W[j,i]*p[i])*np.log(W[i,j]/W[j,i]) for i in range(n) for j in range(i) if W[i,j]>0 and W[j,i]>0)
# 1. two hidden states, equal products, any split of the push in each hidden state: misfit m(t) = R(t)+C'(t); claim m(0) = J(a0-a1), and if a0 = a1 = a: m'(0) = -J[a(u0-u1)-(1-a)(d0-d1)], never 0
bad=0;low=9;err=0
for i in range(20000):
    u=np.exp(r.normal(0,1.5,2));d=np.array([np.exp(r.normal(0,1.5)),0]);d[1]=u[0]*d[0]/u[1];K=np.exp(r.normal(0,1.5,(2,2,2)))
    a=np.full(2,r.random()) if i%2 else r.random(2);W=gen(u,d,K);p=rest(W);X=np.array([0,1,0,1.]);J=u[0]*p[0]-d[0]*p[1]
    e=1e-5;dW=(gen(u,d,K,e,a)-gen(u,d,K,-e,a))/(2*e);y=dW@p;m0=X@y+X@W@(X*p);m1=X@W@y+X@W@W@(X*p)
    t0=J*(a[0]-a[1]);t1=-J*(a[0]*(u[0]-u[1])-(1-a[0])*(d[0]-d[1]))
    err=max(err,abs(m0-t0)/(abs(X@W@(X*p))),abs(m1-t1)/(abs(X@W@W@(X*p))) if i%2 else 0)
    if abs(J)>1e-9:
        if i%2 and t1==0:bad+=1
        if i%2:low=min(low,abs(t1/J)/(abs(u[0]-u[1])*a[0]+abs(d[0]-d[1])*(1-a[0])))
print("two hidden states, 20000 cases: formula against numbers, largest relative gap %.1e ; no exception: %s ; |slope/J| over the sum of the two parts, least: %.6f (1 = both parts always have one sign)"%(err,bad==0,low))
# 2. three hidden states A,B,C. A and B: same up and down rates, same flip rate to C. Twin: one state AB, two hidden states, in balance.
def ring(ab,ba,out,ca,cb):return np.array([[0,ba,ca],[ab,0,cb],[out,out,0.]])
def law(W,X,xs,ts,Ws):
    v=rest(W)*(X==xs[0]);L=0
    for i,t in enumerate(ts):
        G=Ws[i];m=X==xs[i];S=G*np.outer(m,m);v=expm(S*t)@(v*m)
        if i+1<len(xs):v=(G*np.outer(X==xs[i+1],m))@v
        s=v.sum();L+=np.log(s);v/=s
    return L
u3,d3=np.array([1,1,4.]),np.array([2,2,8.]);out,ca,cb=.5,2.,.01;K3=[ring(20,1,out,ca,cb)]*2   # same ratio up/down everywhere, so the twin is in balance (a first version had unequal ratios: twin heat 0.36)
u2,d2=u3[1:],d3[1:];K2=[np.array([[0,ca+cb],[out,0]])]*2
W3,W2=gen(u3,d3,K3),gen(u2,d2,K2);X3,X2=np.array([0,1]*3),np.array([0,1]*2);p3=rest(W3)
print("ring: heat %.3f ; twin: heat %.1e"%(heat(W3,p3),heat(W2,rest(W2))))
g=0
for _ in range(300):
    n=12;x0=r.integers(2);xs=[(x0+i)%2 for i in range(n)];ts=r.exponential(1,n);F=r.normal(0,2,n);a=r.random(2)          # a new strong push in every stay
    g=max(g,abs(law(W3,X3,xs,ts,[gen(u3,d3,K3,f,np.array([a[0],a[0],a[1]])) for f in F])-law(W2,X2,xs,ts,[gen(u2,d2,K2,f,a) for f in F])))
print("300 records of 12 stays with a new strong push in every stay: largest difference in ln(chance) between ring and twin %.1e"%g)
for q in (1,10,100,1000):
    K=[ring(20*q,q,out,ca+cb-cb/q,cb/q)]*2;W=gen(u3,d3,K);p=rest(W);print("drive x%d: heat %.2f"%(q,heat(W,p)),"; same twin, difference %.1e"%max(abs(law(W,X3,[0,1,0,1,0],t,[W]*5)-law(W2,X2,[0,1,0,1,0],t,[W2]*5)) for t in r.exponential(1,(50,5))) )
