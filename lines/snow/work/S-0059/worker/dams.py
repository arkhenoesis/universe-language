"""Rough distance from each station with a weekly wave to the nearest dam on a river of the same name (National Inventory of Dams).
Straight line, up or down the river NOT checked: only for a count. Args: weekly csv, inventory csv."""
import sys, csv, re, math
wk, nid = sys.argv[1:3]
STOP = {"RIVER", "R", "CREEK", "C", "CR", "FORK", "THE", "NORTH", "SOUTH", "EAST", "WEST", "BRANCH", "LITTLE", "BIG"}
def key(s): return frozenset(x for x in re.findall(r"[A-Z]+", s.upper()) if x not in STOP and len(x) > 2)
D = []
with open(nid, encoding="utf-8", errors="replace") as f:
    next(f)
    for r in csv.DictReader(f):
        try: la, lo = float(r["Latitude"]), float(r["Longitude"])
        except (ValueError, TypeError): continue
        try: v = float(r["NID Storage (Acre-Ft)"].replace(",", ""))
        except (ValueError, AttributeError): v = 0
        k = key(r["River or Stream Name"] or "")
        h = "Hydro" in (r["Purposes"] or "")
        if k and (h or v > 10000): D.append((k, la, lo, h, v, r["Dam Name"]))
print(len(D), "dams with hydropower or more than 10000 acre-feet and a river's name")
def km(a, b, c, d):
    p = math.pi / 180; return 12742 * math.asin(math.sqrt(math.sin((c-a)*p/2)**2 + math.cos(a*p)*math.cos(c*p)*math.sin((d-b)*p/2)**2))
B = {"no dam of that name within 300 km": 0, "0-10 km": 0, "10-50 km": 0, "50-300 km": 0}
print("group     height errors salt_days  km  hydro  station | dam")
for r in csv.DictReader(open(wk)):
    nm = re.split(r" (?:AT|NEAR|NR|BELOW|BL|BLW|ABOVE|AB|ABV|A|DS|DOWNSTREAM|UPSTREAM|@)\b", r["name"].upper())[0]; k = key(nm)
    c = [(km(float(r["lat"]), float(r["lon"]), d[1], d[2]), d) for d in D if d[0] <= k or k <= d[0]] if k else []
    c = [x for x in c if x[0] < 300]; b = min(c, key=lambda x: x[0]) if c else None
    B["no dam of that name within 300 km" if not b else "0-10 km" if b[0] < 10 else "10-50 km" if b[0] < 50 else "50-300 km"] += 1
    print(f"{r['group']:9s} {r['height']} {r['errors']:>5s} {r['salt_days']:>6s} " + (f"{b[0]:5.0f}  {'yes' if b[1][3] else 'no ':3s}" if b else "    -  -  "), f" {r['site']} {r['state']} {r['name'][:46]} | {b[1][5][:28] if b else ''}")
print(B)
