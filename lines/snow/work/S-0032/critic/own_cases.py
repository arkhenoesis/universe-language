"""Critic, S-0032: smallest cases against the words of our eight findings. Own code, no line script used."""
import itertools, math
import numpy as np
from fractions import Fraction as F
from scipy.linalg import expm
from scipy.optimize import linprog
rng=np.random.default_rng(32)

# --- 1. switch: a jump that has two ways -----------------------------------------------------------
def rest(W):
    n=len(W); L=W-np.diag(W.sum(0)); M=L.copy(); M[-1]=1; b=np.zeros(n); b[-1]=1
    return np.linalg.solve(M,b)
def flow_heat(W,p): return sum((W[i,j]*p[j]-W[j,i]*p[i])*math.log(W[i,j]/W[j,i]) for i in range(len(W)) for j in range(i) if W[i,j]>0 and W[j,i]>0)
def arrow(u,d,A0,A1,p,rows=200,k=8):
    "largest |ln(chance of a row of k stays / the same row read backwards)|"
    n=len(u); O=[A0-np.diag(A0.sum(0)+u),A1-np.diag(A1.sum(0)+d)]; R=(np.diag(u),np.diag(d)); P=(p[:n],p[n:]); a=0
    def lnch(x,st):
        v=R[1-x]@P[1-x]; l=0
        for t in st: v=R[x]@(expm(O[x]*t)@v); s=v.sum(); l+=math.log(s); v=v/s; x=1-x
        return l
    for _ in range(rows):
        x=int(rng.integers(2)); st=rng.exponential(1.,k); a=max(a,abs(lnch(x,st)-lnch((x+k-1)%2,st[::-1])))
    return a
def whole(u,d,A0,A1): return np.block([[A0,np.diag(d)],[np.diag(u),A1]])
print("1a. one hidden state; way A up 1 down 1, way B (with fuel) up 3 down 1")
p0,p1=F(2,6),F(4,6); jA=1*p0-1*p1; jB=3*p0-1*p1
print("    chances",p0,p1,"| net flow way A",jA,"way B",jB,"| heat per time",round(float(jB)*math.log(3),4),"| record: up 4, down 2, no memory, so no arrow")
# two hidden states, joined rates in balance, products 2 and 0.5
p=np.array([.1,.3,.2,.4]); u=np.array([2.,1.]); d=u*p[:2]/p[2:]; A0=np.array([[0,1/p[1]],[1/p[0],0]])*.05; A1=np.array([[0,1/p[3]],[1/p[2],0]])*.08
W=whole(u,d,A0,A1); q=rest(W); uB=.75*u; dB=.25*d; uA=u-uB; dA=d-dB
JA=uA*q[:2]-dA*q[2:]; JB=uB*q[:2]-dB*q[2:]
h=float((JA*np.log(uA*q[:2]/(dA*q[2:]))+JB*np.log(uB*q[:2]/(dB*q[2:]))).sum())
print("1b. two hidden states, products",(u*d).round(3),"| heat of the joined rates %.1e | heat with the two ways counted apart %.3f | largest arrow in 200 rows %.1e"%(flow_heat(W,q),h,arrow(u,d,A0,A1,q)))
c=np.random.default_rng(1); m=0; hmin=9
for _ in range(100):
    u=np.exp(c.normal(0,.7,2)); d=1.3/u; A=[np.exp(c.normal(0,.7,(2,2)))*(1-np.eye(2)) for _ in 'ab']
    if c.random()<.3: A[0][0,1]=0       # one-way hidden flip
    q=rest(whole(u,d,*A)); m=max(m,arrow(u,d,*A,q,rows=20))
print("1c. two hidden states, equal products, 100 machines (some with a one-way flip): largest arrow %.1e"%m)

