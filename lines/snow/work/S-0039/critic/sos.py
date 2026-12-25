"""Second way, from above: is 18 - 7(u1+u2+u3) + (1/2) sum_{ijk all different} u_i u_j u_k >= 0
for every three operators with u_i^2 = 1 ?  Sum of squares over words of length <= 2 (free product of three Z_2)."""
import itertools, numpy as np, cvxpy as cp
def red(w):
    o=[]
    for x in w:
        if o and o[-1]==x: o.pop()
        else: o.append(x)
    return tuple(o)
W=[()]+[(i,) for i in range(3)]+[(i,j) for i in range(3) for j in range(3) if i!=j]
target={():18.}; 
for i in range(3): target[(i,)]=-7.
for p in itertools.permutations(range(3)): target[p]=.5
n=len(W); G=cp.Variable((n,n),PSD=True); lam=cp.Variable(); co={}
for i,u in enumerate(W):
    for j,v in enumerate(W): co.setdefault(red(u[::-1]+v),[]).append(G[i,j])
con=[sum(co[w])==target.get(w,0)-(lam if w==() else 0) for w in co]
assert all(w in co for w in target)
p=cp.Problem(cp.Maximize(lam),con); p.solve(solver=cp.CLARABEL)
print("status",p.status,"largest constant that can be taken off:",lam.value)
print("words",W); print(np.round(G.value,4)); print("eigenvalues",np.round(np.linalg.eigvalsh(G.value),6))
