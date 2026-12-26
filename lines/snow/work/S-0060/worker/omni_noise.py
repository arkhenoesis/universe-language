"""Second best: noise only. OMNI hours 1998-2025: is solar wind speed or density missing? Kp only after a move by
40 to 400 days, so the true answer is not computed. Arg: folder of yearly hourly files (OMNI2 columns)."""
import sys, numpy as np
rng = np.random.default_rng(1); K = []; V = []; D = []
for y in range(1998, 2026):
    for l in open(f"{sys.argv[1]}/{y}.dat"):
        p = l.split(); K.append(int(p[38])); D.append(float(p[23]) > 999); V.append(float(p[24]) > 9998)
K = np.array(K); H = K >= 60
print("hours", len(K), "Kp 6 or more:", H.sum(), "lost: density", round(np.mean(D), 4), "speed", round(np.mean(V), 4))
for n, L in (("density", np.array(D)), ("speed", np.array(V))):
    r = []
    for _ in range(400):
        h = np.roll(H, int(rng.integers(40, 400) * 24 * rng.choice([-1, 1]))); r.append(L[h].mean() / L[~h].mean())
    print(n, "ratio without a link: mean", round(np.mean(r), 2), "middle 95%", np.round(np.percentile(r, [2.5, 97.5]), 2))
