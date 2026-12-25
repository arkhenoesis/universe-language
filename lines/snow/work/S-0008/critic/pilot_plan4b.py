"""Critic 1, second pilot for critique_plan4.md. NOT the search: every goal is made from a random table that has negative weights, so a solution exists for sure.
Three ways in which all kinds can cancel: I = 0 in AB and in AC; II = 0 in AB, B in AC; III = 0 in AB, B^2 in AC. Goal as in pilot_plan4.py: planted numbers not told,
weights >= 0 where the table has them, wishes below the planted value, a negative weight not worse than in the table. At most 6 negative weights of 21."""
import os, sys, time, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'worker'))
from multiprocessing import Pool
from climb import *
FAM = {'F1 real': F1r(), 'F1 complex': F1c(), 'F2 hyperbola': F2h(), 'F2 line': F2l()}
WAY = {'I': (0, 7), 'II': (0, 10), 'III': (0, 11)}           # order 1,A,AA,B,BB,C,CC in AB (0-6), AC (7-13), BC (14-20)
def tables():
    r = np.random.default_rng(9950); J = []
    for way, q in WAY.items():
        for nm, F in FAM.items():
            c = 0
            while c < 3:
                x = start(F, r); w = weights(F, x)[0]
                if (w < -1e-9).sum() <= 6 and w[list(q)].min() > .01 and cond(F, x) < 1e4: J.append((way, nm, x)); c += 1
    return J
def job(a):
    i, (way, nm, x0), n = a; F = FAM[nm]; q = list(WAY[way]); w = weights(F, x0)[0]; r = np.random.default_rng(9960+i); hit = [0, 0]; t = time.time()
    for z in range(n):
        b = np.minimum(w, 0); b[q] = [10**r.uniform(-3, np.log10(v)) for v in w[q]]; E = F.face(r) if z % 2 else (); x, s = climb(F, start(F, r, E), b, E)
        if s < -1e-9 and len(E): x, s = climb(F, x, b)
        hit[z % 2] += s >= -1e-9
    return i, way, nm, int((w < -1e-9).sum()), hit, n, time.time()-t
if __name__ == '__main__':
    with Pool(2) as P:
        for i, way, nm, neg, hit, n, t in P.imap(job, [(i, t, 60) for i, t in enumerate(tables())]):
            print("%2d way %-3s %-13s negative weights %d | goal reached by %2d free and %2d face starts of %d each  (%.0f s)" % (i, way, nm, neg, *hit, n//2, t), flush=True)
