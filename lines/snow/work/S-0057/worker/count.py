"""Blind count of the eruption list. No month of any eruption is shown.
usage: python3 -I count.py FOLDER_OF_THIS_FILE eruptions.csv"""
import sys
sys.path.insert(0, sys.argv[1])
from collections import Counter
from elist import load, day
L = load(sys.argv[2])
eras = [(1700, 1799), (1800, 1899), (1900, 1949), (1950, 1999), (2000, 2009), (2010, 2020)]
print("era        all  month  day  day=1  day=15  volcanoes")
for a, b in eras:
    E = [e for e in L if a <= e["y"] <= b]; M = [e for e in E if e["m"]]; D = [e for e in M if e["d"]]
    print(f"{a}-{b} {len(E):5d} {len(M):5d} {len(D):5d} {sum(e['d']==1 for e in D):5d} {sum(e['d']==15 for e in D):5d} {len(set(e['v'] for e in M)):5d}")
N = [e for e in L if e["y"] >= 2000 and e["m"]]
c = Counter(e["v"] for e in N)
print("since 2000, with month:", len(N), "from", len(c), "volcanoes; most from one:", [k for _, k in c.most_common(8)])
print("VEI:", sorted(Counter(e["vei"] for e in N).items()))
D = sorted((e["v"], day(e)) for e in N if e["d"])
g = [b[1] - a[1] for a, b in zip(D, D[1:]) if a[0] == b[0]]
print("same volcano, next start within 60, 120, 365 days:", [sum(x < k for x in g) for k in (60, 120, 365)], "of", len(g))
print("per year:", [k for _, k in sorted(Counter(e["y"] for e in N).items())])
print("latitude over 20 N / tropics / under 20 S:", sum(e["lat"] > 20 for e in N), sum(abs(e["lat"]) <= 20 for e in N), sum(e["lat"] < -20 for e in N))
