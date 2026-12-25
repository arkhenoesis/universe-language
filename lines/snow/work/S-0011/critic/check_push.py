"""Critic, S-0011. Own programs. State = (h,x) in the order 00,01,10,11 (2h+x); W[to,from].
1 rule in balance: shares that differ (rule holds) and strengths that differ between hidden states (rule breaks without any drive).
2 blind family, two hidden states: does the record alone show the drive? Write each stay as a mix of its two modes. All chances of the mode model >= 0: a balanced machine with the
  very same record exists (built here), so only the push can tell. A stay law with a negative weight: the record alone excludes balance.
3 is the engine still seen if the watcher does not know the strength of the push? (R against -L C' with free L)
4 a fuelled engine that matters: fuel changes what the switch does, yet record and pushes are those of a balanced twin."""
import numpy as np
from scipy.linalg import expm
r=np.random.default_rng(6);X=np.array([0,1,0,1.])
def gen(u,d,K,f=0,a=None,s=None):
    n=len(u);a=np.full(n,.5) if a is None else a;s=np.ones(n) if s is None else s;W=np.zeros((2*n,2*n))
    for h in range(n):
        W[2*h+1,2*h]=u[h]*np.exp(a[h]*s[h]*f);W[2*h,2*h+1]=d[h]*np.exp(-(1-a[h])*s[h]*f)
        for g in range(n):
            if g!=h:
                for x in(0,1):W[2*g+x,2*h+x]=K[x][g,h]
    return W-np.diag(W.sum(0))
def rest(W):A=W.copy();A[-1]=1;b=np.zeros(len(W));b[-1]=1;return np.linalg.solve(A,b)
def heat(W,p):return sum((W[i,j]*p[j]-W[j,i]*p[i])*np.log(W[i,j]/W[j,i]) for i in range(len(W)) for j in range(i) if W[i,j]>0)
def vecs(u,d,K,a,s=None):
    W=gen(u,d,K);p=rest(W);n=len(u);s=np.ones(n) if s is None else s;A=[s[h]*(a[h]*u[h]*p[2*h]+(1-a[h])*d[h]*p[2*h+1]) for h in range(n)];y=np.zeros(2*n)
    for h in range(n):y[2*h+1]+=A[h];y[2*h]-=A[h]
    return W,p,y,W@(np.tile([0,1.],n)*p)                                  # R(t)=X e^Wt y ; C'(t)=X e^Wt c
def machine(kind,sd=1.):
    u,d=np.exp(r.normal(0,sd,(2,2)));K=[np.exp(r.normal(0,sd,(2,2)))for _ in(0,1)]
    if kind=="blind":d[1]=u[0]*d[0]/u[1]
    if kind=="balance":K[1][0,1]=K[0][0,1]*K[1][1,0]/K[0][1,0]*(u[0]/d[0])/(u[1]/d[1])
    return u,d,K
T=(0,.1,.3,1,3);w=[0,0]
for _ in range(1000):
    u,d,K=machine("balance");a=r.random(2)
    for q,s in enumerate((None,np.exp(r.normal(0,.5,2)))):
        W,p,y,c=vecs(u,d,K,a,s);w[q]=max(w[q],max(abs(X@expm(W*t)@(y+c)) for t in T)/abs(X@c))
import functools;print=functools.partial(print,flush=True);np.seterr(all="ignore")
print("1. 1000 balanced machines, shares differ: largest misfit %.0e of the first answer; strengths differ too: %.2f (no drive at all)"%tuple(w))
print("2. blind family, two hidden states. H = symmetric table [[p00-t,t],[t,p10-t]], t = J0/(u0-u1). By hand: some stay law has a negative weight exactly if t > p00 p10/(p00+p10)")
def stays(u,d,K,p):                                                        # least weight of the two modes in the stay laws, straight
    W=gen(u,d,K);o=[]
    for x,ex,en in((0,u,d*p[[1,3]]),(1,d,u*p[[0,2]])):l,V=np.linalg.eig(W[np.ix_([x,2+x],[x,2+x])]);o.append(min((ex@V)*np.linalg.solve(V,en)/en.sum()))
    return min(o)
