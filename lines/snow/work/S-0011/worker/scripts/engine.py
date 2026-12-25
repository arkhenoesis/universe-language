# A switch x = 0/1 with n hidden states h. State number = n*x + h. Rates: up u_h, down d_h; hidden flips A0 (at x=0), A1 (at x=1), columns = from, columns add to 0.
import numpy as np
from scipy.linalg import expm,null_space
def build(u,d,A0,A1):
    U,D=np.diag(u),np.diag(d);return np.block([[A0-U,D],[U,A1-D]])
def rest(W):
    A=np.vstack([W,np.ones(len(W))]);return np.linalg.lstsq(A,np.r_[np.zeros(len(W)),1.],rcond=None)[0]
def X(n):return np.r_[np.zeros(n),np.ones(n)]
def current(u,d,p):n=len(u);return u*p[:n]-d*p[n:]                        # J_h: net flow up in hidden state h
def heat(W,p):
    s=0
    for i in range(len(W)):
        for j in range(i):
            if W[i,j]>0 and W[j,i]>0:s+=(W[i,j]*p[j]-W[j,i]*p[i])*np.log(W[i,j]*p[j]/(W[j,i]*p[i]))
    return s
def pushed(u,d,A0,A1,f,a):return build(u*np.exp(a*f),d*np.exp(-(1-a)*f),A0,A1)   # a = share of the push in the up rates (number or one per hidden state)
def answer_minus_rule(u,d,A0,A1,a,ts,e=1e-4):
    "misfit at each t, straight from the definition: small steady push of size e from time 0, against (variance - C(t))"
    n=len(u);W=build(u,d,A0,A1);p=rest(W);x=X(n);m=x@p;P=[pushed(u,d,A0,A1,s*e,a) for s in(1,-1)];o=[]
    for t in ts:o.append((x@expm(P[0]*t)@p-x@expm(P[1]*t)@p)/(2*e)-((m-m*m)-(x@expm(W*t)@(x*p)-m*m)))
    return np.array(o)
def formula(u,d,A0,A1,a,ts):
    "the same from the hand formula: integral of M(s) = - sum_h J_h [ (1-a_h) P(1|1,h;s) + a_h P(1|0,h;s) ]"
    n=len(u);W=build(u,d,A0,A1);p=rest(W);J=current(u,d,p);w=-np.r_[a*J,(1-a)*J];B=np.zeros((2*n+1,2*n+1));B[:2*n,:2*n]=W;B[:2*n,2*n]=w;return np.array([X(n)@expm(B*t)[:2*n,2*n] for t in ts])
def arrow(W,n,r,m=7,k=12):
    "largest |ln (forward / backward)| of k random records with m stays"
    p=rest(W);x=X(n);b=0
    def seq(xs,ts):
        v=p*(x==xs[0])
        for i,t in enumerate(ts):
            q=x==xs[i];v=expm(np.where(np.outer(q,q),W,0)*t)@v*q
            if i+1<len(xs):v=np.where(np.outer(x==xs[i+1],q),W,0)@v
        return v.sum()
    for _ in range(k):
        s=r.integers(2);xs=[(s+i)%2 for i in range(m)];ts=r.exponential(1/np.abs(np.diag(W)).mean()*2,m);b=max(b,abs(np.log(seq(xs,ts)/seq(xs[::-1],ts[::-1]))))
    return b
def two(u,d,k):
    "two hidden states; k[h][x] = rate of leaving h at x"
    F=lambda x:np.array([[-k[0][x],k[1][x]],[k[0][x],-k[1][x]]],float);return np.array(u,float),np.array(d,float),F(0),F(1)