# --- 2. sizes 2, 3, 4, ...: a difference (3-2=1) is no size, still no third sign ------------------------
ok=[]
for ds in itertools.chain.from_iterable(itertools.combinations([x for x in range(-6,7) if x],k) for k in (1,2,3,4)):
    cover=[sum(1 for D in ds if v%D==0 and v//D>=2) for v in range(-40,41) if v]
    if all(c==1 for c in cover): ok.append(ds)
print("2.  sizes 2,3,4,..: kinds v = step x size on the whole numbers, 1 to 4 kinds, steps -6..6: worlds that name every value once:",len(ok),"(by hand: none, the value 1 has no name)")

# --- 3. titles of the two findings on sums, without the condition they leave out ----------------------
S=5; V=[(0,0)]+[(k,s) for k in 'ABC' for s in range(1,S+1)]
def swallow(x,y):
    if x[1]==0: return y
    if y[1]==0: return x
    if x[0]==y[0]: return (x[0],x[1]+y[1])
    if 'C' in (x[0],y[0]): return x if x[0]=='C' else y
    return (0,0) if x[1]==y[1] else ((x[0],x[1]-y[1]) if x[1]>y[1] else (y[0],y[1]-x[1]))
def larger(x,y):
    if x[1]==0: return y
    if y[1]==0: return x
    if x[0]==y[0]: return (x[0],x[1]+y[1])
    return (0,0) if x[1]==y[1] else ((x[0],x[1]-y[1]) if x[1]>y[1] else (y[0],y[1]-x[1]))
for name,f in (("C swallows plus and minus",swallow),("different signs: the larger keeps the difference",larger)):
    bad=[t for t in itertools.product(V,repeat=3) if f(f(t[0],t[1]),t[2])!=f(t[0],f(t[1],t[2]))]
    big=sum(f(x,y)[1]>x[1]+y[1] for x in V for y in V); can={k:any(f((k,1),y)==(0,0) for y in V) for k in 'ABC'}
    print("3.  %s: one answer per sum; triples where grouping matters %d of %d %s; answers above the total %d; can cancel %s"%(name,len(bad),len(V)**3,bad[:1],big,can))
def rest_rule(x,y):
    if x[1]==0: return {y}
    if y[1]==0: return {x}
    if x[0]==y[0]: return {(x[0],x[1]+y[1])}
    return {(0,0)}|{(x[0],i) for i in range(1,x[1]+1)}|{(y[0],i) for i in range(1,y[1]+1)}
bad=sum(set().union(*(rest_rule(a,z) for a in rest_rule(x,y)))!=set().union(*(rest_rule(x,a) for a in rest_rule(y,z))) for x in V for y in V for z in V)
print("    rule 'nothing or any part of one': grouping fails in",bad,"of",len(V)**3)

# --- 4. three yes/no lists 0.5, 0.4, 0.2 -------------------------------------------------------------
C=list(itertools.product((0,1),repeat=3)); A=np.array([[1]*8]+[[c[i] for c in C] for i in range(3)],float); b=[1,.5,.4,.2]
def top(k,extra=()):
    best=0
    for s in itertools.combinations(range(8),k):
        o=np.zeros(8); o[list(s)]=-1; r=linprog(o,A_eq=A,b_eq=b,bounds=(0,1)); best=max(best,-r.fun)
    return best
t3=0
for i in range(8):
    for j in range(8):
        if i==j: continue
        for k in range(8):
            if k in (i,j): continue
            E=np.zeros((2,8)); E[0,i]=1; E[1,[i,j]]=1; o=np.zeros(8); o[k]=-1
            r=linprog(o,A_eq=np.vstack([A,E]),b_eq=b+[.5,.8],bounds=(0,1))
            if r.status==0: t3=max(t3,.8-r.fun)
print("4.  largest sums of 1, 2, 3 cells: %.3f %.3f %.3f ; three cells if 0.5 and 0.8 are both reached: %.3f"%(top(1),top(2),top(3),t3))
# quantum: random wholes of 3 bits never above 1-Q
w=9
for _ in range(3000):
    r=int(rng.integers(1,4)); X=rng.normal(size=(8,r))+1j*rng.normal(size=(8,r)); X*=np.exp(rng.normal(0,1.5,(8,1))); R=X@X.conj().T; R/=np.trace(R).real; T=R.reshape([2]*6)
    v=[1-np.linalg.eigvalsh(np.einsum(e,T))[-1] for e in ('abcxbc->ax','abcayc->by','abcabz->cz')]
    Q=max(0,2*max(v)-sum(v)); w=min(w,1-Q-np.linalg.eigvalsh(R)[-1])
print("    quantum, 3000 random wholes of three bits: least value of (1-Q) - largest eigenvalue: %.1e"%w)

# --- 5. even sheet, contacts inside and on the rim -----------------------------------------------------
def second(z,s=1.):
    P=np.abs(z[:,None]-z[None])*np.abs(1-z[:,None]*z[None].conj()); np.fill_diagonal(P,0); P=P**(1/s); D=1/np.sqrt(P.sum(1)); e=np.linalg.eigvalsh(D[:,None]*P*D[None]); return e[-2]/e[-1]
for m in range(6):
    r=[]
    for _ in range(4000):
        n=max(4,m+int(rng.integers(0,3))); z=np.exp(2j*np.pi*rng.random(n)); z[m:]*=np.sqrt(rng.random(n-m))*.98; r.append(second(z))
    print("5.  even sheet, %d contacts on the rim, rest inside: second eigenvalue largest %+.1e, median %+.1e"%(m,max(r),np.median(r)))

# --- 6. ring of five resistors ---------------------------------------------------------------------------
R=[.3,.3,30,30,.3]; T=sum(R); d=np.zeros((5,5))
for i in range(5):
    for j in range(i): a=sum(R[j:i]); d[i,j]=d[j,i]=a*(T-a)/T
from mpmath import mp,mpf,matrix,eigsy
mp.dps=50
def lam2(ix,m): return sorted(eigsy(matrix([[0 if i==j else mp.exp(mp.pi*m*mpf(d[i,j])) for j in ix] for i in ix]),eigvals_only=True))[-2]
def v(ix):
    lo,hi=mpf('.01'),mpf(6)
    for _ in range(50):
        m=(lo+hi)/2; lo,hi=(m,hi) if lam2(ix,m)<0 else (lo,m)
    return float(lo)
print("6.  ring of five: least value from four contacts %.4f, from all five %.4f"%(min(v(list(q)) for q in itertools.combinations(range(5),4)),v(list(range(5)))))