def twin(u,d,K,p,every=False):
    """Balanced machine with one hidden bit and the same record, by hand. The record does not fix u0,u1: for new rates a,b (new d = c/a, c/b) put S0 = [[1,1],[a,b]]^-1 [[1,1],[u0,u1]],
    S1 = U' S0 U^-1. Then S W S^-1 has again the form 'bit beside a switch' with the same record. It is balanced if (a,b) obey c p(x=1) - (a+b) F + a b p(x=0) = 0, F = up flow."""
    W=gen(u,d,K);c=u[0]*d[0];m0,m1,m2=p[0]+p[2],u[0]*p[0]+u[1]*p[2],c*(p[1]+p[3]);P=np.ix_
    o=[]
    for a in np.exp(np.linspace(-6,6,150 if every else 1500))*m1/m0:
        b=(m2-a*m1)/(m1-a*m0)
        if not(b>0 and abs(a-b)>1e-9*a):continue
        S0=np.linalg.solve([[1,1],[a,b]],[[1,1],u]);n=np.array([a,b]);S1=n[:,None]*S0/u;A0=S0@W[P([0,2],[0,2])]@np.linalg.inv(S0)+np.diag(n);A1=S1@W[P([1,3],[1,3])]@np.linalg.inv(S1)+np.diag(c/n);q=np.r_[S0@p[[0,2]],S1@p[[1,3]]]
        if min(q.min(),A0[0,1],A0[1,0],A1[0,1],A1[1,0])>1e-9:
            if not every:return n,c/n,[A0,A1]
            o.append((n,c/n,[A0,A1]))
    return o if every else None
def lnp(W,X,p,xs,ts):
    v=p*(X==xs[0]);L=0
    for i,t in enumerate(ts):
        M=X==xs[i];v=expm(W*np.outer(M,M)*t)@(v*M)
        if i+1<len(xs):v=(W*np.outer(X==xs[i+1],M))@v
        L+=np.log(v.sum());v/=v.sum()
    return L
for sd in(.3,1,2):
    print("   spread %.1f: stays alone exclude balance in %.1f %% of 4000, hand rule wrong in %d"%(sd,*(lambda q:(np.mean([v[0] for v in q])*100,sum(v[0]!=v[1] for v in q)))([(lambda u,d,K:(lambda p:((u[0]*p[0]-d[0]*p[1])/(u[0]-u[1])>p[0]*p[2]/(p[0]+p[2]),stays(u,d,K,p)<0))(rest(gen(u,d,K))))(*machine("blind",sd)) for _ in range(4000)])))
ex=None
for sd in(.3,.7,1.5):
    c={"control: balanced and blind":[0,0,0,0],"t < 0":[0,0,0,0],"0 < t < border":[0,0,0,0]}
    for _ in range(700):
        ctl=r.random()<.2;u,d,K=machine("blind",sd)
        if ctl:K[1][0,1]=K[0][0,1]*K[1][1,0]/K[0][1,0]*(u[0]/d[0])/(u[1]/d[1])
        W=gen(u,d,K);p=rest(W);t=(u[0]*p[0]-d[0]*p[1])/(u[0]-u[1])
        if not ctl and t>p[0]*p[2]/(p[0]+p[2]):continue
        k=c["control: balanced and blind" if ctl else "t < 0" if t<0 else "0 < t < border"];k[0]+=1;z=twin(u,d,K,p)
        if z:
            Z=gen(*z);q=rest(Z);k[1]+=1;x=[(i+k[1])%2 for i in range(9)];e=r.exponential(1,9);k[2]=max(k[2],abs(lnp(W,X,p,x,e)-lnp(Z,X,q,x,e)));k[3]=max(k[3],heat(Z,q))
            W_,p_,y,cc=vecs(u,d,K,[.5,.5]);J=u[0]*p[0]-d[0]*p[1]
            if not ctl and k[1]>5 and abs(J)>.05 and ex is None:ex=(u,d,K,z,heat(W,p),heat(Z,q),max(abs(sum(X@expm(W*v)@(y+cc) for v in np.arange(0,T_,.02))*.02) for T_ in(.5,1,2,4))/(X@p*(1-X@p)))
    for n_,k in c.items():print("   spread %.1f, %-28s %3d machines, balanced machine with the same record found for %3d (record law differs by at most %.0e, its heat at most %.0e)"%(sd,n_,*k))
