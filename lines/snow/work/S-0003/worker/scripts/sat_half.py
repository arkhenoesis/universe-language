"""Whole sizes: is a defect strictly below 1/2 possible? (larger M only adds conditions, so one 'no' holds for all larger M)"""
import time
from fractions import Fraction as F
from sat_rules import solve
for K in (3, 4, 5, 6):
    for M in range(6, 13):
        t = time.time(); r = solve(3, M, F(1, 2), K=K, strict=True) is not None; print(f'K={K} M={M}: below 1/2 possible: {r} ({time.time()-t:.0f}s)', flush=True)
        if not r or time.time()-t > 60: break
