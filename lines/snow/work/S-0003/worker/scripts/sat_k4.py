"""Least defect for K = 4 on whole sizes, by bisection over all fractions between 1/3 and 1/2; prints the rule found."""
import time, sys
from fractions import Fraction as F
from sat_rules import solve
for K, Ms in ((4, (8, 10, 12)), (6, (8, 10))):
    for M in Ms:
        t = time.time(); c = sorted({F(a, b) for b in range(3, M+1) for a in range(b+1) if F(1, 4) <= F(a, b) <= F(1, 2)}); lo, hi = 0, len(c)-1; best = None
        while lo < hi:
            m = (lo+hi)//2; r = solve(3, M, c[m], K=K)
            if r: hi, best = m, r
            else: lo = m+1
        print(f'K={K} M={M}: least worst defect {c[lo]} = {float(c[lo]):.4f} ({time.time()-t:.0f}s)', flush=True)
        if M == Ms[-1] and best:
            name = lambda z: '0' if z[1] == 0 else 'abc'[z[0]]+str(z[1])
            for k, l in ((0,1),(1,0),(0,2),(2,0),(1,2),(2,1)):
                print('  ', 'abc'[k]+'+'+'abc'[l]); [print('     ', 'abc'[k]+str(r), ' '.join(name(best[(k,r),(l,s)]).rjust(4) for s in range(1, M-r+1))) for r in range(1, 7)]
