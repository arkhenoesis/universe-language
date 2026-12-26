"""Lists of stations of the US Geological Survey that record conductance (00095) as instantaneous values.
Only lists, no measured values. One request per state, one after the other. Argument: folder for downloads."""
import sys, os, time, subprocess
out = sys.argv[1]
S = "AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()
for s in S:
    f = f"{out}/cat_{s}.rdb"
    if os.path.exists(f) and os.path.getsize(f) > 500: continue
    u = ("https://waterservices.usgs.gov/nwis/site/?format=rdb&siteType=ST&parameterCd=00095&hasDataTypeCd=iv"
         f"&seriesCatalogOutput=true&outputDataTypeCd=iv,dv&stateCd={s}")
    r = subprocess.run(["curl", "-sS", "--compressed", "-m", "90", "-w", "%{http_code}", "-o", f, u], capture_output=True, text=True)
    print(s, r.stdout, os.path.getsize(f) if os.path.exists(f) else 0, flush=True)
    time.sleep(0.5)
