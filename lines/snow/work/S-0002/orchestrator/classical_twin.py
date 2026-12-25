"""Classical twin of the two-state statement. Three yes/no lists with chances v_i of 'yes'; a whole is a joint table (8 cells).
M_k = largest possible sum of the k biggest cells. A best table exists exactly if one table reaches all M_k at once.
Linear programmes, exact choice of which cells are the biggest (all chains of cells up to the end)."""
import sys, time
from itertools import combinations, permutations
import numpy as np
from scipy.optimize import linprog
def setup(v):
    n = len(v); cells = [tuple((c >> i) & 1 for i in range(n)) for c in range(2**n)]
    A = np.array([[1]*len(cells)]+[[c[i] for c in cells] for i in range(n)], float); return A, np.array([1, *v])
def best(A, b, cells):
    c = np.zeros(A.shape[1]); c[list(cells)] = -1
    return -linprog(c, A_eq=A, b_eq=b, bounds=(0, 1), method='highs').fun
def study(v, tol=1e-7):
    A, b = setup(v); N = A.shape[1]; M = [max(best(A, b, s) for s in combinations(range(N), k)) for k in range(1, len(v)+1)]
    # corners have at most n+1 nonzero cells, so only M_1..M_n matter; look for one table reaching all of them along a chain
    for chain in permutations(range(N), len(M)):
        R = np.zeros((len(M), N))
        for k in range(len(M)): R[k, list(chain[:k+1])] = -1
        r = linprog(np.zeros(N), A_ub=R, b_ub=-np.array(M)+tol, A_eq=A, b_eq=b, bounds=(0, 1), method='highs')
        if r.status == 0: return M, r.x
    return M, None
if __name__ == "__main__":
    for v in ((.5, .4, .2), (.5, .4), (.3, .2, .1), (.5, .5, .5)):
        M, x = study(v); print("v", v, "largest sums of the top 1, 2, ..:", np.round(M, 4), "best table:", "none" if x is None else np.round(np.sort(x)[::-1][:5], 4))
    rng = np.random.default_rng(12); t = time.time(); none = tot = 0
    while time.time()-t < 40 and tot < 60:
        tot += 1; none += study(tuple(rng.uniform(0, .5, 3)))[1] is None
    print("random lists of three:", tot, "without a best table:", none)
