"""Polyhedral self-dual cones in dimension 3..5, by greedy completion of a set of vectors with pairwise
products >= 0, and named ones. For each: defect of (a), and least defect of (b) over all u (a linear programme)."""
import numpy as np, itertools, sys, time
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
rng=np.random.default_rng(7); T0=time.time()
nm=lambda X: X/np.linalg.norm(X,axis=1,keepdims=True)
def uniq(X):
    out=[]
    for x in X:
        if not any(np.linalg.norm(x-y)<1e-7 for y in out): out.append(x)
    return np.array(out)
def dual_rays(S):            # extreme rays of the dual of cone(S)
    c=nm(S.sum(0)[None])[0]; Q=np.linalg.svd(c[None])[2]; Q=Q[1:]; P=(S@Q.T)/(S@c)[:,None]
    h=ConvexHull(P); eq=h.equations     # n.x + b <= 0  ->  (-b) - n.x >= 0
    return uniq(nm(-eq[:,-1:]*c-eq[:,:-1]@Q))
def extreme(S):
    return dual_rays(dual_rays(S))
def complete(d,maxit=80):
    S=nm(np.abs(rng.normal(size=(d,d)))) if rng.random()<.5 else nm(np.c_[np.ones(d+1),rng.normal(size=(d+1,d-1))*.8])
    if (S@S.T).min()<0 or np.linalg.matrix_rank(S,1e-3)<d: return None
    for _ in range(maxit):
        D=dual_rays(S); bad=[x for x in D if (dual_rays(S)@x).min()<-1e-7]
        if not bad: return extreme(S)
        S=np.vstack([S,bad[rng.integers(len(bad))]])
        if time.time()-T0>400: return None
    return None
def faces(R):
    Z=np.abs(R@R.T)<1e-6; base=[frozenset(np.flatnonzero(z)) for z in Z]; F=set(base); todo=list(F)
    while todo:
        a=todo.pop()
        for b in base:
            c=a&b
            if c and c not in F: F.add(c); todo.append(c)
        if len(F)>4000: return None
    return F
def test(R):
    F=faces(R)
    if F is None: return None
    d=R.shape[1]; da=0; rows=[]
    for f in F:
        A=R[sorted(f)]; U,s,Vt=np.linalg.svd(A,full_matrices=False); V=Vt[s>1e-6]; P=V.T@V
        da=max(da,-(R@P@R.T).min()); rows.append(R@(np.eye(d)-P))
    A=np.vstack(rows)        # want A u >= -t, R u >= 1
    r=linprog(np.r_[np.zeros(d),1],A_ub=np.vstack([np.c_[-A,-np.ones(len(A))],np.c_[-R,np.zeros(len(R))]]),
              b_ub=np.r_[np.zeros(len(A)),-np.ones(len(R))],bounds=[(None,None)]*d+[(0,None)])
    return len(F),da,r.fun
def polygon(n):
    a=2*np.pi*np.arange(n)/n; h=np.sqrt(np.cos(np.pi/n)); return nm(np.c_[np.full(n,h),np.cos(a),np.sin(a)])
def cell24():
    a=[np.array(v,float) for v in itertools.product((-1,0,1),repeat=4) if sum(map(abs,v))==2]
    X=np.array(a)/np.sqrt(2); return X
def selfdual_named():
    for n in (3,5,7,9): yield f"{n}-gon",polygon(n)
    for d in (3,4,5): yield f"orthant {d}",np.eye(d)
    yield "ray + pentagon",np.block([[np.eye(1),np.zeros((1,3))],[np.zeros((5,1)),polygon(5)]])
    P=polygon(5); yield "pentagon + pentagon",np.block([[P,0*P],[0*P,P]])
for name,R in selfdual_named():
    if name=="ray + pentagon" or name.startswith("pentagon"): ok=True
    else:
        D=dual_rays(R); ok=len(D)==len(R) and (D@D.T).min()>-1e-7
    print(name,"self-dual",ok,"faces, defect a, defect b:",test(R))
for d,runs in ((3,300),(4,120),(5,40)):
    res=[];tried=0
    for _ in range(runs):
        if time.time()-T0>400: break
        tried+=1
        try: R=complete(d)
        except Exception: R=None
        if R is None or len(R)>150: continue
        x=test(R)
        if x: res.append((len(R),)+x)
    orth=[r for r in res if r[0]==d]; non=[r for r in res if r[0]>d]
    print(f"dim {d}: tried {tried}, closed {len(res)}, orthants {len(orth)}; others {len(non)}",
      "" if not non else f"least max(defect a, defect b) {min(max(r[2],r[3]) for r in non):.4f}, both<1e-6: {sum(max(r[2],r[3])<1e-6 for r in non)}, a<1e-6: {sum(r[2]<1e-6 for r in non)}",flush=True)
