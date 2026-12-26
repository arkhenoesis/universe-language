"""After the result, a look: fault search. Flow moved by whole years at the test stations (R, B must be near 1); and on which day after a flood day gaps begin.
Args: worker folder, rdb, list, types"""
import sys; sys.path.insert(0, sys.argv[1]); from run import *
B4 = {l.split()[0]: l.split()[2] for l in open(sys.argv[3])}; S, _ = read(sys.argv[2])
ids = [s for s in B4 if s in S and (~np.isnan(S[s]["t"])).sum() >= 1000]; O = {s: window(~np.isnan(S[s]["t"]))[0] for s in ids}
ix = {d: i for i, d in enumerate(DATES)}; V = []
for k in (-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6):
    m = np.array([ix.get(dt.date(d.year + k, d.month, min(d.day, 28) if d.month == 2 else d.day), -1) for d in DATES]); a = np.zeros(4); b = np.zeros(4); mv = []
    for s in ids:
        q = np.where(m >= 0, S[s]["q"][m], np.nan); use = (O[s] < 2) & ~np.isnan(q); L = O[s] == 1; F = flood(q, use, MON); a += cR(use, F, L); b += cB(use, F, L)
    V.append((ratio(a), ratio(b))); print("flow moved by", k, "years: R %.3f B %.3f" % V[-1], flush=True)
print("mean", np.mean(V, 0).round(3), "sd", np.std(V, 0).round(3))
num = np.zeros(9); den = np.zeros(9); far = np.zeros(2)
for s in ids:
    q = S[s]["q"]; use = (O[s] < 2) & ~np.isnan(q); L = O[s] == 1; F = flood(q, use, MON); risk = np.zeros(N, bool); risk[1:] = use[1:] & use[:-1] & ~L[:-1]
    since = np.full(N, 99); c = 99
    for i in range(N): c = 0 if F[i] else c + 1; since[i] = min(c, 99)
    for j in range(9): u = risk & (since == j); num[j] += (u & L).sum(); den[j] += u.sum()
    u = risk & (since > 8); far += (u & L).sum(), u.sum()
print("gap begins, per 100 days at risk, by days since the last flood day 0..8:", (100 * num / den).round(2).tolist(), "later:", round(100 * far[0] / far[1], 2))
