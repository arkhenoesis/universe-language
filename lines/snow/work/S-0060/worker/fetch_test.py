"""Test stations: daily turbidity, flow, water temperature with codes, 1 January 1990 to 30 September 2025. One station per request, one request at a time,
a pause of one second, at most two tries on an error. Failures are listed, not replaced. No value is looked at here.
Args: list of stations, folder with site lists (tidal, canal, ditch are left out), output folder"""
import sys, os, glob, subprocess, time
lst, cat, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); ty = {}
for f in glob.glob(cat + "/*.rdb"):
    for l in open(f, errors="ignore"):
        p = l.split("\t")
        if len(p) > 12: ty[p[1]] = p[3]
ids = [l.split()[0] for l in open(lst)]; ids = [s for s in ids if ty[s] == "ST"]; print("stations", len(ids), flush=True); bad = []; got = size = 0
for s in ids:
    f = f"{out}/{s}.rdb"
    if os.path.exists(f): got += 1; continue
    u = f"https://waterservices.usgs.gov/nwis/dv/?format=rdb&parameterCd=00060,63680,00010&statCd=00003,00008&startDT=1990-01-01&endDT=2025-09-30&sites={s}"
    for go in (1, 2):
        r = subprocess.run(["curl", "-sS", "--compressed", "-m", "100", "-A", "research script", "-w", "\n#code %{http_code}\n", u], capture_output=True, text=True); time.sleep(1)
        ok = "#code 200" in r.stdout and "agency_cd" in r.stdout
        if ok: open(f, "w").write(r.stdout); got += 1; size += len(r.stdout); break
        time.sleep(5)
    if not ok: bad.append((s, r.stdout[-12:].strip(), r.returncode)); print("failed", bad[-1], flush=True)
    if len(bad) >= 10 and got == 0: print("door closed, stop"); break
print("got", got, "failed", len(bad), bad, "new bytes", size)
