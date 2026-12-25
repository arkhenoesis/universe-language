"""Checks for proof.md. numpy + scipy. OMP_NUM_THREADS=4 python3 check.py > check.txt
A  whole experiment (4 systems, ends of size 2 or 4, mixed sources, chance labels) against the reduced form; T <= 6
B  every inequality of the proof: random points and climbing (all numbers printed must be <= 0)
C  climbing on T itself, all 64 label rules
D  the real model"""
import numpy as np, itertools, time
from scipy.optimize import minimize
rng=np.random.default_rng(49)
I=np.eye(2); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1.,-1]).astype(complex); P=np.array([X,Y,Z])
LAB=[(0,0),(0,1),(1,0),(1,1)]
CH={'q':lambda b:(-1)**b[1],'p':lambda b:(-1)**b[0],'pq':lambda b:(-1)**(b[0]+b[1])}
def T_from_S(S):      # S[b][x][z], the score copied from the statement
    t=0
    for k,(b1,b2) in enumerate(LAB):
        p,q=(-1)**b1,(-1)**b2; s=S[k]
        t+=q*(s[0,0]+s[0,1])+p*(s[1,0]-s[1,1])+q*(s[0,2]+s[0,3])-p*q*(s[2,2]-s[2,3])+p*(s[1,4]+s[1,5])-p*q*(s[2,4]-s[2,5])
    return t
r=2**-.5
psip,psim,phip,phim=[np.array(v)*r for v in ([0,1,1,0],[0,1,-1,0],[1,0,0,1],[1,0,0,-1])]
pj=lambda v:np.outer(v,v.conj())
EV=[pj(psip),pj(psim),pj(phip)+pj(phim)]
def tn(M): return np.abs(np.linalg.eigvalsh((M+M.conj().T)/2)).sum()
def sgn(M):
    w,u=np.linalg.eigh((M+M.conj().T)/2); return (u*np.where(w>=0,1,-1))@u.conj().T
# ---------- A
def rnd_state(n,rank):
    G=rng.normal(size=(n,rank))+1j*rng.normal(size=(n,rank)); R=G@G.conj().T; return R/np.trace(R).real
def rnd_obs(d):
    G=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)); return sgn(G+G.conj().T+rng.normal()*np.eye(d)) if rng.random()<.7 else (lambda w,u:(u*np.clip(w,-1,1))@u.conj().T)(*np.linalg.eigh(G+G.conj().T))
worst=-9; err=0
for it in range(1500):
    d=int(rng.choice([2,4])); r1=rnd_state(2*d,int(rng.integers(1,4))).reshape(d,2,d,2); r2=rnd_state(2*d,int(rng.integers(1,4))).reshape(2,d,2,d)
    lab=rng.dirichlet([.3]*4,size=3)                    # lab[event][b]: chance labels
    E=np.einsum('eb,eij->bij',lab,np.array(EV)).reshape(4,2,2,2,2)
    sig=np.einsum('axcy,ubvd,kyvxu->kabcd',r1,r2,E)     # tr over the middle of (r1 x r2)(1 x E x 1)
    A=[rnd_obs(d) for _ in range(3)]
    s={c:sum(CH[c](b)*sig[k] for k,b in enumerate(LAB)) for c in CH}
    u=[np.einsum('abcd,ca->bd',s[c],A[k]) for k,c in enumerate(('q','p','pq'))]; u[2]=-u[2]
    # best C for each setting, then the whole T from the correlations
    C=[sgn(u[0]+u[1]),sgn(u[0]-u[1]),sgn(u[0]+u[2]),sgn(u[0]-u[2]),sgn(u[1]+u[2]),sgn(u[1]-u[2])]
    S=np.array([[[np.einsum('abcd,ca,db->',sig[k],A[x],C[z]).real for z in range(6)] for x in range(3)] for k in range(4)])
    red=sum(tn(u[i]+u[j])+tn(u[i]-u[j]) for i,j in ((0,1),(0,2),(1,2)))
    err=max(err,abs(T_from_S(S)-red)); worst=max(worst,red)
print(f"A  1500 random experiments: |T - reduced form| <= {err:.1e}, largest T {worst:.4f}")
# ---------- B
def F(b,h): s=np.sqrt(max(0,1-b@b)); return s*h+b*(b@h)/(1+s)
def ball(p,pure=False): n=np.linalg.norm(p)+1e-300; return p/n*(1 if pure else np.sin(n)**2)
def frame(p): u=p[:3]/np.linalg.norm(p[:3]); v=p[3:6]-u*(u@p[3:6]); return u,v/np.linalg.norm(v)
z=np.array([0,0,1.]); fl=np.array([-1,-1,1])
def root(v): w,u=np.linalg.eigh((I+np.einsum('i,ijk',v,P))/2); return (u*np.sqrt(np.clip(w,0,None)))@u.conj().T
def parts(p):
    a,b=ball(p[:3]),ball(p[3:6]); n,m=frame(p[6:12]); D=(1-a@a)*(1-b@b)/4
    w,w1=(b+F(b,a))/2,(b+F(b,a*fl))/2; return a,b,n,m,D,w,w1
