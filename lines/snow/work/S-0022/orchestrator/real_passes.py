"""S-0022, lead, second round: the passes and the noise as printed (digger), no fit of the noise to the wanted answer. No data.
18 passes of 8 hours between day -15 and +16, none in the 3 days before conjunction; one point each 300 s, 2.2e-6 m/s (Bertotti and others 2003).
The days of the passes are not printed in what we read: they are spread by seed. Strength alpha = share of the full bending by relativity."""
import numpy as np
from scipy.special import k1
R, day = 215.03, 86400.; GM = 4.925491e-6; c = 299792458.; g = lambda b, L: (b / (L * R)) * k1(b / (L * R)); rate = np.radians(.953) * 7.43 / 8.43 * R
free = [d for d in range(-15, 17) if d not in (-3, -2, -1)]; out = {}
pair = lambda b, l1, l2, a1, a2: a1 * g(b, l1) + a2 * g(b, l2)
for seed in range(40):
    rng = np.random.default_rng(seed); days = np.sort(rng.choice(free, 18, replace=False)); t = np.concatenate([d + rng.uniform(0, .05) + np.arange(0, 8 * 3600, 300) / day for d in days])
    b = np.hypot(1.6, rate * t); s = 4 * GM * c * rate ** 2 * t / b ** 2 / day       # one-way range rate equivalent, m/s, for full relativity (gamma = 1)
    u, w = t / 16, 2 * np.pi * t
    models = {"orbit: 6 terms": [u ** 0, u, u ** 2, u ** 3, np.sin(w), np.cos(w)], "plus 6: daily terms that drift, two more slow ones": [u ** 0, u, u ** 2, u ** 3, np.sin(w), np.cos(w), u * np.sin(w), u * np.cos(w), np.sin(2 * w), np.cos(2 * w), u ** 4, u ** 5]}
    for name, P in models.items():
        def sig(x, extra=()): M = np.c_[tuple([x, *extra, *P])]; n = np.linalg.norm(M, axis=0); Q, _ = np.linalg.qr(M[:, 1:] / n[1:]); r = x - Q @ (Q.T @ x); return 2.2e-6 / np.linalg.norm(r)
        o = out.setdefault(name, []); c0 = g(1.6, .11) / g(1.6, 10.)
        A = s * pair(b, .11, 10., 1, -c0); B = s * pair(b, 2.2, 4.6, -.42, .42)
        o.append((2 * sig(s), sig(A), sig(A, (s,)), 1 / sig(B), 1 / sig(B, (s,))))
print("range over 40 ways to spread the passes: gamma | page's pair alone | with gamma free || pair 2.2 and 4.6 au, strength 0.42: how many sigma, alone | with gamma free")
for k, o in out.items(): o = np.array(o); print(f"{k}\n   " + " | ".join(f"{lo:.1e} to {hi:.1e}" for lo, hi in zip(o.min(0), o.max(0))))
print("share left at 1 au: page's pair", round(float(pair(R, .11, 10., 1, -g(1.6, .11) / g(1.6, 10.))), 3), "| pair 2.2 and 4.6 au", round(float(pair(R, 2.2, 4.6, -.42, .42)), 4), "| the same at 47 Sun radii", round(float(pair(47., 2.2, 4.6, -.42, .42)), 5))
