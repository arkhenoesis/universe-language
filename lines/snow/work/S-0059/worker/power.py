"""Would a test of N rivers tell 'ruler' (gap grows with distance to the dam) from 'thins on the spot' (gap 0)?
Sizes from the practice rivers: gap per river-km 0.002 to 0.011 days when the salt joins far up; error of one station 0.1 to 0.4 d
(salt noise of the real rivers) plus 0.15 d of model fault (halves of the years in chain.txt differ by 0.2 d).
A share of stations is spoiled: the dam or a treatment plant has a week of its own (any phase)."""
import numpy as np
r = np.random.default_rng(59); T = 4000
def world(N, ruler, bad):
    D = np.exp(r.uniform(np.log(10), np.log(300), (T, N)))                      # river km to the dam
    g = ruler * np.exp(r.normal(np.log(.0055), .5, (T, N))) * D * r.uniform(.1, 1, (T, N))  # salt joins anywhere on the way
    g = g + r.normal(0, 1, (T, N)) * np.hypot(r.uniform(.1, .4, (T, N)), .15)
    b = r.random((T, N)) < bad; g = np.where(b, r.uniform(-3.5, 3.5, (T, N)), g)
    return D, (g + 3.5) % 7 - 3.5
def score(D, g):                       # rank link between distance and gap, and middle gap of the far half
    k = lambda x: x.argsort(1).argsort(1) - (x.shape[1] - 1) / 2
    a, b = k(D), k(g); rho = (a * b).sum(1) / np.sqrt((a**2).sum(1) * (b**2).sum(1))
    far = np.where(a > 0, g, np.nan); return rho, np.nanmedian(far, 1)
print(" N  spoiled | said 'ruler' when ruler true / when salt thins on the spot | said 'on the spot' when so / when ruler true")
for N in (8, 12, 17, 25, 40):
    for bad in (.1, .3):
        n = score(*world(N, 0, bad)); cut = np.quantile(n[0], .95); y = score(*world(N, 1, bad)); z = score(*world(N, 0, bad))
        yes = lambda s: (s[0] > cut) & (s[1] > .2); no = lambda s: ~yes(s) & (np.abs(s[1]) < .15)
        print(f"{N:3d} {bad:6.1f}   | {yes(y).mean():.2f} / {yes(z).mean():.3f}   | {no(z).mean():.2f} / {no(y).mean():.2f}")
print("\nOnly stations 50 to 400 km below the dam; gap counted 'late' above +0.25 d, 'early' below -0.25 d; ruler = more late than early (one-sided 5 %),"
      "\n'on the spot' = middle gap within 0.15 d and not ruler")
from math import comb
def world2(N, ruler, bad):
    D = np.exp(r.uniform(np.log(50), np.log(400), (T, N)))
    g = ruler * np.exp(r.normal(np.log(.0055), .5, (T, N))) * D * r.uniform(.1, 1, (T, N)) + r.normal(0, 1, (T, N)) * np.hypot(r.uniform(.1, .4, (T, N)), .15)
    g = np.where(r.random((T, N)) < bad, r.uniform(-3.5, 3.5, (T, N)), g); return (g + 3.5) % 7 - 3.5
def late(g):
    a, b = (g > .25).sum(1), (g < -.25).sum(1); n = a + b
    return np.array([n_ > 0 and sum(comb(int(n_), k) for k in range(int(x), int(n_) + 1)) / 2**int(n_) < .05 for x, n_ in zip(a, n)])
for N in (6, 8, 12, 17, 25, 40):
    for bad in (.1, .3):
        y, z = world2(N, 1, bad), world2(N, 0, bad); ly, lz = late(y), late(z); m = lambda g, l: ~l & (np.abs(np.median(g, 1)) < .15)
        print(f"{N:3d} {bad:6.1f}   | {ly.mean():.2f} / {lz.mean():.3f}   | {m(z, lz).mean():.2f} / {m(y, ly).mean():.2f}")