def b1(p): a,b,n,m,D,w,w1=parts(p); return (w@n)**2+(1-a[0]**2-a[1]**2)*(F(b,z)@m)**2-1
def b1m(p): a,b,n,m,D,w,w1=parts(p); return (w1@n)**2+(1-a[0]**2-a[1]**2)*(F(b,z)@m)**2-1
def b2(p): a,b,n,m,D,w,w1=parts(p); return (w@n)**2+(w1@m)**2-1+4*D
def b3(p): a,b,n,m,D,w,w1=parts(p); t=(1+a@b)/2; return t*t+D-1
def b4(p): a,b,n,m,D,w,w1=parts(p); t,t1=(1+a@b)/2,(1+(a*fl)@b)/2; return t+t1+abs((w-w1)@n)-1-np.linalg.norm(a)
def b5(p): a,b,n,m,D,w,w1=parts(p); return max(t for t in ((1+a@b)/2,(1+(a*fl)@b)/2))*2-1-np.linalg.norm(a)
for name,f in (("5a (w.n)^2+(1-x^2)(Fz.m)^2-1",b1),("5a, turned a",b1m),("5b (w.n)^2+(w'.m)^2+4D-1",b2),("case A t^2+D-1",b3),("5c mixed",b4),("5c equal",b5)):
    top=max(f(rng.normal(size=12)*1.3) for _ in range(20000))
    cl=max(-minimize(lambda p:-f(p),rng.normal(size=12)*1.3,method='BFGS').fun for _ in range(80))
    print(f"B  {name:32s} random {top:+.5f}   climbed {cl:+.2e}",flush=True)
# identities: Bloch form of K K^dagger, of sqrt(r2) Z sqrt(r2), and the trace norm of K^dagger n K
e=0
for _ in range(3000):
    a,b,n,m,D,w,w1=parts(rng.normal(size=12)); s1,s2=root(a),root(b); K=s2@s1; ns=np.einsum('i,ijk',n,P)
    dot=lambda v:np.einsum('i,ijk',v,P)
    e=max(e,abs(K@K.conj().T-((1+a@b)/2*I+dot(w))/2).max(),abs(s2@Z@s2-(b[2]*I+dot(F(b,z)))/2).max(),abs(tn(K.conj().T@ns@K)-np.sqrt((w@n)**2+D)),abs(tn(s1@Z@s1)-np.sqrt(1-a[0]**2-a[1]**2)))
print(f"B  matrix identities: error {e:.1e}")
# ---------- C : pairs at the climbed optimum, all label rules
def pair(u,v): return tn(u+v)+tn(u-v)
def Us(p,lab,tr):
    s1,s2=root(ball(p[:3])),root(ball(p[3:6])); U=[]
    for k,c in enumerate(('q','p','pq')):
        XX=sum(CH[c](lab[e])*EV[e] for e in range(3)).reshape(2,2,2,2)
        A=tr[k]*I if tr[k] else np.einsum('i,ijk',p[6+3*k:9+3*k]/np.linalg.norm(p[6+3*k:9+3*k]),P)
        U.append(s2@np.einsum('ij,jaib->ab',s1@A@s1,XX)@s2)
    U[2]=-U[2]; return U,(1-ball(p[:3])@ball(p[:3]))*(1-ball(p[3:6])@ball(p[3:6]))/4
def T(p,lab,tr): u,_=Us(p,lab,tr); return pair(u[0],u[1])+pair(u[0],u[2])+pair(u[1],u[2])
t0=time.time(); best=-9; cnt=0; bA=-9
for lab in itertools.product(LAB,repeat=3):
    for tr in ((0,0,0),(1,0,0),(0,1,0),(0,0,1)):
        for _ in range(3):
            v=-minimize(lambda p:-T(p,lab,tr),rng.normal(size=15)*1.3,method='L-BFGS-B',options=dict(maxiter=200)).fun; best=max(best,v); cnt+=1
print(f"C  {cnt} climbs over 64 label rules: largest T {best:.9f}   ({time.time()-t0:.0f} s)")
# the pair bounds in case B (psi+ -> 00, psi- -> 10 or others, phi -> a third label)
bad=-9
for lab in itertools.permutations(LAB,3):
    k0=[k for k,c in enumerate(('q','p','pq')) if CH[c](lab[0])==CH[c](lab[1])][0]; i,j=[k for k in range(3) if k!=k0]
    for _ in range(400):
        u,D=Us(rng.normal(size=15)*1.3,lab,(0,0,0)); bad=max(bad,pair(u[k0],u[i])-2*np.sqrt(1+D),pair(u[k0],u[j])-2*np.sqrt(1+D),sum(pair(u[g],u[h]) for g,h in ((0,1),(0,2),(1,2)))-6)
print(f"C  pair bounds of case B in 9600 random cases: largest excess {bad:+.4f}")
# ---------- D
C1,C2=(Z+X)*r,(Z-X)*r; A=[Z,X,I.astype(complex)]; C=[C1,C2,Z,Z,X,X]
name={(0,0):phip,(1,0):phim,(0,1):psip,(1,1):psim}; psi=np.kron(phip,phip)      # order A B1 B2 C
S=np.array([[[ (psi@np.kron(np.kron(A[x],pj(name[b])),C[c])@psi).real for c in range(6)] for x in range(3)] for b in LAB])
print(f"D  real model: T = {T_from_S(S):.12f}, 4+2 sqrt2 = {4+2*2**.5:.12f}, largest imaginary part {max(abs(np.imag(M)).max() for M in A+C):.0f}")