if ex:print("   example: u",ex[0].round(3),"d",ex[1].round(3),"flips",[k.round(3).tolist() for k in ex[2]],"heat %.3f"%ex[4],"\n   balanced twin: u",ex[3][0].round(3),"d",ex[3][1].round(3),"flips",[(k-np.diag(np.diag(k))).round(3).tolist() for k in ex[3][2]],"heat %.0e | misfit of the engine %.3f of the variance"%ex[5:])
print("3. strength unknown, splits unknown and different. Scale L set so that R + L C' = 0 at time 0. By hand: with w = up flow in h=0 / all up flow, w' = the same for down,")
print("   s = -J (a0 (1-w') + a1 w'), q = -J (1 - a0 (1-w) - a1 w): both have the sign of -J; slope at time 0 = s (u0-u1) - q (d0-d1): in the blind family never 0")
e=0;sm=1e9
for _ in range(20000):
    u,d,K=machine("blind");a=r.random(2);W,p,y,c=vecs(u,d,K,a);L=-(X@y)/(X@c);J=u[0]*p[0]-d[0]*p[1];w=u[0]*p[0]/(u[0]*p[0]+u[1]*p[2]);v=d[0]*p[1]/(d[0]*p[1]+d[1]*p[3])
    S=-J*(a[0]*(1-v)+a[1]*v);Q=-J*(1-a[0]*(1-w)-a[1]*w);h=S*(u[0]-u[1])-Q*(d[0]-d[1]);t=X@W@(y+L*c);e=max(e,abs(h-t)/(abs(X@W@y)+abs(L*(X@W@c))));sm=min(sm,abs(t/J)/(abs(u[0]-u[1])+abs(d[0]-d[1])))
print("   20000 blind engines: hand slope against the definition %.0e; least |slope| / (|J| (|u0-u1|+|d0-d1|)) = %.1e"%(e,sm))
print("3b. side effects of the push on the hidden flips (worker's case, own code)")
def side(u,d,K,a,g0,g1):
    W,p,y,c=vecs(u,d,K,np.array([a,a]));n0=K[0][1,0]*p[0]-K[0][0,1]*p[2];n1=K[1][1,0]*p[1]-K[1][0,1]*p[3];z=y+np.array([-g0*n0,-g1*n1,g0*n0,g1*n1]);return W,p,z,c
k=(np.array([2,1.]),np.array([1,2.]),[np.array([[0,3.],[1,0]]),np.array([[0,1.],[3,0]])]);tt=np.linspace(0,8,81)
for g in((0,0),(1,0),(.5,-.5),(.4,0),(.2,.2)):
    W,p,z,c=side(*k,.5,*g);print("   g = %-10s largest |R + C'| / first answer %.1e"%(g,max(abs(X@expm(W*t)@(z+c)) for t in tt)/abs(X@z)))
