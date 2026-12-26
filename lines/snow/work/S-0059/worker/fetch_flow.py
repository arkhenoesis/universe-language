"""Daily mean FLOW only (00060), 2007-10 to 2026-09, for the candidate stations. Args: candidates csv, folder.
Conductance is not asked for here."""
import sys, os, csv, time, subprocess
c, d = sys.argv[1:3]
rows = list(csv.DictReader(open(c)))
os.makedirs(d, exist_ok=True)
ids = [r["site"] for r in rows if not os.path.exists(f"{d}/{r['site']}.q")]
t0 = time.time()
for i in range(0, len(ids), 5):
    if time.time() - t0 > 140: break
    g = ids[i:i+5]
    u = ("https://waterservices.usgs.gov/nwis/dv/?format=rdb&parameterCd=00060&statCd=00003"
         "&startDT=2007-10-01&endDT=2026-09-30&sites=" + ",".join(g))
    r = subprocess.run(["curl", "-sS", "--compressed", "-m", "100", "-w", "\n#code %{http_code}\n", u], capture_output=True, text=True)
    if "#code 200" not in r.stdout: print("fault", g[0], r.stdout[-40:], r.stderr[-80:]); continue
    o = {s: [] for s in g}
    for l in r.stdout.splitlines():
        p = l.split("\t")
        if len(p) >= 4 and p[0] == "USGS" and p[1] in o:
            v = next((x for x in p[3::2] if x), "")
            try: o[p[1]].append(f"{p[2]} {float(v)}")
            except ValueError: pass
    for s in g: open(f"{d}/{s}.q", "w").write("\n".join(o[s]) + "\n")
print(len(ids), "were open;", sum(f.endswith('.q') for f in os.listdir(d)), "files now;", round(time.time()-t0), "s")
