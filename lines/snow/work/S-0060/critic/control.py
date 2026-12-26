"""Spread without a link: the two halves of the control, other gap limits, estimated flow left out. Storms shared inside basins. Args as noise.py"""
from eng import *
rng = np.random.default_rng(9); W = 80
def run(P, mask, nm):
    R = []; R27 = []
    for w in range(W):
        D = draw(P, rng, True); t = np.array([cnt(P[s][k], mask(s, P[s][k])) for _, s, k in D], float); R.append(pooled(t.sum(0)))
    for k in range(1, 13):
        g = [s for s in P if k in P[s]]
        if len(g) > 20: R27.append(pooled(np.array([cnt(P[s][k], mask(s, P[s][k])) for s in g], float).sum(0)))
    print(f"{nm}: 277 stations mean {np.mean(R):.2f} sd {np.std(R):.3f}; 27 practice stations sd {np.std(R27):.3f}", flush=True)
real = lambda s, w: paint(w["g"][:, 0], w["g"][:, 1])
P = prep(nmax=12); HW = {s: ~np.isnan(S0[s]["w"]) for s in P}
run(P, real, "all lost days"); run(P, lambda s, w: real(s, w) & HW[s], "mud lost, temperature there"); run(P, lambda s, w: real(s, w) & ~HW[s], "both lost")
for lim in (1, 7, 90): Q = prep(lim=lim, nmax=12); run(Q, real, f"gaps up to {lim} days"); 
run(prep(nmax=12, drop_e=True), real, "days with estimated flow left out")
