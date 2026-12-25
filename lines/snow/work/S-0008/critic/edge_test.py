"""Critic 1, for critique_plan4.md. Does worker/exact_hit.py turn a found table into a hit? NOT the search: goals from random tables with negative weights (as in the pilots).
The climb stops as soon as the least margin is >= -1e-10. Compare: judge at once, and judge after climbing on to the largest margin."""
import os, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'worker'))
from climb import *
from exact_hit import judge, Q
from pilot_plan4 import FAM, tables
for i, (nm, x0) in enumerate(tables()):
    F = FAM[nm]; w = weights(F, x0)[0]; r = np.random.default_rng(9910+i); k = 0
    for z in range(60):
        b = np.minimum(w, 0); b[[0, 7]] = .5*w[[0, 7]]; x, s = climb(F, start(F, r), b)
        if s < -1e-9: continue
        y, u = climb(F, x, b, stop=np.inf); g = [Q(float(v)) for v in b]
        print("%-13s margin at the stop %9.1e -> %-17s | climbed on: margin %9.1e -> %s" % (nm, s, judge(nm, x, 2, g)[0], u, judge(nm, y, 2, g)[0]), flush=True); k += 1
        if k == 3: break
