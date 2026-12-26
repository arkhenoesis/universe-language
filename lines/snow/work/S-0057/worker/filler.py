"""Which single calendar days are too full? Years up to 1999 only.
usage: python3 -I filler.py FOLDER eruptions.csv"""
import sys
sys.path.insert(0, sys.argv[1])
from collections import Counter
from elist import load
A = load(sys.argv[2])
for a, b in [(1700, 1899), (1900, 1949), (1950, 1959), (1960, 1969), (1970, 1979), (1980, 1989), (1990, 1999), (1950, 1999)]:
    L = [e for e in A if a <= e["y"] <= b and e["m"] and e["d"]]
    c = Counter((e["m"], e["d"]) for e in L); dom = Counter(e["d"] for e in L)
    allm = sum(a <= e["y"] <= b for e in A)
    print(f"{a}-{b}: {allm} eruptions, {len(L)} with a day, even share per day {len(L)/365.25:.1f}; 2 July {c[(7,2)]}; fullest: " + ", ".join(f"{d}.{m}. {k}" for (m, d), k in c.most_common(5)))
    print("     day of month: " + " ".join(f"{d}:{dom[d]}" for d in range(1, 32)))
L = [e for e in A if 1950 <= e["y"] <= 1999 and e["m"]]
def ratio(E):
    n = len(E); w = sum(e["m"] in (11, 12, 1, 2, 3) for e in E); return (w / 151.25) / ((n - w) / 214), n
for a, b in [(1950, 1974), (1975, 1999)]:
    E = [e for e in L if a <= e["y"] <= b]
    print(a, b, "Nov-Mar/Apr-Oct rate, all: %.3f (%d); without 2 July: %.3f (%d); also without days 1, 15, 16: %.3f (%d)" % (*ratio(E), *ratio([e for e in E if (e["m"], e["d"]) != (7, 2)]), *ratio([e for e in E if (e["m"], e["d"]) != (7, 2) and e["d"] not in (1, 15, 16)])))
