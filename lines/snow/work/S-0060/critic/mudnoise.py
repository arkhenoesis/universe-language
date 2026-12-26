"""Spread of the second number M = share of rule-mud on lost days / share of days lost, over 277 made-up stations with shared storms.
Rule (straight line in logs + season) fitted on days that are there, used for lost and other days alike. Args as noise.py"""
from eng import *
rng = np.random.default_rng(12); P = prep(nmax=12); yr = 2 * np.pi * np.arange(N) / 365.25; H = {}
F = lambda q: np.c_[np.ones(N), np.log(np.where(q > 0, q, np.nan)), np.cos(yr), np.sin(yr)]
for s in P:
    x = S0[s]; A = F(x["q"]); i = np.flatnonzero((x["t"] > 0) & (x["q"] > 0)); c = np.linalg.lstsq(A[i], np.log(x["t"][i]), rcond=None)[0]; top_t = np.log(x["t"][i]).max()
    for k in P[s]: q = P[s][k]["q"]; H[(s, k)] = np.nan_to_num(np.exp(np.minimum(F(q) @ c, top_t)) * np.clip(q, 0, None))
for p, nm in ((0, "truth 1"), (.06, "truth 1.5"), (.115, "truth 2"), (.235, "truth 3")):
    V = []; B = []; cov = []
    for w in range(80):
        D = draw(P, rng, True); b = np.array([z[0] for z in D]); r = []
        for _, s, k in D: u = P[s][k]["use"]; l = lostmask(P[s][k], "flood", p, rng) & u; h = H[(s, k)]; r.append((h[l].sum() / h[u].sum(), l.sum() / u.sum()))
        r = np.array(r); V.append(r[:, 0].sum() / r[:, 1].sum()); uq, ix = np.unique(b, return_inverse=True); T = np.zeros((len(uq), 2)); np.add.at(T, ix, r); bt = rng.multinomial(len(uq), np.ones(len(uq)) / len(uq), 300) @ T; B.append(np.percentile(bt[:, 0] / bt[:, 1], [2.5, 97.5]))
    B = np.array(B); print(nm, f"M mean {np.mean(V):.2f} sd {np.std(V):.3f}; interval by basins: mean width/3.92 {np.mean(B[:,1]-B[:,0])/3.92:.3f}, above 1 in {(B[:,0]>1).mean():.2f}, below 1 in {(B[:,1]<1).mean():.2f}", flush=True)
