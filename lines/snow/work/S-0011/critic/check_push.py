"""Critic, S-0011. Own programs. State = (h,x) in the order 00,01,10,11 (2h+x); W[to,from].
1 rule in balance: shares that differ (rule holds) and strengths that differ between hidden states (rule breaks without any drive).
2 blind family, two hidden states: does the record alone show the drive? Write each stay as a mix of its two modes. All chances of the mode model >= 0: a balanced machine with the
  very same record exists (built here), so only the push can tell. A stay law with a negative weight: the record alone excludes balance.
3 is the engine still seen if the watcher does not know the strength of the push? (R against -L C' with free L)
4 a fuelled engine that matters: fuel changes what the switch does, yet record and pushes are those of a balanced twin."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import least_squares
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
print("1. 1000 balanced machines, shares differ: largest misfit %.0e of the first answer; strengths differ too: %.2f (no drive at all)"%tuple(w))
def modes(u,d,K,p):
    W=gen(u,d,K);B=[W[np.ix_([x,2+x],[x,2+x])] for x in(0,1)];ex=[np.diag(u),np.diag(d)];o=[]
    for x in(0,1):l,V=np.linalg.eig(B[x]);V=V/V.sum(0);o.append((-l,V,np.linalg.inv(V)))
    P=[o[1-x][2]@ex[x]@o[x][1]/o[x][0] for x in(0,1)]                     # P[x][j,i]: from mode i of x to mode j of the other side
    m=[o[x][2]@p[[x,2+x]] for x in(0,1)];return o,P,m                       # m: mass of each mode at rest; entry weights = m*rate
print("2. blind family, two hidden states, 20000 machines for each spread of the ln rates")
for sd in(.3,1,2):
    c=dict(rec=0,twin=0,other=0);sym=0;le=0
    for _ in range(20000):
        u,d,K=machine("blind",sd);W=gen(u,d,K);p=rest(W);o,P,m=modes(u,d,K,p);k="rec" if min(m[0].min(),m[1].min())<-1e-10 else "twin" if min(P[0].min(),P[1].min())>=0 else "other"
        c[k]+=1
        if k=="twin":F=P[0]*(m[0]*o[0][0]);G=P[1]*(m[1]*o[1][0]);sym=max(sym,abs(F-G.T).max()/F.max())
    print("   spread %.1f: the stays alone exclude balance %.1f %%; a balanced machine with the same record is built %.1f %% (its flows there and back agree to %.0e); neither %.1f %%"%(sd,c["rec"]/200,c["twin"]/200,sym,c["other"]/200))
# one example with twin, record law compared
while 1:
    u,d,K=machine("blind");u,d=np.round(u,1),np.round(d,1);K=[np.round(k,1) for k in K]
    if min(u.min(),d.min(),K[0].min(),K[1].min())<.2:continue
    d[1]=u[0]*d[0]/u[1];W=gen(u,d,K);p=rest(W);o,P,m=modes(u,d,K,p);J=u[1]*p[2]-d[1]*p[3]
    if min(m[0].min(),m[1].min())>.02 and min(P[0].min(),P[1].min())>.02 and abs(J)>.03:break
Z=np.zeros((4,4));Z[2:,:2]=P[0]*o[0][0];Z[:2,2:]=P[1]*o[1][0];Z-=np.diag(Z.sum(0));pz=rest(Z);XZ=np.array([0,0,1,1.])
def lnp(W,X,p,xs,ts):
    v=p*(X==xs[0]);L=0
    for i,t in enumerate(ts):
        M=X==xs[i];v=expm(W*np.outer(M,M)*t)@(v*M)
        if i+1<len(xs):v=(W*np.outer(X==xs[i+1],M))@v
        L+=np.log(v.sum());v/=v.sum()
    return L
g=max(abs(lnp(W,X,p,x,t)-lnp(Z,XZ,pz,x,t)) for x,t in(([(q+i)%2 for i in range(15)],r.exponential(1,15)) for q in r.integers(0,2,200)))
W_,p_,y,c=vecs(u,d,K,[.5,.5]);var=X@p-(X@p)**2;tt=np.linspace(0,8,161);mis=np.cumsum([X@expm(W*t)@(y+c) for t in tt])*.05/var
print("   example: u",u,"d",d.round(3),"flips 0->1, 1->0 at x=0:",K[0][1,0],K[0][0,1],"at x=1:",K[1][1,0],K[1][0,1],"| heat %.3f, twin heat %.0e, 200 records of 15 stays: ln chance differs by %.0e; largest misfit of the step answer %.3f of the variance"%(heat(W,p),heat(Z,pz),g,abs(mis).max()))
print("3. strength unknown. Search for a blind engine with R = -L C' at all times, shares 0.02 to 0.98")
def f(z,full=False):
    u=np.exp(z[:2]);d=np.array([np.exp(z[2]),0]);d[1]=u[0]*d[0]/u[1];K=[np.array([[0,np.exp(z[3])],[np.exp(z[4]),0]]),np.array([[0,np.exp(z[5])],[np.exp(z[6]),0]])];a=.02+.96/(1+np.exp(-z[7:9]))
    W,p,y,c=vecs(u,d,K,a);L=-(X@y)/(X@c);v=y+L*c;e=[X@np.linalg.matrix_power(W,k)@v/abs(X@np.linalg.matrix_power(W,k)@c) for k in(1,2,3)]
    if full:J=u[1]*p[2]-d[1]*p[3];return u,d,K,a,L,J,heat(W,p),max(abs(X@expm(W*t)@v) for t in np.linspace(0,8,81))/abs(X@y)
    return np.r_[e,1e-3*0]
best=None;n=0
for _ in range(150):
    s=least_squares(f,r.normal(0,1,9),bounds=(-4,4),max_nfev=150)
    if abs(s.fun).max()<1e-11:
        q=f(s.x,True)
        if abs(q[5])>.01 and abs(np.log(q[0][0]/q[0][1]))>.1:n+=1;best=q if best is None or abs(q[5])>abs(best[5]) else best
print("   found in %d of 150 starts"%n);
if best:print("   u %s d %s flips x=0 %s x=1 %s shares %s | L %.3f loop %.3f heat %.3f | largest gap between R and -L C': %.0e of the first answer"%(*[np.round(v,3) for v in best[:2]],best[2][0][[1,0],[0,1]].round(3),best[2][1][[1,0],[0,1]].round(3),best[3].round(3),*best[4:]))
print("4. fuel m on the step C to B. A, B: same switch rates and same rate to C. Hidden order A,B,C; flips A-B 3 and 3, to C .5 at x=0 and 1.5 at x=1, from C 1 to A and 1 to B")
u3,d3=np.array([2,2,1.]),np.array([1,1,1.5]);X3=np.array([0,1.]*3)                          # u/d = 2 for A,B and 2/3 for C: ratio 3 is made good by 1.5/.5
for m in(0,3.):
    K3=[np.array([[0,3,1],[3,0,np.exp(m)],[o_,o_,0]]) for o_ in(.5,1.5)];W3=gen(u3,d3,K3);p3=rest(W3);u2,d2=u3[1:],d3[1:];K2=[np.array([[0,1+np.exp(m)],[o_,0]]) for o_ in(.5,1.5)];W2=gen(u2,d2,K2);p2=rest(W2);g=0
    for _ in range(100):
        F=r.normal(0,1.5);a=r.random(2);x=[(i+r.integers(1)) %2 for i in range(9)];t=r.exponential(1,9)
        g=max(g,abs(lnp(gen(u3,d3,K3,F,[a[0],a[0],a[1]]),X3,p3,x,t)-lnp(gen(u2,d2,K2,F,a),X,p2,x,t)))
    print("   fuel %g: switch up %.4f of the time, heat %.3f | twin with two hidden states: up %.4f, heat %.0e | 100 records with strong pushes: ln chance differs by %.0e"%(m,X3@p3,heat(W3,p3),X@p2,heat(W2,p2),g))
