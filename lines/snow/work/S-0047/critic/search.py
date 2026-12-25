"""Referee's own search. numpy + scipy only. Usage: python3 search.py [seconds per part]
Part 1: standard station (psi+, psi-, |00>, |11>), any one-qubit marginals r1, r2, any end observables.
Part 2: any passive linear-optics station without helper photons, M modes; also checks the
        lemma: sum over click patterns of the concurrence of the pattern vector <= 2.
Part 3: REAL models, four-outcome station of any kind: how high can they get (lower value only)?
"""
import sys, time, numpy as np
from scipy.optimize import minimize
SEC = float(sys.argv[1]) if len(sys.argv) > 1 else 150
rng = np.random.default_rng(47)
I2 = np.eye(2, dtype=complex)
X = np.array([[0,1],[1,0]],complex); Y = np.array([[0,-1j],[1j,0]]); Z = np.diag([1,-1]).astype(complex)
P = np.array([X,Y,Z])
BOUND = 3+3*np.sqrt(2)
# coefficient G[b][x][z] from eq. (E3), b=(b1,b2)
G = np.zeros((4,3,6))
for k,(b1,b2) in enumerate([(0,0),(0,1),(1,0),(1,1)]):
    s1,s2,s3 = (-1)**b2, (-1)**b1, -(-1)**(b1+b2)
    G[k,0,0]=G[k,0,1]=s1; G[k,1,0]=s2; G[k,1,1]=-s2
    G[k,0,2]=G[k,0,3]=s1; G[k,2,2]=s3; G[k,2,3]=-s3
    G[k,1,4]=G[k,1,5]=s2; G[k,2,4]=s3; G[k,2,5]=-s3

def rootr(p):                    # any 2x2 density matrix -> its square root
    M = np.array([[p[0], p[1]+1j*p[2]],[p[3]+1j*p[4], p[5]]]); M = M/np.linalg.norm(M)
    w,v = np.linalg.eigh(M@M.conj().T); return (v*np.sqrt(np.clip(w,0,None)))@v.conj().T
def obs(p):                      # t*1 + (1-|t|) n.sigma : reaches n.sigma and +-1
    t = np.sin(p[3])**3; n = p[:3]/(np.linalg.norm(p[:3])+1e-15)
    return t*I2 + (1-abs(t))*np.einsum('i,ijk->jk',n,P)
def score(x, vecs):
    """vecs: matrices M_k (vector e_k = sum M_ij |ij>). Best label b for every event."""
    s1,s2 = rootr(x[0:6]), rootr(x[6:12])
    A = np.array([obs(x[12+4*i:16+4*i]) for i in range(3)]); C = np.array([obs(x[24+4*i:28+4*i]) for i in range(6)])
    W = np.array([(s1@M@s2.T).conj() for M in vecs])
    S = np.einsum('kij,xil,zjm,klm->kxz', W.conj(), A, C, W, optimize=True).real
    return np.einsum('kxz,bxz->kb', S, G).max(1).sum()
r2=1/np.sqrt(2)
std=[np.array([[0,r2],[r2,0]]),np.array([[0,r2],[-r2,0]]),np.diag([1,0]),np.diag([0,1])]
full=[std[0],std[1],np.diag([r2,r2]),np.diag([r2,-r2])]

def climb(f,n,sec):
    best,cnt,top,t0=-9,0,[],time.time()
    while time.time()-t0<sec:
        x0=rng.normal(size=n)          # observables: half of the starts all traceless (t=0 stays 0), else mixed;
        x0[15:48:4]*=(rng.random(9)<rng.choice([0,0,.3,1]))   # without this the climb is trapped at +-1 (value 6)
        r=minimize(lambda x:-f(x),x0,method='L-BFGS-B',options=dict(maxiter=300,maxfun=30000))
        best=max(best,-r.fun); top.append(-r.fun); cnt+=1
    return best,cnt,sorted(top)[-5:]
# sanity: the full Bell measurement must give 6 sqrt2
b,c,t=climb(lambda x:score(x,full),48,min(25,SEC)); print(f"check, full Bell station: best {b:.6f} (6 sqrt2 = {6*2**.5:.6f}), {c} starts",flush=True)
assert b>8.485, "the climber is not good enough"
b,c,t=climb(lambda x:score(x,std),48,SEC); print(f"part 1, standard station: best {b:.6f}, bound {BOUND:.6f}, {c} starts, top {np.round(t,5)}",flush=True)

