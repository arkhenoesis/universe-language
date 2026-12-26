# Facts the invented Suns must match. Sunspot column: all years. Radio flux: practice years only, and only the part that does not
# know before from after (sum of both sides, sizes of the remainder). use: python3 -I facts.py FILE   (FILE: flux of 1988 on masked)
import sys, site; sys.path.append(site.getusersitepackages())
import numpy as np
Y, SN, F = [], [], []
for l in open(sys.argv[1]):
    if l[0] == '#': continue
    c = l.split(); Y.append(int(c[0])); SN.append(float(c[24])); F.append(float(c[26]) if int(c[0]) < 1988 else -1.)
Y, SN, F = np.array(Y), np.array(SN), np.array(F); n = len(Y); cs = np.concatenate([[0], np.cumsum(np.maximum(SN, 0))]); m = lambda a, b: (cs[b] - cs[a]) / (b - a)
G = np.concatenate([[-1], np.where((F[1:] > 0) & (F[:-1] > 0), .5 * (F[1:] + F[:-1]), -1)])
for nm, lo, hi in (('practice', 1947, 1987), ('test', 1988, 2026)):
    t = np.array([i for i in range(200, n - 200) if lo <= Y[i] <= hi and SN[i] == 0]); z = np.r_[False, (SN == 0) & (Y >= lo) & (Y <= hi), False].astype(int)
    st = np.flatnonzero(np.diff(z) == 1); L = np.flatnonzero(np.diff(z) == -1) - st
    p, q, s = m(t - 5, t), m(t + 1, t + 6), m(t - 182, t + 183)
    print(nm, 'spotless days', len(t), 'spells', len(L), 'spells >= 3,6,12,20:', [int((L >= k).sum()) for k in (3, 6, 12, 20)], '| sd of p-q %.1f, of p+q %.1f, mean p %.1f q %.1f, corr p,q %.2f, slow mean %.1f' % ((p - q).std(), (p + q).std(), p.mean(), q.mean(), np.corrcoef(p, q)[0, 1], s.mean()))
    i = t[(SN[t - 1] > 0)]; j = t[(SN[t + 1] > 0)]; print('   last number before a spell: mean %.1f, first after: %.1f; share of days (all) below 12: %.3f' % (SN[i - 1].mean(), SN[j + 1].mean(), ((SN[(Y >= lo) & (Y <= hi)] > 0) & (SN[(Y >= lo) & (Y <= hi)] < 12)).mean()))
    print('   spotless days by year', {int(y): int((Y[t] == y).sum()) for y in np.unique(Y[t])})
    print('   p at 5-day windows wholly spotless: %.2f, q: %.2f, both: %.2f' % ((p == 0).mean(), (q == 0).mean(), ((p == 0) & (q == 0)).mean()))
t = np.array([i for i in range(200, n - 200) if 1947 <= Y[i] <= 1987 and SN[i] == 0]); t = t[G[t] > 0]; f = G[t]; k = abs(f - np.median(f)) < 15; t, f = t[k], f[k]
cyc = np.digitize(Y[t], [1959, 1970, 1981]); M = np.column_stack([m(t - 5, t) + m(t + 1, t + 6), m(t - 182, t + 183)] + [cyc == c for c in np.unique(cyc)]).astype(float)
c = np.linalg.lstsq(M, f, rcond=None)[0]; r = f - M @ c; R = np.full(n, np.nan); R[t] = r
print('practice, even model: sum/2 %.3f slow %.3f levels' % (c[0], c[1]), np.round(c[2:], 1), 'remainder sd %.2f' % r.std(), 'its likeness at lags 1,2,3,5,7,10,14,20,27,40,60:', [round(float(np.nanmean(R[g:] * R[:-g]) / r.var()), 2) for g in (1, 2, 3, 5, 7, 10, 14, 20, 27, 40, 60)])
