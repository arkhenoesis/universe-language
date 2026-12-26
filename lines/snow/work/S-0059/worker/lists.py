"""Counts stations from the site lists; writes candidates (flow and conductance daily means both >= 1000 days in common span).
Args: folder of lists, output csv. No measured values are read."""
import sys, glob, os, collections
d, out = sys.argv[1:3]
S = {}
for f in sorted(glob.glob(d + "/cat_*.rdb")):
    for l in open(f, encoding="latin-1"):
        p = l.rstrip("\n").split("\t")
        if len(p) < 24 or p[0] != "USGS": continue
        s = S.setdefault(p[1], dict(name=p[2], typ=p[3], lat=p[4], lon=p[5], huc=p[11], st=os.path.basename(f)[4:6], ser={}))
        k = (p[12], p[13], p[14])
        b, e, n = p[21], p[22], int(p[23] or 0)
        if k in s["ser"]:
            o = s["ser"][k]; s["ser"][k] = (min(o[0], b), max(o[1], e), max(o[2], n))
        else: s["ser"][k] = (b, e, n)
c = collections.Counter(); rows = []
for i, s in S.items():
    r = s["ser"]; uvq = ("uv", "00060", "") in r; uvc = ("uv", "00095", "") in r; uvt = ("uv", "00010", "") in r
    c["conductance, instantaneous"] += uvc; c["and flow, instantaneous"] += uvc and uvq; c["and temperature too"] += uvc and uvq and uvt
    q = r.get(("dv", "00060", "00003")); k = r.get(("dv", "00095", "00003"))
    if q and k:
        c["daily means of flow and conductance"] += 1
        b, e = max(q[0], k[0]), min(q[1], k[1])
        if min(k[2], q[2]) >= 1000 and b < e:
            c["both >= 1000 days"] += 1; c["both >= 2500 days"] += min(k[2], q[2]) >= 2500
            c["name says dam, reservoir, lake or power"] += any(w in s["name"].upper() for w in (" DAM", " RES", "LAKE", " LK", "POWER", " PP"))
            rows.append([i, s["st"], s["typ"], s["lat"], s["lon"], s["huc"], b, e, str(k[2]), s["name"].replace(",", " ")])
print(len(glob.glob(d + "/cat_*.rdb")), "lists;", len(S), "stations")
for k, v in c.items(): print(f"{v:6d}  {k}")
open(out, "w").write("site,state,type,lat,lon,huc,begin,end,days,name\n" + "\n".join(",".join(r) for r in rows) + "\n")