def traceless(x): x=x.copy(); x[15:48:4]=0; return x
b,c,t=climb(lambda x:score(traceless(x),std),48,SEC/2); print(f"part 1b, the same, observables without +-1: best {b:.6f}, {c} starts, top {np.round(t,5)}",flush=True)

def station(p,M):
    K=(p[:4*M]+1j*p[4*M:8*M]).reshape(M,4); Q,_=np.linalg.qr(K)      # M modes x (a0,a1,b0,b1)
    U,V=Q[:,:2],Q[:,2:]; out=[]
    for i in range(M):
        out.append(np.sqrt(2)*np.outer(U[i],V[i]))
        for j in range(i+1,M): out.append(np.outer(U[i],V[j])+np.outer(U[j],V[i]))
    return [m.conj() for m in out]
worst=0; comp=0
for _ in range(20000):
    M=int(rng.integers(4,8)); v=station(rng.normal(size=8*M),M)
    worst=max(worst,sum(2*abs(np.linalg.det(m)) for m in v))
    comp=max(comp,np.abs(sum(np.outer(m.ravel(),m.ravel().conj()) for m in v)-np.eye(4)).max())
print(f"lemma: largest sum of concurrences {worst:.6f} (claimed <= 2) in 20000 random stations; completeness error {comp:.1e}")
for M in (4,6):
    b,c,t=climb(lambda x:score(x[:48],station(x[48:],M)),48+8*M,SEC/2); print(f"part 2, linear optics, {M} modes: best {b:.6f}, {c} starts, top {np.round(t,5)}",flush=True)

def real_run(d,steps=1500):
    n=lambda *s: rng.normal(size=s)
    a=n(d,d); a/=np.linalg.norm(a); c=n(d,d); c/=np.linalg.norm(c)      # a[A,B1], c[C,B2]
    A=[np.linalg.qr(n(d,d))[0] for _ in range(3)]; A=np.array([q@np.diag(rng.choice([-1,1],d))@q.T for q in A])
    C=np.array([q@np.diag(rng.choice([-1,1],d))@q.T for q in [np.linalg.qr(n(d,d))[0] for _ in range(6)]])
    K=np.linalg.qr(n(4*d*d,d*d))[0].reshape(4,d*d,d*d)
    sg=lambda H:(lambda w,v:(v*np.where(w>=0,1,-1))@v.T)(*np.linalg.eigh((H+H.T)/2)); old=-9
    for it in range(steps):
        aA=np.einsum('ip,xij,jq->xpq',a,A,a); cC=np.einsum('ip,xij,jq->xpq',c,C,c)
        g=np.einsum('bxz,xpq,zrs->bprqs',G,aA,cC,optimize=True).reshape(4,d*d,d*d); g=(g+g.transpose(0,2,1))/2
        sh=max(0,-np.linalg.eigvalsh(g).min())
        for _ in range(3):
            u,_s,vt=np.linalg.svd((K@(g+sh*np.eye(d*d))).reshape(4*d*d,d*d),full_matrices=False); K=(u@vt).reshape(4,d*d,d*d)
        B=np.einsum('bki,bkj->bij',K,K).reshape(4,d,d,d,d)            # B[b,p,r,q,s]
        val=np.einsum('bij,bij->',B.reshape(4,d*d,d*d),g)
        cC=np.einsum('ip,xij,jq->xpq',c,C,c); R=np.einsum('bxz,bprqs,zrs->xpq',G,B,cC,optimize=True)
        A=np.array([sg(a@R[x]@a.T) for x in range(3)])
        H=np.einsum('xij,xpq->ipjq',A,R).reshape(d*d,d*d); a=np.linalg.eigh((H+H.T)/2)[1][:,-1].reshape(d,d)
        aA=np.einsum('ip,xij,jq->xpq',a,A,a); R=np.einsum('bxz,bprqs,xpq->zrs',G,B,aA,optimize=True)
        C=np.array([sg(c@R[z]@c.T) for z in range(6)])
        H=np.einsum('xij,xpq->ipjq',C,R).reshape(d*d,d*d); c=np.linalg.eigh((H+H.T)/2)[1][:,-1].reshape(d,d)
        if it%50==49:
            if val-old<1e-7: break
            old=val
    return val
for d in (2,3,4):
    t0=time.time(); v=[]
    while time.time()-t0<SEC/3: v.append(real_run(d))
    print(f"part 3, REAL models, all systems of size {d}: best {max(v):.6f}, {len(v)} starts, top {np.round(sorted(v)[-5:],5)}",flush=True)
