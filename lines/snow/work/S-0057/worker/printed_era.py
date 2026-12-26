"""Months of eruption starts up to 1999 only (the years already in print). From 2000 on nothing is read.
usage: python3 -I printed_era.py FOLDER eruptions.csv"""
import sys, math
sys.path.insert(0, sys.argv[1])
from elist import load
L = [e for e in load(sys.argv[2]) if 1700 <= e["y"] <= 1999 and e["m"]]
days = [31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
def show(name, E):
    n = len(E); c = [sum(e["m"] == k + 1 for e in E) for k in range(12)]
    rel = [c[k] / (n * days[k] / 365.25) for k in range(12)]
    w = c[10] + c[11] + c[0] + c[1] + c[2]; p0 = 151.25 / 365.25
    R = (w / 151.25) / ((n - w) / 214)
    z = (w / n - p0) / math.sqrt(p0 * (1 - p0) / n)
    C = sum(c[k] * math.cos(2 * math.pi * (k + .5) / 12) for k in range(12)) / n
    S = sum(c[k] * math.sin(2 * math.pi * (k + .5) / 12) for k in range(12)) / n
    print(f"{name:28s} n={n:5d} Nov-Mar/Apr-Oct rate {R:.3f} z={z:5.2f}  yearly wave {2*math.hypot(C,S):.3f}  Jan..Dec " + " ".join(f"{x:.2f}" for x in rel))
show("1700-1999", L)
for a, b in [(1700, 1849), (1850, 1899), (1900, 1949), (1950, 1974), (1975, 1999)]:
    show(f"{a}-{b}", [e for e in L if a <= e["y"] <= b])
show("day not known", [e for e in L if not e["d"]])
show("day known", [e for e in L if e["d"]])
show("day known, not 1", [e for e in L if e["d"] > 1])
for v in "01234": show("VEI " + v, [e for e in L if e["vei"] == v])
show("north of 20 N", [e for e in L if e["lat"] > 20]); show("tropics", [e for e in L if abs(e["lat"]) <= 20]); show("south of 20 S", [e for e in L if e["lat"] < -20])
