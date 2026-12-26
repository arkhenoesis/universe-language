"""Which stations carry a weekly wave in the FLOW? Flow only; conductance is not opened. Args: candidates csv, flow folder, output csv."""
import sys, csv, os, numpy as np, weekwave as w, hashlib
c, d, out = sys.argv[1:4]; R = []; cnt = {6: 0, 7: 0, 8: 0}; n = 0
for r in csv.DictReader(open(c)):
    f = f"{d}/{r['site']}.q"
    if not os.path.exists(f): continue
    x = w.load(f)
    if np.isfinite(x).sum() < 1000: continue
    n += 1; o = {}
    for P in (6, 7, 8):
        a, s, k = w.wave(w.blocks(x, P, 4)); o[P] = (abs(a), abs(a) / s if s == s else 0, k)
        cnt[P] += o[P][1] > 5 and o[P][0] > .01
    if o[7][1] > 5 and o[7][0] > .01:
        g = "practice" if int(hashlib.sha256(r["huc"][:4].encode()).hexdigest(), 16) % 3 == 0 or r["huc"][:2] in ("14", "15") else "test"
        R.append([r["site"], r["state"], r["huc"], f"{o[7][0]:.3f}", f"{o[7][1]:.1f}", r["days"], g, r["lat"], r["lon"], r["name"]])
print(n, "stations with >= 1000 days of flow; wave > 1 % and > 5 errors:", cnt)
print("rivers' basins (8 digits):", len({x[2] for x in R}), " practice", sum(x[6] == "practice" for x in R), " test", sum(x[6] == "test" for x in R))
open(out, "w").write("site,state,huc,height,errors,salt_days,group,lat,lon,name\n" + "\n".join(",".join(x) for x in sorted(R, key=lambda x: x[2])) + "\n")
