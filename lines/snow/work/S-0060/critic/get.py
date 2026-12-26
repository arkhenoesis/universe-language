"""Fetch for the 28 practice stations: daily turbidity, temperature and flow WITH codes. Turbidity values are used only on days that are there.
Args: file with station list, output folder. One file per group of 4."""
import sys, os, subprocess
ids = open(sys.argv[1]).read().split(); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
for i in range(0, len(ids), 4):
    f = f"{out}/g{i//4}.rdb"
    if os.path.exists(f): continue
    u = ("https://waterservices.usgs.gov/nwis/dv/?format=rdb&parameterCd=00060,63680,00010&statCd=00003,00008"
         "&startDT=1990-01-01&endDT=2026-09-30&sites=" + ",".join(ids[i:i+4]))
    r = subprocess.run(["curl", "-sS", "--compressed", "-m", "100", "-A", "research script", "-w", "\n#code %{http_code}\n", u], capture_output=True, text=True)
    ok = "#code 200" in r.stdout; print(i//4, ok, len(r.stdout))
    if ok: open(f, "w").write(r.stdout)
