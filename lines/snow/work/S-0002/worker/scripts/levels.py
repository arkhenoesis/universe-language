"""S-0002 (a): parts with more than two levels. Largest weight t of a pure vector with t*psi_i <= rho_i for all i."""
import numpy as np
from itertools import product
from scipy.optimize import linprog, minimize
rng = np.random.default_rng(7)
def Q(s): v = [1-max(a) for a in s]; return max(0., 2*max(v)-sum(v))
def simple(s):
    """linear programme with the necessary rank conditions tail_k(prod r_j) <= sum tail_j(r_j)"""
    s = [np.sort(a)[::-1] for a in s]; d = [len(a) for a in s]; n = len(s); off = np.cumsum([0]+d); D = off[-1]
    A, b = [], []; Ae, be = [], []
    for i in range(1, n):
        r = np.zeros(D); r[:d[0]] = 1; r[off[i]:off[i+1]] = -1; Ae.append(r); be.append(0)
    for i in range(n):
        for a in range(d[i]-1): r = np.zeros(D); r[off[i]+a+1] = 1; r[off[i]+a] = -1; A.append(r); b.append(0)
        o = [j for j in range(n) if j != i]
        for rk in product(*[range(1, d[j]+1) for j in o]):
            p = int(np.prod(rk))
            if p < d[i]:
                r = np.zeros(D); r[off[i]+p:off[i+1]] = 1
                for j, q in zip(o, rk): r[off[j]+q:off[j+1]] -= 1
                A.append(r); b.append(0)
    c = np.zeros(D); c[:d[0]] = -1
    return 1+linprog(c, A_ub=A, b_ub=b, A_eq=Ae, b_eq=be, bounds=[(0, x) for x in np.concatenate(s)]).fun
def bravyi(s):
    """exact for 2 x 2 x (up to 4), from Bravyi's conditions; variables a, b, m1..m4"""
    vA, vB = 1-max(s[0]), 1-max(s[1]); c = np.sort(s[2])[::-1]; c = np.concatenate([c, np.zeros(4-len(c))])
    A, b = [], []
    def le(r, x): A.append(r); b.append(x)
    le([-1,0,0,0,1,1],0); le([0,-1,0,0,1,1],0); le([-1,-1,0,1,1,2],0)
    for s1 in (1,-1): le([s1,-s1,-1,0,1,0],0); le([s1,-s1,0,-1,0,1],0)
    le([-1,0,1,1,1,1],1-vA); le([0,-1,1,1,1,1],1-vB); le([2,0,-1,-1,-1,-1],0); le([0,2,-1,-1,-1,-1],0)
    for i in range(3): r = [0]*6; r[3+i] = 1; r[2+i] = -1; le(r, 0)
    return 1+linprog([0,0,-1,-1,-1,-1], A_ub=A, b_ub=b, bounds=[(0,vA),(0,vB)]+[(0,x) for x in c]).fun
def search(s, starts=6):
    """direct search, from below: a found vector gives a true upper limit on the least impurity"""
    d = [len(a) for a in s]; D = int(np.prod(d)); n = len(d); w = [1/np.sqrt(np.asarray(a)) for a in s]
    def ev(x, p):
        psi = (x[:D]+1j*x[D:]).reshape(d); psi = psi/np.linalg.norm(psi); tot = 0; top = 0; G = np.zeros(d, complex)
        for i in range(n):
            m = np.moveaxis(psi, i, 0).reshape(d[i], -1)*w[i][:, None]; e, u = np.linalg.eigh(m @ m.conj().T); top = max(top, e[-1]); tot += (np.clip(e, 0, None)**p).sum()
        return top if p is None else tot**(1/p)
    best = 9
    for _ in range(starts):
        x = rng.normal(size=2*D)
        for p in (4, 16, 60, 200): x = minimize(ev, x, args=(p,), method='BFGS', options={'maxiter': 150}).x
        psi = (x[:D]+1j*x[D:]).reshape(d); psi /= np.linalg.norm(psi)
        best = min(best, max(np.linalg.eigvalsh((lambda m: m @ m.conj().T)(np.moveaxis(psi, i, 0).reshape(d[i], -1)*w[i][:, None]))[-1] for i in range(n)))
    return 1-1/best
# two parts: exact value = half the sum of differences of sorted spectra (Klyachko 2004, Th. 6.3.1)
m = 0
for _ in range(500):
    a, b = [np.sort(rng.dirichlet([1]*int(rng.integers(2, 6))))[::-1] for _ in range(2)]; k = max(len(a), len(b))
    tv = abs(np.pad(a, (0, k-len(a)))-np.pad(b, (0, k-len(b)))).sum()/2; m = max(m, abs(simple([a, b])-tv)); assert Q([a, b]) <= tv+1e-12
print('two parts, 500 draws: programme equals half the l1 distance up to', f'{m:.1e}')
m = max(abs(simple([[1-x, x] for x in v])-Q([[1-x, x] for x in v])) for v in rng.random((500, 4))/2)
print('four two-state parts: programme equals Q up to', f'{m:.1e}')
print('smallest case where Q is not tight, 2 x 3, (1/2,1/2) and (1/3,1/3,1/3): Q', round(Q([[.5,.5],[1/3]*3]), 4), 'exact', round(simple([[.5,.5],[1/3]*3]), 4))
rows = [([.5,.5],[.6,.4],[1/3]*3), ([.7,.3],[.55,.45],[.4,.35,.25]), ([.8,.2],[.6,.4],[.5,.3,.2]), ([.9,.1],[.5,.5],[.45,.3,.15,.1])]
print('2 x 2 x d:  Q | simple programme | exact by Bravyi | direct search')
for s in rows: print('  ', s, *(round(float(f(s)), 4) for f in (Q, simple, bravyi, search)))
g = [(Q(s), simple(s), bravyi(s)) for s in [[np.sort(rng.dirichlet([1]*k))[::-1] for k in (2, 2, 3)] for _ in range(2000)]]
g = np.array(g); assert (g[:, 0] <= g[:, 1]+1e-8).all() and (g[:, 1] <= g[:, 2]+1e-8).all()
print('2000 random 2 x 2 x 3: Q exact in', round((g[:,2]-g[:,0] < 1e-7).mean(), 3), ', simple exact in', round((g[:,2]-g[:,1] < 1e-7).mean(), 3), ', largest gaps', (g[:,2]-g[:,0]).max().round(3), (g[:,2]-g[:,1]).max().round(3))
