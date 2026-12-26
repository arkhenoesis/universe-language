"""Older daily records of salt (before the sensors of today): how many, and what share has a weekly wave in the FLOW of the same years?
Salt values are not opened. A random draw of stations is looked at (seed fixed). Args: folder of lists, folder for flow, number."""
import sys, glob, os, subprocess, time, datetime as dt, numpy as np, random, re, weekwave as w
d, fq, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); os.makedirs(fq, exist_ok=True)
S = {}
for f in sorted(glob.glob(d + "/cat_*.rdb")):
    for l in open(f, encoding="latin-1"):
        p = l.rstrip("\n").split("\t")
        if len(p) < 24 or p[0] != "USGS" or p[12] != "dv" or p[13] not in ("00095", "00060"): continue
        s = S.setdefault(p[1], dict(name=p[2], huc=p[11])); a = s.get(p[13])
        if a is None or int(p[23]) > a[2]: s[p[13]] = (p[21], p[22], int(p[23]))
C = []
for i, s in S.items():
    if "00095" in s and "00060" in s:
        b, e = max(s["00095"][0], s["00060"][0]), min(s["00095"][1], s["00060"][1])
        if s["00095"][2] >= 1000 and b < e: C.append((i, b, e, s["00095"][2], s["name"], s["huc"]))
old = [c for c in C if c[2] < "2007-10-01"]
print(len(glob.glob(d + "/cat_*.rdb")), "lists;", len(C), "stations with >= 1000 daily salt values and flow in the same years;", len(old), "of them ended before October 2007")
random.seed(59); random.shuffle(old); T0 = time.time(); hit = {6: 0, 7: 0, 8: 0}; k = 0
for i, b, e, m, name, huc in old[:n]:
    f = f"{fq}/{i}.q"
    if not os.path.exists(f):
        if time.time() - T0 > 85: break
        t = subprocess.run(["curl", "-sS", "--compressed", "-m", "60", f"https://waterservices.usgs.gov/nwis/dv/?format=rdb&parameterCd=00060&statCd=00003&startDT={b}&endDT={e}&sites={i}"], capture_output=True, text=True).stdout
        o = []
        for l in t.splitlines():
            p = l.split("\t")
            if len(p) > 4 and p[0] == "USGS":
                v = next((x for x in p[3::2] if x), "")
                try: o.append(f"{p[2]} {float(v)}")
                except ValueError: pass
        open(f, "w").write("\n".join(o) + "\n")
    w.D0 = dt.date.fromisoformat(b).toordinal(); w.N = dt.date.fromisoformat(e).toordinal() - w.D0 + 1
    x = w.load(f)
    if np.isfinite(x).sum() < 1000: continue
    k += 1
    for P in (6, 7, 8):
        a, s, _ = w.wave(w.blocks(x, P, 4)); y = s == s and abs(a) > .01 and abs(a) > 5 * s; hit[P] += y
        if y and P == 7: print(f"   {i} {b[:4]}-{e[:4]} flow wave {abs(a):.3f} ({abs(a)/s:.0f} errors) salt days {m} {name[:55]}")
print(k, "looked at; with a steady wave in flow of 6, 7, 8 days:", {a: int(b) for a, b in hit.items()})
