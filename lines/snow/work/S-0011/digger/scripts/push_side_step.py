# Digger's side step, S-0011. Switch x = 0/1 with H hidden states. Small push f on the switch: up rates * e^(a_h f), down rates * e^(-(1-a_h) f).
# Misfit M(t) = answer of <x> to a short push - what the balance rule says (-dC/dt).
# By hand: M(t) = - sum over h of J_h [ a_h E(x_t | h,0) + (1-a_h) E(x_t | h,1) ],  J_h = net flow up at hidden state h.
import numpy as np
from scipy.linalg import expm
r=np.random.default_rng(5)
def gen(u,d,K,a,f=0):                     # K[x][h2,h1] = hidden rate h1 -> h2 while the switch is in x ; state = 2h+x
    H=len(u);W=np.zeros((2*H,2*H))
    for h in range(H):
        W[2*h+1,2*h]=u[h]*np.exp(a[h]*f);W[2*h,2*h+1]=d[h]*np.exp(-(1-a[h])*f)
        for g in range(H):
            for x in(0,1):
                if g!=h:W[2*g+x,2*h+x]=K[x][g,h]
    return W-np.diag(W.sum(0))
def rest(W):
    A=W.copy();A[-1]=1;b=np.zeros(len(W));b[-1]=1;return np.linalg.solve(A,b)
def heat(W,p):return sum((W[i,j]*p[j]-W[j,i]*p[i])*np.log(W[i,j]/W[j,i]) for i in range(len(W)) for j in range(i) if W[i,j]>0)
def misfit(u,d,K,a,ts):
    W=gen(u,d,K,a);p=rest(W);X=np.tile([0,1.],len(u));e=1e-4
    dW=(gen(u,d,K,a,e)-gen(u,d,K,a,-e))/(2*e);v=dW@p+W@(X*p)
    J=[W[2*h+1,2*h]*p[2*h]-W[2*h,2*h+1]*p[2*h+1] for h in range(len(u))]
    M=[X@expm(W*t)@v for t in ts];F=[]
    for t in ts:
        E=X@expm(W*t);F.append(-sum(J[h]*(a[h]*E[2*h]+(1-a[h])*E[2*h+1]) for h in range(len(u))))
    return W,p,np.array(J),np.array(M),np.array(F),X@W@v
def arrow(W,p):                            # largest log(forwards/backwards) over random rows of 7 stays
    X=np.tile([0,1],len(W)//2);best=0
    def seq(xs,ts):
        v=p*(X==xs[0])
        for i,t in enumerate(ts):
            m=X==xs[i];G=W*np.outer(m,m);v=expm(G*t)@v*m
            if i+1<len(xs):v=(W*np.outer(X==xs[i+1],m))@v
        return v.sum()
    for _ in range(12):
        x0=r.integers(2);xs=[(x0+i)%2 for i in range(7)];ts=r.exponential(1,7)
        best=max(best,abs(np.log(seq(xs,ts)/seq(xs[::-1],ts[::-1]))))
    return best
ts=[0,.1,.3,1,3,10]
print("A. formula against direct numbers, 2 hidden states, any case; slope of M at zero = -J [a(u0-u1) - (1-a)(d0-d1)]")
bad=0;low=9
for n in range(5000):
    u,d=np.exp(r.normal(0,1,(2,2)));K=[np.exp(r.normal(0,1,(2,2)))for _ in(0,1)];a=np.full(2,r.uniform())
    if n%2:d[1]=u[0]*d[0]/u[1]             # the blind family
    W,p,J,M,F,s=misfit(u,d,K,a,[0,.5,2]);pred=-J[0]*(a[0]*(u[0]-u[1])-(1-a[0])*(d[0]-d[1]))
    bad=max(bad,abs(M-F).max(),abs(s-pred))
    if n%2 and abs(J[0])>1e-3:low=min(low,abs(s/J[0])/(a[0]*abs(u[0]-u[1])+(1-a[0])*abs(d[0]-d[1])))
print("   largest difference %.1e ; blind family: |slope|/|J| divided by a|u0-u1|+(1-a)|d0-d1|, smallest %.6f (1 = never cancels)"%(bad,low))
print("B. three hidden states in a driven ring; up rates A*s_h, down rates B*s_h; the push may be felt differently in each hidden state")
for name,s in(("two speeds",[1,1,4.]),("three speeds",[1,2.5,6.])):
    s=np.array(s);k=np.zeros((3,3))
    for h in range(3):k[(h+1)%3,h]=1.5;k[(h-1)%3,h]=.2
    W,p,J,M,F,_=misfit(.7*s,1.1*s,[k,k],r.uniform(0,1,3),ts)
    print("   %-13s heat %.3f  largest |J_h| %.0e  largest misfit %.0e  arrow in record %.1e"%(name,heat(W,p),abs(J).max(),abs(M).max(),arrow(W,p)))
# C. a third test (Tu 2008; Skinner and Dunkel 2021): in balance the law of the stays of a two-valued record is a sum of exponentials with positive weights.
def weights(W,p,x):
    X=np.tile([0,1],len(W)//2);m=X==x;Q=W[np.ix_(m,m)];ent=(W@(p*(X!=x)))[m]-0;ent=(W[np.ix_(m,~m)]@p[~m]);ex=W[np.ix_(~m,m)].sum(0)
    l,V=np.linalg.eig(Q);c=(ex@V)*np.linalg.solve(V,ent)
    return l,c/ent.sum()
print("C. smallest weight in the law of the stays (below 0 = no balanced machine can make this record)")
neg=0;N=0;m1=0
for n in range(20000):
    u,d=np.exp(r.normal(0,1,(2,2)));K=[np.exp(r.normal(0,1,(2,2)))for _ in(0,1)];d[1]=u[0]*d[0]/u[1]
    W=gen(u,d,K,[.5,.5]);p=rest(W);w=min(weights(W,p,0)[1].real.min(),weights(W,p,1)[1].real.min());N+=1;neg+=w<-1e-9;m1=min(m1,w)
print("   blind family, 2 hidden states: below zero in %d of %d; smallest %.4f"%(neg,N,m1))
s=np.array([1,1,4.])
for b in(.2,1.5):
    k=np.zeros((3,3))
    for h in range(3):k[(h+1)%3,h]=1.5;k[(h-1)%3,h]=b
    W=gen(.7*s,1.1*s,[k,k],[.5]*3);p=rest(W)
    print("   ring with two speeds, back rate %.1f, heat %.3f: rates and weights, stay at 0:"%(b,heat(W,p)),*[np.round(q,4) for q in weights(W,p,0)])
m2=9
for n in range(5000):                      # control: balanced machines with 2 hidden states must never go below zero
    u,d=np.exp(r.normal(0,1,(2,2)));K=[np.exp(r.normal(0,1,(2,2)))for _ in(0,1)]
    K[1][0,1]=K[0][0,1]*K[1][1,0]/K[0][1,0]*(u[0]/d[0])/(u[1]/d[1])
    W=gen(u,d,K,[.5,.5]);p=rest(W);m2=min(m2,*[weights(W,p,x)[1].real.min() for x in(0,1)])
print("   control, 5000 balanced machines: smallest weight %.1e, last heat %.1e"%(m2,heat(W,p)))
