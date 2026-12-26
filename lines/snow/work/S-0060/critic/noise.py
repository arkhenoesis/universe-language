"""Spread of R without any link, for several rules. Args: folder, practice basins, test list"""
from eng import *
import time; t0 = time.time(); rng = np.random.default_rng(1)
P = prep(); print("practice stations", len(P), "moves per station (min)", min(len(v) for v in P.values()), round(time.time() - t0), "s")
allk = sorted({k for v in P.values() for k in v})
for d in ("month", "year", "rise", "month1"):
    r = [pooled(np.array([cnt(P[s][k], lostmask(P[s][k], "none", 0, rng), d) for s in P if k in P[s]], float).sum(0)) for k in allk if sum(k in P[s] for s in P) > 15]
    print("27 practice stations, one common move, flood =", d, "moves", len(r), "mean", np.round(np.mean(r), 3), "sd", np.round(np.std(r), 3))
for sh in (False, True):
    R = {d: [] for d in ("month", "year", "rise")}; med = []; cov = {"st": 0, "b4": 0}; W = 150; less10 = []; wd = {"st": [], "b4": []}
    for w in range(W):
        D = draw(P, rng, sh); LM = [lostmask(P[s][k], "none", 0, rng) for _, s, k in D]; b = np.array([x[0] for x in D])
        for d in R:
            t = np.array([cnt(P[s][k], l, d) for (_, s, k), l in zip(D, LM)], float); R[d].append(pooled(t.sum(0)))
            if d == "month":
                med.append(np.median(stR(t))); keep = np.argsort(-t[:, [0, 2]].sum(1))[10:]; less10.append(pooled(t[keep].sum(0)))
                for n, q in (("st", np.arange(len(t))), ("b4", b)): lo, hi = interval(t, q, rng); cov[n] += lo <= 1 <= hi; wd[n].append((hi - lo) / 3.92)
    print("277 stations, storms shared in a basin:", sh, {d: (round(np.mean(v), 3), round(np.std(v), 3)) for d, v in R.items()}, "median station", round(np.mean(med), 3), round(np.std(med), 3), "without 10 largest", round(np.std(less10), 3),
          "| true 1 inside the interval, drawing stations / basins:", {n: round(c / W, 2) for n, c in cov.items()}, "sd told by it", {n: round(np.mean(v), 3) for n, v in wd.items()}, flush=True)
print(round(time.time() - t0), "s")
