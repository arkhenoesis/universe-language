"""S-0060: R and B a second time, in plain Python, one station after the other. Shares no code with run.py.
Args: folder with .rdb files, list of stations, folder with site lists or '-'"""
import csv, glob, random, sys
from datetime import date, timedelta
folder, listfile, sites = sys.argv[1:4]
one = timedelta(days=1); first, last = "1990-01-01", "2025-09-30"
basin = {}
with open(listfile) as f:
    for line in f:
        a, _, h = line.split(); basin[a] = h[0:4]
if sites != "-":
    plain_river = set()
    for name in glob.glob(sites + "/*.rdb"):
        with open(name, errors="ignore") as f:
            for row in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
                if len(row) > 5 and row[0] == "USGS" and row[3] == "ST": plain_river.add(row[1])
    basin = {a: h for a, h in basin.items() if a in plain_river}

flow, mud = {}, {}
for name in glob.glob(folder + "/*.rdb"):
    head = []
    with open(name) as f:
        for row in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            if not row or row[0].startswith("#"): continue
            if row[0] == "agency_cd": head = row; continue
            if row[0] != "USGS" or not (first <= row[2] <= last): continue
            day = date(*map(int, row[2].split("-"))); st = row[1]
            mean = median = None
            for title, cell in zip(head[3:], row[3:]):
                if title.endswith("_cd"): continue
                try: x = float(cell)
                except ValueError: continue
                if x == -999999: continue
                if "_63680_" in title: mud.setdefault(st, set()).add(day)
                elif title.endswith("_00060_00003"): mean = x if mean is None else mean
                elif "_00060_" in title: median = x if median is None else median
            x = mean if mean is not None else median
            if x is not None: flow.setdefault(st, {})[day] = x

table = {}
for st in basin:
    have = sorted(mud.get(st, ()))
    if len(have) < 1000: continue
    lost, seen = set(), set(have)
    for a, b in zip(have, have[1:]):
        k = (b - a).days - 1
        if 1 <= k <= 30: lost.update(a + one * j for j in range(1, k + 1))
    q = flow.get(st, {}); days = [d for d in seen | lost if d in q]
    high = set()
    for m in range(1, 13):
        g = sorted((d for d in days if d.month == m), key=lambda d: (-q[d], d))
        if len(g) >= 40: high.update(g[:len(g) * 5 // 100])
    c = [0] * 8
    dayset = set(days)
    for d in days:
        c[(0 if d in high else 2) + 1] += 1
        if d in lost: c[0 if d in high else 2] += 1
        y = d - one
        if y in dayset and y not in lost:
            near = any(d - one * j in high for j in range(4))
            c[(4 if near else 6) + 1] += 1
            if d in lost: c[4 if near else 6] += 1
    table[st] = c

def both(stations):
    s = [sum(table[a][i] for a in stations) for i in range(8)]
    return s[0] / s[1] / (s[2] / s[3]), s[4] / s[5] / (s[6] / s[7]), s
r, b, s = both(table)
group = {}
for a in table: group.setdefault(basin[a], []).append(a)
names = sorted(group); rnd = random.Random(4); R, B = [], []
for _ in range(2000):
    x = both([a for h in rnd.choices(names, k=len(names)) for a in group[h]]); R.append(x[0]); B.append(x[1])
R.sort(); B.sort()
print("stations", len(table), "basins", len(names)); print("counts for R", s[:4], "for B", s[4:])
print(f"R {r:.3f} [{R[50]:.3f}, {R[1949]:.3f}]  B {b:.3f} [{B[50]:.3f}, {B[1949]:.3f}]")
