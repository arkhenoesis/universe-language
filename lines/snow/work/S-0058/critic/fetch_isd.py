"""S-0058 critic: hourly station files (NOAA Integrated Surface Database, the owner's open data bucket) for 10 stations of the box, summers 2004 and 2007 only
(printed years). Only to find which 24 hours the daily thunder flag covers and at what hour thunder comes. usage: python3 -I fetch_isd.py MATERIAL 2004,2007 (or 1992,2020: Greenwich day looked up there too, no weekday)"""
import sys, os, glob, urllib.request, collections
M = sys.argv[1]; B = "https://noaa-isd-pds.s3.amazonaws.com/data/"; Y = tuple(map(int, sys.argv[2].split(",")))
n = [{os.path.basename(p)[:11] for p in glob.glob(f"{M}/gsod/{y}/*.csv")} for y in Y]; s = sorted(n[0] & n[1]); s = s[::max(1, len(s) // 10)][:10]; os.makedirs(M + "/critic/isd", exist_ok=True); tot = 0
for y in Y:
    for q in s:
        f = f"{q[:6]}-{q[6:]}-{y}.gz"; o = f"{M}/critic/isd/{f}"
        if not os.path.exists(o):
            try: b = urllib.request.urlopen(f"{B}{y}/{f}", timeout=60).read()
            except Exception as e: print(f, "not loaded", type(e).__name__); continue
            open(o, "wb").write(b)
        tot += os.path.getsize(o)
print("files", len(os.listdir(M + "/critic/isd")), "| MB %.1f" % (tot / 1e6))
