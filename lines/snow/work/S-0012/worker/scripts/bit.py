# One hidden bit behind a switch. Rates u[h] (0->1), d[h] (1->0), k[h][x] = rate of leaving h at x. Invented machines only.
import numpy as np
def make(r,balanced=False):
    u,d=np.exp(r.normal(0,1,(2,2)));k=np.exp(r.normal(0,1,(2,2)))
    if balanced:k[1,1]=k[0,1]*k[1,0]*u[0]*d[1]/(k[0,0]*u[1]*d[0])
    return u,d,k
def flip(k,x):return np.array([[-k[0,x],k[1,x]],[k[0,x],-k[1,x]]])
class M:
    def __init__(s,u,d,k):
        s.u,s.d,s.k=u,d,k;U,D=np.diag(u),np.diag(d);s.B0=flip(k,0)-U;s.B1=flip(k,1)-D;W=np.block([[s.B0,D],[U,s.B1]]);p=np.linalg.svd(W)[2][-1];s.p=p=p/p.sum();s.p0,s.p1=p[:2],p[2:]
        s.F=u@s.p0;s.J=u[0]*p[0]-d[0]*p[2];s.A=np.log(u[0]*k[0,1]*d[1]*k[1,0]/(d[0]*k[0,0]*u[1]*k[1,1]));s.heat=s.J*s.A/(2*s.F)   # heat per jump of the switch
        s.dp=u[0]*d[0]-u[1]*d[1];s.rel=s.dp/(u[0]*d[0]+u[1]*d[1])*2
def ex(B,t):                                                             # e^(Bt) for 2x2, all t
    m=np.trace(B)/2;C=B-m*np.eye(2);q=np.sqrt(max(-np.linalg.det(C),1e-300));a=np.exp((m+q)*t);b=np.exp((m-q)*t);return (a+b)[:,None,None]/2*np.eye(2)+((a-b)/(2*q))[:,None,None]*C
def grid(B,n=140):l=np.abs(np.linalg.eigvals(B).real);y=np.linspace(np.log(1e-4/l.max()),np.log(25/l.min()),n);t=np.exp(y);return t,t*(y[1]-y[0])  # points, weights
def pair(m,n=140):
    "densities of (stay at 1 of length s, then stay at 0 of length t) and of (stay at 0 of length t, then stay at 1 of length s), on a grid [s,t]"
    s,ws=grid(m.B1,n);t,wt=grid(m.B0,n);E1,E0=ex(m.B1,s),ex(m.B0,t);U,D=np.diag(m.u),np.diag(m.d)
    f10=np.einsum("i,tij,j,sjk,k->st",m.u,E0,m.d,E1,m.u*m.p0)/m.F;f01=np.einsum("i,sij,j,tjk,k->st",m.d,E1,m.u,E0,m.d*m.p1)/m.F;return s,ws,t,wt,np.maximum(f10,1e-300),np.maximum(f01,1e-300)
def arrow_pair(m):
    "nats per jump: mean of the two one-sided Kullback distances of the pair laws"
    s,ws,t,wt,a,b=pair(m);w=np.outer(ws,wt);return .5*(w*(a-b)*np.log(a/b)).sum()
def stay(m,x):
    B,out,inn=(m.B1,m.d,m.u*m.p0/m.F) if x else (m.B0,m.u,m.d*m.p1/m.F);l,V=np.linalg.eig(B);l=l.real;c=(out@V)*np.linalg.solve(V,inn);return -l,(-c/l).real          # exponents, weights (sum 1)
def unmix(l,w,n=160,g=70,it=4000):
    "least Kullback distance (nats per stay) of the law sum w l e^(-l t) from all mixtures with weights >= 0; a lower bound by the gap"
    if w.min()>=0:return 0.
    y=np.linspace(np.log(1e-4/l.max()),np.log(25/l.min()),n);t=np.exp(y);q=t*(y[1]-y[0]);f=np.maximum((w*l*np.exp(-np.outer(t,l))).sum(1),1e-300);f/=q@f;R=np.exp(np.linspace(np.log(l.min()/3),np.log(l.max()*5),g));H=R*np.exp(-np.outer(t,R));H/=q@H;v=np.ones(g)/g;qf=q*f
    for i in range(it):
        G=H.T@(qf/(H@v))
        if i%50==0 and G.max()<1+1e-7:break
        v=v*G**1.8;v/=v.sum()
    return max(0.,float(qf@np.log(f/(H@v)))-np.log(G.max()))
def simulate(m,chains,jumps,r):
    "stays of the switch: list of arrays [jump, chain], first level x0 = 1 for all; start in the law right after an up jump"
    k=np.zeros((2,2));h=(r.random(chains)<m.u[1]*m.p0[1]/m.F).astype(int);x=1;out=np.empty((jumps,chains))
    for j in range(jumps):
        z=m.d if x else m.u;T=np.zeros(chains);live=np.arange(chains)
        while len(live):
            hh=h[live];a=z[hh];b=m.k[hh,x];T[live]+=r.exponential(1,len(live))/(a+b);go=r.random(len(live))<a/(a+b);h[live[~go]]^=1;live=live[~go]
        out[j]=T;x^=1
    return out
