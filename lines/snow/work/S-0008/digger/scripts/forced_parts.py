"""Part 3 of forced_cancelling.py plus: do ALL pairs of equal parity have to cancel? Whole sizes, answers whole too."""
import sys, time
from smallest_open_sum import *
t0 = time.time()
for nm, w0 in (('size 1', 1), ('size 2', 2)):
    r = [N for N in (3, 4, 5, 6) if not solve(N, lambda x, y, w: x[1] == y[1] == 1 and w[1] not in (0, w0))[0]]
    print('a1 + b1 with 0 and answers of', nm, 'only:', 'impossible (totals <= %d)' % r[0] if r else 'possible up to 6', flush=True)
print('a1 + b1 = {0} only:', 'possible' if solve(3, lambda x, y, w: x[1] == y[1] == 1 and w != O)[0] else 'impossible (totals <= 3)', flush=True)
for r, s in ((3, 1), (4, 2), (5, 1), (5, 3), (6, 2), (7, 1)):
    print('interchangeable kinds, 0 in a%d + b%d:' % (r, s), 'not forced at' if solve(r+s, lambda x, y, w: w == O and {x[1], y[1]} == {r, s})[0] else 'FORCED at', 'totals <=', r+s, '%.0fs' % (time.time()-t0), flush=True)
for r, s in ((3, 1), (4, 2)):
    f = lambda x, y, w: w == O and ((x == (0, r) and y == (1, s)) or (y == (0, r) and x == (1, s)))
    for N in (4, 5, 6):
        if N >= r+s: print('kinds may differ, 0 in a%d + b%d:' % (r, s), 'not forced at' if solve(N, f, False)[0] else 'FORCED at', 'totals <=', N, '%.0fs' % (time.time()-t0), flush=True)
