"""Critic 1, pilot for critique_plan4.md. NOT the search: every goal is made from a planted table that has negative weights.
Difference to planted_unseen.py: the goal does not tell the climb the planted numbers. As in the real rule a weight that is >= 0 in the table must only be >= 0,
the weight of 0 in AB and AC must reach a wish drawn below the planted value, and a negative weight must not be worse than in the table.
So a solution exists for sure. Tables: at most 5 negative weights of 21. Own seeds 9900+. Run with PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1"""
import os, sys, time, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'worker'))
from multiprocessing import Pool
from climb import *
FAM = {'F1 real': F1r(), 'F1 complex': F1c(), 'F2 hyperbola': F2h()}
def tables():
    r = np.random.default_rng(9900); J = []
    for nm, F in FAM.items():
        c = 0
        while c < 3:
            x = start(F, r); w = weights(F, x)[0]
            if (w < -1e-9).sum() <= 5 and min(w[0], w[7]) > .01 and cond(F, x) < 1e4: J.append((nm, x)); c += 1
    return J
def job(a):
    i, (nm, x0), n = a; F = FAM[nm]; w = weights(F, x0)[0]; r = np.random.default_rng(9910+i); hit = [0, 0]; near = 0; t = time.time()
    for z in range(n):
        b = np.minimum(w, 0); b[[0, 7]] = [10**r.uniform(-3, np.log10(v)) for v in w[[0, 7]]]; E = F.face(r) if z % 2 else (); x, s = climb(F, start(F, r, E), b, E)
        if s < -1e-9 and len(E): x, s = climb(F, x, b)
        hit[z % 2] += s >= -1e-9
    return i, nm, int((w < -1e-9).sum()), float(w.min()), hit, n, time.time()-t
if __name__ == '__main__':
    with Pool(2) as P:
        for i, nm, neg, lo, hit, n, t in P.imap(job, [(i, t, 60) for i, t in enumerate(tables())]):
            print("%d %-13s negative weights %d, lowest %.2f | goal reached by %d free and %d face starts of %d each  (%.0f s)" % (i, nm, neg, lo, *hit, n//2, t), flush=True)
