"""How far does the four-contact law alone reach?  L_ij = exp(pi d_ij), n contacts in circular order.
Given: every quartet i<j<k<l obeys R_a,R_b >= 0 and exp(-pi R_a)+exp(-pi R_b) <= 1, i.e. with r = sqrt(L):
  r_ij r_kl <= r_ik r_jl , r_jk r_il <= r_ik r_jl , r_ik r_jl <= r_ij r_kl + r_jk r_il .
Question: largest c such that the matrix L^c (zero diagonal) keeps one positive eigenvalue for ALL such tables. c = 1 would give K for free.
Search: minimise over tables the second largest eigenvalue condition. x = log r, unknown; penalty + local search. Also the same without circular order (check: known value c = q(n)/2)."""
import numpy as np, sys
from itertools import combinations
from scipy.optimize import minimize
def setup(n):
    P = list(combinations(range(n), 2)); ix = {p: i for i, p in enumerate(P)}
    Q = np.array([[ix[i, j], ix[k, l], ix[j, k], ix[i, l], ix[i, k], ix[j, l]] for i, j, k, l in combinations(range(n), 4)])
    return P, Q
def cons(x, Q, circular):
    a = x[Q[:, 0]]+x[Q[:, 1]]; b = x[Q[:, 2]]+x[Q[:, 3]]; m = x[Q[:, 4]]+x[Q[:, 5]]
    A, B = np.exp(a-m), np.exp(b-m)
    if circular: return np.concatenate([m-a, m-b, A+B-1])
    return np.concatenate([A+B-1, 1+A-B, 1+B-A])
def second(x, n, P, c):
    M = np.zeros((n, n)); I = np.array(P); M[I[:, 0], I[:, 1]] = M[I[:, 1], I[:, 0]] = np.exp(2*c*x)
    s = np.sqrt(np.exp(2*c*np.array([x[[k for k, p in enumerate(P) if i in p]].mean() for i in range(n)])))   # gauge
    return np.linalg.eigvalsh(M/np.outer(s, s))
def worst(n, c, circular, tries, rng):
    P, Q = setup(n); best = (-9, None)
    for _ in range(tries):
        t = np.sort(rng.uniform(0, np.pi, n)); x0 = np.array([np.log(np.sin(t[j]-t[i])) for i, j in P])+rng.normal(0, .3, len(P))
        r = minimize(lambda x: -second(x, n, P, c)[-2]+1e-3*np.sum((x-x.mean())**2)*0, x0, method='SLSQP', bounds=[(-6, 6)]*len(P), constraints={'type': 'ineq', 'fun': lambda x: cons(x, Q, circular)}, options={'maxiter': 200})
        if cons(r.x, Q, circular).min() > -1e-7 and -r.fun > best[0]: best = (-r.fun, r.x)
    return best
if __name__ == '__main__':
    rng = np.random.default_rng(9)
    for n in (5, 6):
        for circ in (False, True):
            lo, hi, X = 0., 1.02, None
            for _ in range(7):
                c = (lo+hi)/2; w, x = worst(n, c, circ, 12 if n == 5 else 8, rng)
                if w > 1e-7: hi, X = c, x
                else: lo = c
            print('contacts', n, 'circular order' if circ else 'any order    ', 'smallest c found that fails: %.4f' % hi, '(largest without a failure %.4f)' % lo, 'known q(n)/2:', round({5: np.log2(3)/2, 6: np.log2(1.5)}[n], 4), flush=True)
            if X is not None and circ:
                P, Q = setup(n); print('   table r =', {(i+1, j+1): round(float(np.exp(X[k]-X.max())), 3) for k, (i, j) in enumerate(P)}, 'smallest constraint %.1e' % cons(X, Q, circ).min())
