"""Whole sizes, K AND opposites (each value of size <= M/(K+1) has a left and a right opposite inside the table): below 1/2 possible?"""
import time, sys
from fractions import Fraction as F
from sat_rules import solve
K = int(sys.argv[1])
for M in map(int, sys.argv[3].split(',')):
    t = time.time(); r = solve(3, M, F(1, 2), K=K, opp=sys.argv[2] == 'opp', strict=True) is not None
    print(f'K={K} {sys.argv[2]} M={M}: below 1/2 possible: {r} ({time.time()-t:.0f}s)', flush=True)
