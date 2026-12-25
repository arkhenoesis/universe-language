"""How many true pairs of mother and child are needed? By integration, no invented lists (lead, S-0014).
Size of a child in logs: slope b-d below the mother's size, b+d above it, from size 3.05 up.
(a) score = log f(child | mother) - log f(child | a mother dealt out at random); T = mean / chance error. T = 4 needs (4 sd/mean)^2.
(b) the same against the law without a bend: for each mother one slope with the same mean child size; needed for 3 errors between the two worlds."""
import numpy as np
c = np.arange(3.05, 9.0, .01) + .005; M = np.arange(3.5, 5.0, .02) + .01
def law(b, d):
    x = np.where(c[None] < M[:, None], -(b - d) * (c[None] - M[:, None]), -(b + d) * (c[None] - M[:, None]))
    f = np.exp(x); return f / f.sum(1, keepdims=True)
def one(mean):  # the single slope with this mean
    lo, hi = .2, 20.
    for _ in range(60):
        s = (lo + hi) / 2; w = np.exp(-s * (c - 3.05)); m = (w * c).sum() / w.sum(); lo, hi = (s, hi) if m > mean else (lo, s)
    return w / w.sum()
for name, b, d in (("2022 law", 2.35, .75), ("2026 law", 2.2, .39), ("2026 law, low end", 2.2, .17), ("2026 law, high end", 2.2, .58)):
    f = law(b, d); L = np.log(f); out = []
    for a in (.6, 1.0, 1.4):  # how fast true mothers become rarer with size: unknown to us, so three values
        p = np.exp(-a * M); p /= p.sum(); J = p[:, None] * f
        S = L - (p @ L)[None]                      # against the mean score of mothers dealt out at random
        m = (J * S).sum(); sd = np.sqrt((J * S**2).sum() - m**2); na = (4 * sd / m)**2
        g = np.array([one((r * c).sum()) for r in f]); B = L - np.log(g); Jg = p[:, None] * g
        m1, m0 = (J * B).sum(), (Jg * B).sum(); v1, v0 = (J * B**2).sum() - m1**2, (Jg * B**2).sum() - m0**2
        out.append(f"{na:6.0f} /{(3 * np.sqrt(max(v1, v0)) / (m1 - m0))**2:6.0f}")
    print(f"{name:20s} (a)/(b) for a = 0.6, 1.0, 1.4:  " + "   ".join(out))
r = 2.35
print("one slope, 669 quakes from size 4 up: from 3 to 4 expected about", round(669 * (np.exp(r) - 1)), "with slope", r, "; listed 1931")
