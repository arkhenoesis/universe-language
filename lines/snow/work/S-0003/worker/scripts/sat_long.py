import time
from fractions import Fraction as F
from sat_rules import solve, least
for K in (2, 3):
    lo = None
    for M in range(9, 13):
        t = time.time(); r = solve(3, M, F(2, 3), K=K, strict=True); print(f'K={K} n=3 M={M}: a rule with defect below 2/3 exists: {r is not None} ({time.time()-t:.0f}s)', flush=True)
        if r and time.time()-t < 25:
            for d in (F(3, 5), F(5, 8), F(1, 2), F(5, 9), F(4, 7), F(7, 11), F(7, 12)):
                if solve(3, M, d, K=K) is None: lo = max(lo or d, d)
            print('    not possible at', lo, f'({time.time()-t:.0f}s)', flush=True)
        if time.time()-t > 80: break
