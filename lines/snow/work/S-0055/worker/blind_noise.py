# Noise for the design, from the REAL file, blind to the answer: every run of spotless days is turned round in time
# by a coin before anything is added up, so "after the last spot" and "before the next spot" cannot be told apart.
# Test years: only the sunspot column is used, and only to count runs. use: python3 -I blind_noise.py FILE
import sys, site; sys.path.append(site.getusersitepackages())
import numpy as np
Y, SN, F = [], [], []
for l in open(sys.argv[1]):
    if l[0] == '#': continue
    c = l.split(); Y.append(int(c[0])); SN.append(int(c[24])); F.append(float(c[26]))
Y, SN, F = np.array(Y), np.array(SN), np.array(F)
def runs(lo, hi):
    z = (SN == 0) & (Y >= lo) & (Y <= hi); out = []; i = 0
    while i < len(z):
        if z[i]:
            j = i
            while j < len(z) and z[j]: j += 1
            out.append((i, j)); i = j
        else: i += 1
    return out
for lo, hi, n in ((1947, 1987, 'practice'), (1988, 2026, 'test, counts only')):
    L = np.array([b - a for a, b in runs(lo, hi)])
    print(n, lo, hi, 'spotless days', L.sum(), 'runs', len(L), '| runs of at least 3,4,6,8,12,20 days:', [(L >= k).sum() for k in (3, 4, 6, 8, 12, 20)])
P = [F[a:b].copy() for a, b in runs(1947, 1987)]; bad = sum((p <= 0).any() for p in P); print('practice runs with a missing flux', bad)
P = [p for p in P if (p > 0).all()]
for m, k in ((6, 2), (6, 3), (8, 3), (12, 4)):
    Q = [p for p in P if len(p) >= m]; d = np.array([p[:k].mean() - p[-k:].mean() for p in Q])          # sign is thrown away below
    e = np.array([(p[:k].mean() + p[-k:].mean()) / 2 - np.median(p) for p in Q])                          # even part: allowed, blind to direction
    r = np.random.default_rng(55); D = [np.mean(d * r.choice([-1, 1], len(d))) for _ in range(4000)]
    print('runs >= %d, edge %d days: n %d | edge above middle (both edges alike) %.2f +- %.2f | spread of one difference %.2f | noise of the mean difference, coin %.2f sfu' % (m, k, len(Q), e.mean(), e.std() / len(e)**.5, np.sqrt(np.mean(d**2)), np.std(D)))
