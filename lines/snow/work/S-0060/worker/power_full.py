"""Noise and power at the size of the test: about 240 station records, made from the practice stations, each with its own
move of the flow by whole years. The true answer is not computed. Args: folder, planted share (minus = gaps leave flood days), worlds."""
import sys, os, numpy as np
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "power.py")).read().split('print("stations with both')[0]
sh, n = float(sys.argv[2]), int(sys.argv[3]); exec(src); rng = np.random.default_rng(int(1000 + 100 * sh))
R = []
for w in range(n):
    t = []
    for _ in range(9):
        for s, q, P in st:
            o, G = P["63680"]; qq = shifted(q, rng.integers(1, 20) * rng.choice([-1, 1])); G = [g for g in G if g[1] <= 30]
            use = (o < 2) & ~np.isnan(qq); fl = flood(qq, use); F = np.flatnonzero(fl); C = np.flatnonzero(use & ~fl); o = o.copy()
            if len(F) and sh:
                for a, m in G:
                    if sh > 0 and rng.random() < sh: b = rng.choice(F)
                    elif sh < 0 and fl[a:a+m].any() and rng.random() < -sh: b = rng.choice(C)
                    else: continue
                    if b + m < N and (o[b:b+m] < 2).all(): o[a:a+m] = 0; o[b:b+m] = 1
            t.append(count(o, qq)[:4])
    t = np.array(t, float); b = [ratio(t[rng.integers(0, len(t), len(t))]) for _ in range(300)]
    R.append((ratio(t), *np.percentile(b, [2.5, 97.5])))
R = np.array(R); lo, hi = R[:, 1], R[:, 2]
print("planted", sh, "stations", len(t), "worlds", n, "R", R[:, 0].mean().round(2), "sd", R[:, 0].std().round(3),
      "| more (>1.25):", (lo > 1.25).mean().round(2), "a little more:", ((lo > 1) & (lo <= 1.25)).mean().round(2),
      "alike (0.8-1.25):", ((lo <= 1) & (hi >= 1) & (lo > .8) & (hi < 1.25)).mean().round(2), "less (<1):", (hi < 1).mean().round(2))
