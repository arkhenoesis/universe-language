"""Near balance: check the site formula for dK/ddelta against finite differences; then: only one r_k moved (different baths);
then one part looked at in time steps: sign of the single number S_tau, 40 digits."""
import numpy as np, mpmath as mp
from scipy.linalg import expm
from pointwise import model, stat
rg=np.random.default_rng(7)
def Kraw(g,R,rr,G,p,t,u):
    A,J,F=model(g,R,rr,G,p); pi0,pi1=stat(A,J); one=np.ones(len(pi0)); E1,E0=expm(A[1]*t),expm(A[0]*u)
    return pi1@E1@J[1]@E0@one-pi0@E0@J[0]@E1@one
def site(g,R,p,t,u):
    """x,d,e of one part in balance r=p (killing of the own bath left out)"""
    L=R*np.array([[-p,p],[1-p,-(1-p)]]); E1=expm(t*(L-np.diag([g,0]))); E0=expm(u*(L-np.diag([0,g]))); mu=np.array([1-p,p]); one=np.ones(2); f=np.array([0.,1.]); U=np.array([[0,1.],[0,0]])
    ip=lambda a,b:(mu*a*b).sum(); w,v=E1@one,E0@one; m=ip(w,v)
    return m,ip(w,U@v)/m,(ip(E1@f,v)-ip(w,E0@f))/m,(ip(E1@f,U@v)-ip(w,U@(E0@f)))/m
def formula(g,R,G,p,t,u):
    N=len(g); s=[site(g[k],R[k],p,t,u) for k in range(N)]; al=G*(1-p); be=[g[k]/(g[k]+R[k]) for k in range(N)]
    k0=[g[k]*s[k][1]-(1-p)*g[k]*R[k]/(g[k]+R[k])+be[k]*g[k]*s[k][3] for k in range(N)]
    tot=sum(k0[k]+be[k]*s[k][2]*(al+sum(g[j]*s[j][1] for j in range(N) if j!=k)) for k in range(N))
    A=1/(p*(G+sum(g[k]*R[k]/(g[k]+R[k]) for k in range(N)))); c=p/(1-p)
    # weight: pi(q=0) density h0=1 means total mass 1+c ; divide
    return c*A*np.prod([x[0] for x in s])*np.exp(-al*t-G*p*u)*tot/(1+c), min(k0), min(x[2] for x in s)
err=0;mk=md=1
for _ in range(300):
    N=rg.integers(1,4); g=10**rg.uniform(-1,1,N);R=10**rg.uniform(-1,1,N);G=10**rg.uniform(-1,1);p=rg.uniform(.1,.9);t,u=10**rg.uniform(-1,.5,2)
    h=1e-5; fd=(Kraw(g,R,[p-h]*N,G,p,t,u)-Kraw(g,R,[p+h]*N,G,p,t,u))/(2*h)      # d/d(p-r)
    v,a,b=formula(g,R,G,p,t,u); v*=G/(1-p)                                         # delta = G(p-r)/(1-r)
    err=max(err,abs(fd-v)/abs(fd)); mk=min(mk,a); md=min(md,b)
print('site formula against finite difference, largest relative error',err,'; smallest K_k(0)',mk,' smallest d_k',md)
bad=0;ex=None
for _ in range(20000):
    g=10**rg.uniform(-1.5,1.5,2);R=10**rg.uniform(-1.5,1.5,2);G=10**rg.uniform(-1.5,1.5);p=rg.uniform(.05,.95);h=1e-4*p*(1-p)
    def D(rr):
        A,J,F=model(g,R,rr,G,p);p0,p1=stat(A,J);o=np.ones(4);return (p1@np.linalg.solve(-A[1],J[1]@np.linalg.solve(-A[0],o))-p0@np.linalg.solve(-A[0],J[0]@np.linalg.solve(-A[1],o)))/(p1@J[1]).sum()
    d=(D([p-h,p])-D([p+h,p]))/(2*h)
    if d<-1e-6:
        bad+=1
        if ex is None or d<ex[0]: ex=(d,g.round(3),R.round(3),round(G,3),round(p,3))
print('only r_1 moved from balance, lengths: wrong sign of the slope in',bad,'of 20000; largest',ex)
mp.mp.dps=40; bad=0; n=1500
for _ in range(n):
    g,R,G=[mp.mpf(10)**rg.uniform(-2.5,2.5) for _ in range(3)]; p,r=[mp.mpf(z) for z in rg.uniform(.01,.99,2)]; tau=mp.mpf(10)**rg.uniform(-2,1.5); a=G*(1-p);b=G*p;up=R*r;dn=R*(1-r)
    Q=mp.matrix([[-up-b,up,b,0],[dn,-dn-b-g,g,b],[a,g,-up-a-g,up],[0,a,dn,-dn-a]]); P=mp.expm(tau*Q); M=Q.T
    for j in range(4): M[3,j]=1
    pi=mp.lu_solve(M,mp.matrix([0,0,0,1])); B0,C0,C1,B1=P[0:2,0:2],P[0:2,2:4],P[2:4,0:2],P[2:4,2:4]; o=mp.ones(2,1); p0=mp.matrix([[pi[0],pi[1]]]);p1=mp.matrix([[pi[2],pi[3]]])
    # K_tau[W1,W0] = pi1 W1 C1 W0 1 - pi0 W0 C0 W1 1, with W1=B1, W0=B0
    S=(p1*B1*C1*B0*o)[0]-(p0*B0*C0*B1*o)[0]
    if S*(p-r)<0: bad+=1
print('one part, look every tau: wrong sign of S_tau in',bad,'of',n)
