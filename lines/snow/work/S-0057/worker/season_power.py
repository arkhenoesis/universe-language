"""Can the eruptions of 2000-2020 (754 with a month) tell the printed winter excess from none?
Noise from the real list up to 1999: whole volcanoes are drawn, each volcano's calendar is turned by a random number of months.
The months of 2000-2020 are not read; only how many starts each volcano has. usage: python3 -I season_power.py FOLDER eruptions.csv"""
import sys, site
sys.path.insert(0, sys.argv[1]); sys.path.append(site.getusersitepackages())
import numpy as np
from collections import Counter, defaultdict
from elist import load
A = load(sys.argv[2]); W = np.zeros(12); W[[10, 11, 0, 1, 2]] = 1; p0 = 151.25 / 365.25
days = np.array([31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]) / 365.25
L = [e for e in A if 1700 <= e["y"] <= 1999 and e["m"] and not (e["y"] >= 1950 and (e["m"], e["d"]) == (7, 2))]
def zone(e): return "south of 20 S" if e["lat"] < -20 else "north of 20 N" if e["lat"] > 20 else "tropics"
def rate(w, n): return (w / 151.25) / ((n - w) / 214)
for z in ("north of 20 N", "tropics", "south of 20 S", "all"):
    E = [e for e in L if z == "all" or zone(e) == z]; w = sum(W[e["m"] - 1] for e in E)
    row = [rate(sum(W[e["m"] - 1] for e in E if a <= e["y"] <= b), sum(a <= e["y"] <= b for e in E)) for a, b in ((1700, 1899), (1900, 1949), (1950, 1974), (1975, 1999))]
    print(f"{z:14s} n={len(E)} winter/summer rate {rate(w, len(E)):.3f}; by era (to 1899, to 1949, to 1974, to 1999): " + " ".join(f"{x:.2f}" for x in row))
new = Counter(e["v"] for e in A if e["y"] >= 2000 and e["m"]); sizes = np.array(list(new.values())); n = sizes.sum()
V = defaultdict(list)
for e in L:
    if e["y"] >= 1900: V[e["v"]].append(e["m"] - 1)
V = [np.array(v) for v in V.values()]
rng = np.random.default_rng(57)
def world(f):
    """f = true winter/summer rate; each volcano keeps its own lumps of months, turned at random, then thinned in summer"""
    m = []
    for s in sizes:
        big = [v for v in V if len(v) >= min(s, 15)]; v = big[rng.integers(len(big))]
        x = (rng.choice(v, size=6 * s) + rng.integers(12)) % 12
        x = x[(W[x] == 1) | (rng.random(len(x)) < 1 / f)][:s]; m.append(x)
    m = np.concatenate(m); return rate(W[m].sum(), len(m))
print("starts since 2000:", n, "of", len(sizes), "volcanoes")
S = {f: np.array([world(f) for _ in range(700)]) for f in (1.0, 1.05, 1.1, 1.18, 1.25)}
print("noise of the rate without a season: middle %.3f sd %.3f" % (S[1.0].mean(), S[1.0].std()))
for lo, hi in ((1.05, 1.13), (1.02, 1.16)):
    print(f"words: 'gone' below {lo}, 'holds' above {hi}")
    for f, s in S.items(): print(f"   true {f:.2f}: gone {np.mean(s < lo):.2f}  cannot tell {np.mean((s >= lo) & (s <= hi)):.2f}  holds {np.mean(s > hi):.2f}")