print("4. fuel m on the step C to B. A, B: same switch rates and same rate to C. Hidden order A,B,C; flips A-B 3 and 3, to C 1.5 at x=0 and .5 at x=1, from C 1 to A and 1 to B")
u3,d3=np.array([2,2,1.]),np.array([1,1,1.5]);X3=np.array([0,1.]*3)                          # u/d = 2 for A,B and 2/3 for C: ratio 3 is made good by 1.5/.5 the other way
for m in(0,3.):
    K3=[np.array([[0,3,1],[3,0,np.exp(m)],[o_,o_,0]]) for o_ in(1.5,.5)];W3=gen(u3,d3,K3);p3=rest(W3);u2,d2=u3[1:],d3[1:];K2=[np.array([[0,1+np.exp(m)],[o_,0]]) for o_ in(1.5,.5)];W2=gen(u2,d2,K2);p2=rest(W2);g=0
    for _ in range(100):
        F=r.normal(0,1.5);a=r.random(2);x=[(i+r.integers(1)) %2 for i in range(9)];t=r.exponential(1,9)
        g=max(g,abs(lnp(gen(u3,d3,K3,F,[a[0],a[0],a[1]]),X3,p3,x,t)-lnp(gen(u2,d2,K2,F,a),X,p2,x,t)))
    print("   fuel %g: switch up %.4f of the time, heat %.3f | twin with two hidden states: up %.4f, heat %.0e | 100 records with strong pushes: ln chance differs by %.0e"%(m,X3@p3,heat(W3,p3),X@p2,heat(W2,p2),g))
print("5. twins whose push also changes their own hidden flips. Engine: one hidden bit, blind family, push on the switch only, both splits 1/2. Twin: S W S^-1 at every push f (S does not depend on f)")
best=None
for _ in range(300):
    u,d,K=machine("blind",.7);W=gen(u,d,K);p=rest(W);J=u[0]*p[0]-d[0]*p[1];t=J/(u[0]-u[1])
    if t>p[0]*p[2]/(p[0]+p[2]) or heat(W,p)<.1:continue
    for z in twin(u,d,K,p,True):
        n=z[0];S0=np.linalg.solve([[1,1],n],[[1,1],u]);S1=n[:,None]*S0/u;S=np.zeros((4,4));S[np.ix_([0,2],[0,2])]=S0;S[np.ix_([1,3],[1,3])]=S1;Si=np.linalg.inv(S);lim=0
        for F in np.linspace(.05,3,60):
            if min(((S@gen(u,d,K,s*F)@Si)+900*np.eye(4)).min() for s in(1,-1))<-1e-11:break
            lim=F
        if best is None or lim>best[0]:best=(lim,u,d,K,S,Si,heat(W,p),z)
F,u,d,K,S,Si,h,z=best;g=0;P=rest(gen(u,d,K))
def lnf(G,p,xs,ts,fs):
    v=p*(X==xs[0]);L=0
    for i,t in enumerate(ts):
        W=G(fs[i]);M=X==xs[i];v=expm(W*np.outer(M,M)*t)@(v*M)
        if i+1<len(xs):v=(W*np.outer(X==xs[i+1],M))@v
        L+=np.log(v.sum());v/=v.sum()
    return L
E0=lambda f:gen(u,d,K,f);T0=lambda f:S@gen(u,d,K,f)@Si
for q in range(300):
    x=[(i+q)%2 for i in range(9)];t=r.exponential(1,9);f_=r.uniform(-F,F,9);g=max(g,abs(lnf(E0,P,x,t,f_)-lnf(T0,S@P,x,t,f_)))
c0=lambda M:np.where(M>1e-11,M,0)
H=lambda f:(lambda M:heat(M-np.diag(M.sum(0)),rest(M-np.diag(M.sum(0)))))(c0(T0(f)-np.diag(np.diag(T0(f)))))
W,p,y,c=vecs(u,d,K,[.5,.5]);print("   best of 300: engine u",u.round(3),"d",d.round(3),"flips",[k.round(3).tolist() for k in K],"heat %.3f, slope of its misfit %.3f"%(h,X@W@(y+c)))
print("   all rates of the twin stay >= 0 for every push up to |f| = %.2f; 300 records of 9 stays, new push in each stay: ln chance differs by at most %.0e"%(F,g))
print("   heat of the twin: no push %.0e, steady push %.2f: %.1e, steady push %.2f: %.1e"%(H(0),F,H(F),-F,H(-F)))
