# Second, stronger form: on each spotless day flux = slow level + a * (mean sunspot number of the N days before) + b * (same, N days after).
# A Sun that only turns: a = b. Real file, practice years only, BLIND: before the fit a coin per block of 81 days swaps "before" and "after".
# Printed: a+b (does not know the direction) and the noise of the lean (a-b)/(a+b). a-b itself is never formed without the coin.
import sys, site; sys.path.append(site.getusersitepackages())
import numpy as np
Y, SN, F = [], [], []
for l in open(sys.argv[1]):
    if l[0] == '#': continue
    c = l.split(); Y.append(int(c[0])); SN.append(float(c[24])); F.append(float(c[26]))
Y, SN, F = np.array(Y), np.array(SN), np.array(F); n = len(Y); SN[SN < 0] = np.nan
cs = np.concatenate([[0], np.nancumsum(SN)]); mean = lambda a, b: (cs[b] - cs[a]) / (b - a)
def rows(lo, hi, N):
    t = np.array([i for i in range(200, n - 200) if lo <= Y[i] <= hi and SN[i] == 0])
    return t, np.array([mean(i - N, i) for i in t]), np.array([mean(i + 1, i + 1 + N) for i in t]), np.array([mean(i - 182, i + 183) for i in t])
def fit(f, p, q, slow, cyc, w=None):
    M = np.column_stack([p + q, p - q, slow] + [cyc == c for c in np.unique(cyc)]).astype(float)
    return np.linalg.lstsq(M, f, rcond=None)[0][:2]
r = np.random.default_rng(56)
G = np.concatenate([[-1], np.where((F[1:] > 0) & (F[:-1] > 0), .5 * (F[1:] + F[:-1]), -1)])   # mean of two readings, centred on the hour of the sunspot count
for N in (3, 5, 7, 13, 27):
    t, p, q, s = rows(1947, 1987, N); f = G[t]; ok = f > 0; t, p, q, s, f = t[ok], p[ok], q[ok], s[ok], f[ok]
    med = np.median(f); good = abs(f - med) < 15; t, p, q, s, f = t[good], p[good], q[good], s[good], f[good]
    cyc = np.digitize(Y[t], [1959, 1970, 1981]); bl = t // 81; ub = np.unique(bl); S, L = [], []
    for _ in range(1500):
        c = dict(zip(ub, r.random(len(ub)) < .5)); k = np.array([c[x] for x in bl]); P, Q = np.where(k, q, p), np.where(k, p, q)
        a, b = fit(f, P, Q, s, cyc); S.append(a); L.append(b / a)          # b/a = (a-b)/(a+b)
    tt, pt, qt, st = rows(1988, 2026, N)
    print('N %2d: practice days %d blocks %d | (a+b)/2 = %.3f sfu per unit of sunspot number | noise of the lean (coin) %.2f | spread of before-after: practice %.2f, test %.2f (sunspot column only), test days %d -> noise of the lean expected in the test %.2f'
          % (N, len(f), len(ub), np.mean(S), np.std(L), np.std(p - q), np.std(pt - qt), len(tt), np.std(L) * np.std(p - q) / np.std(pt - qt) * np.sqrt(len(ub) / len(np.unique(tt // 81)))))
