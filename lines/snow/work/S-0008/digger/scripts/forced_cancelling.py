"""Which cancellations are forced? Same demands as smallest_open_sum.py (kinds interchangeable, sums never above the total).
Part 1: forbid 0 in a_r + b_s for ONE pair (r,s). 'forced' = no rule left, a proof.
Part 2: forbid ONE other answer. (Two kinds against one: two_against_one.py.)"""
import time
from smallest_open_sum import *
t0 = time.time()
print('part 1: is 0 in a_r + b_s forced?')
for r, s in ((2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (5, 1), (6, 1), (5, 2), (4, 3)):
    res = 'not forced up to 7'
    for N in range(r+s, 8):
        if not solve(N, lambda x, y, w: w == O and {x[1], y[1]} == {r, s})[0]: res = 'FORCED (totals <= %d)' % N; break
    print('  a%d + b%d: %s' % (r, s, res), ' %.0fs' % (time.time()-t0), flush=True)
print('part 2: is this answer forced in a_r + b_s?  (own kinds a or b / size)')
for r, s in ((1, 1), (2, 1), (2, 2), (3, 1)):
    for t in range(1, r+s+1):
        res = 'free up to 6'
        for N in range(r+s, 7):
            if not solve(N, lambda x, y, w: {x[1], y[1]} == {r, s} and w[1] == t)[0]: res = 'FORCED (totals <= %d)' % N; break
        print('  a%d + b%d, some answer of size %d: %s' % (r, s, t, res), flush=True)
