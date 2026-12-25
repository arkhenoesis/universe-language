"""S-0002: T1-T4, where the partner sits (c), on invented states. Fixed seed."""
import numpy as np
from itertools import combinations
from scipy.optimize import linprog
rng = np.random.default_rng(20261225)
def red(rho, dims, keep):
    n = len(dims); t = rho.reshape(dims*2); idx = list(range(n)); 
    a = list(range(n)); b = [i if i not in keep else n+i for i in range(n)]
    return np.einsum(t, a+b, [i for i in keep]+[n+i for i in keep]).reshape((int(np.prod([dims[i] for i in keep])),)*2)
imp = lambda r: 1 - np.linalg.eigvalsh(r)[-1]
def Q(v): return max(0., 2*max(v)-sum(v))
def rand(D, r):
    g = rng.normal(size=(D, r))+1j*rng.normal(size=(D, r)); g = g*np.exp(-rng.exponential(2, r)*np.arange(r)); m = g @ g.conj().T; return m/np.trace(m).real
def h(x): x = np.clip(x, 1e-300, 1); y = np.clip(1-x, 1e-300, 1); return -x*np.log2(x)-y*np.log2(y)
def ent(r): e = np.linalg.eigvalsh(r); e = e[e > 1e-14]; return -(e*np.log2(e)).sum()
# T1 any sizes, near-product states included
worst = 9; speaks = 0
for _ in range(6000):
    n = rng.integers(2, 5); dims = [int(x) for x in rng.integers(2, 4, n)]; D = int(np.prod(dims))
    p = 1
    for d in dims: p = np.kron(p, rand(d, d) if rng.random() < .4 else rand(d, 1))
    w = rng.random()**3; rho = (1-w)*p + w*rand(D, int(rng.integers(1, 5)))
    v = [imp(red(rho, dims, [i])) for i in range(n)]
    worst = min(worst, imp(rho)-Q(v)); speaks += Q(v) > 1e-9
    assert imp(rho) <= sum(v)+1e-9
print('T1: smallest impurity - Q over 6000 states:', f'{worst:.2e}', 'Q speaks in', speaks)
# T2 explicit states of even parity
def state(v):
    """pure state of len(v) qubits with these smaller eigenvalues, v neutral"""
    n = len(v); k = int(np.argmax(v)); psi = np.zeros(2**n)
    if abs(2*v[k]-sum(v)) < 1e-6 and sum(v) > 0:      # edge: one solution, written down directly (a solver fails here for amounts below its tolerance)
        w = np.array(v, float); w[k] = sum(w)-w[k]; psi[0] = np.sqrt(1-w[k])
        for j in range(n):
            if j != k: psi[(1 << (n-1-k)) | (1 << (n-1-j))] = np.sqrt(w[j])
        return psi
    ev = [x for x in range(2**n) if bin(x).count('1') % 2 == 0]
    A = np.array([[x >> (n-1-i) & 1 for x in ev] for i in range(n)]+[[1]*len(ev)]); r = linprog(np.zeros(len(ev)), A_eq=A, b_eq=list(v)+[1])
    assert r.status == 0; psi = np.zeros(2**n); psi[ev] = np.sqrt(np.clip(r.x, 0, None)); return psi/np.linalg.norm(psi)
err = 0; loud = 0
for _ in range(1500):
    n = int(rng.integers(1, 7)); v = rng.random(n)/2*(rng.random(n)**rng.integers(0, 4)); q = Q(v)
    psi = state(list(v)+[q]); full = np.outer(psi, psi); whole = red(full, [2]*(n+1), list(range(n)))
    got = [red(whole, [2]*n, [i]) for i in range(n)]
    err = max(err, max(abs(imp(g)-x) for g, x in zip(got, v)), max(abs(g[0, 1]) for g in got))
    e = np.linalg.eigvalsh(whole)[::-1]; err = max(err, abs(e[0]-1+q), abs(e[1]-q)); loud += q > 0
print('T2: 1500 built wholes, largest deviation', f'{err:.1e}', '; Q > 0 in', loud)
# T3 concave measures
bad = 0; silent_speaks = 0; gap = 9; f2 = lambda x: 2*x*(1-x)
for _ in range(200000):
    n = rng.integers(2, 7); v = rng.random(n)/2*(rng.random(n)**rng.integers(0, 4)); k = v.argmax(); q = Q(v)
    for f in (h, f2):
        old = f(v[k]) - sum(f(x) for i, x in enumerate(v) if i != k)
        silent_speaks += (q == 0 and old > 1e-12); bad += old > f(q)+1e-12
print('T3: older test speaks while Q silent:', silent_speaks, '; older number larger:', bad)
# T4 separable wholes
w4 = 9
for _ in range(3000):
    n = int(rng.integers(2, 4)); dims = [2]*n; rho = 0; p = rng.dirichlet([.3]*int(rng.integers(1, 7)))
    for x in p:
        s = 1
        for d in dims: s = np.kron(s, rand(d, 1))
        rho = rho + x*s
    w4 = min(w4, imp(rho)-max(imp(red(rho, dims, [i])) for i in range(n)))
print('T4: smallest impurity - max v over 3000 separable states:', f'{w4:.1e}')
# (c) k and the unseen rest are entangled when Q > 0
c = 0; w5 = 9
for _ in range(4000):
    n = int(rng.integers(2, 5)); v = rng.random(n)/2*(rng.random(n)**3); q = Q(v)
    if q < 1e-3: continue
    psi = state(list(v)+[q]).astype(complex)
    psi = psi + .05*rng.random()*(rng.normal(size=psi.size)+1j*rng.normal(size=psi.size))/np.sqrt(psi.size); psi /= np.linalg.norm(psi)
    full = np.outer(psi, psi.conj()); u = [imp(red(full, [2]*(n+1), [i])) for i in range(n)]
    if Q(u) < 1e-3: continue
    k = int(np.argmax(u)); s = imp(red(full, [2]*(n+1), [k, n])); w5 = min(w5, u[k]-Q(u)-s); c += 1
    r = red(full, [2]*(n+1), [k, n]).reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    assert np.linalg.eigvalsh(r)[0] < 0
print('(c):', c, 'wholes with Q > 0: part k and partner always fail the separability test; v_k - Q - impurity(k+partner) >=', f'{w5:.1e}')
