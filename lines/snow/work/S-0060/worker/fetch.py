"""Fetch daily flow (values) and, for turbidity 63680 and water temperature 00010, ONLY whether a daily value exists.
Sensor values are thrown away at once. Flow and presence go to separate files, so that nothing here compares them.
Args: folder with site lists, output folder, how many stations, seed."""
import sys, os, glob, random, subprocess, time, collections
cat, out, n, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
S = collections.defaultdict(dict)
for f in glob.glob(cat + "/*.rdb"):
    for l in open(f, errors="ignore"):
        p = l.rstrip("\n").split("\t")
        if len(p) < 24 or p[12] != "dv": continue
        k = (p[13], p[14]); c = int(p[23] or 0)
        if c > S[p[1]].get(k, 0): S[p[1]][k] = c
best = lambda s, q: max(S[s].get((q, x), 0) for x in ("00003", "00008"))
ok = sorted(s for s in S if S[s].get(("00060", "00003"), 0) > 3000 and best(s, "63680") >= 1000 and best(s, "00010") >= 1000)
random.Random(seed).shuffle(ok); ids = ok[:n]
print("fit:", len(ok), "taken:", len(ids)); os.makedirs(out, exist_ok=True); t0 = time.time(); codes = collections.Counter()
for i in range(0, len(ids), 4):
    g = [s for s in ids[i:i+4] if not os.path.exists(f"{out}/{s}.q")]
    if not g: continue
    if time.time() - t0 > 150: print("time"); break
    u = ("https://waterservices.usgs.gov/nwis/dv/?format=rdb&parameterCd=00060,63680,00010&statCd=00003,00008"
         "&startDT=1990-01-01&endDT=2026-09-30&sites=" + ",".join(g))
    r = subprocess.run(["curl", "-sS", "--compressed", "-m", "100", "-A", "research script", "-w", "\n#code %{http_code}\n", u], capture_output=True, text=True)
    if "#code 200" not in r.stdout: print("fault", g[0], r.stdout[-30:]); continue
    Q = {s: {} for s in g}; H = {s: {"63680": set(), "00010": set()} for s in g}; hd = None
    for l in r.stdout.splitlines():
        p = l.split("\t")
        if p[0] == "agency_cd": hd = p; continue
        if p[0] != "USGS" or len(p) < 4 or p[1] not in Q or not hd: continue
        for h, v in zip(hd[3:], p[3:]):
            if h.endswith("_cd") or v == "": continue
            q = h.split("_")[1]
            try: x = float(v)
            except ValueError: codes[(q, v)] += 1; continue
            if q == "00060": Q[p[1]].setdefault(p[2], x)
            else: H[p[1]][q].add(p[2])
    for s in g:
        open(f"{out}/{s}.q", "w").write("".join(f"{d} {x}\n" for d, x in sorted(Q[s].items())))
        for q in H[s]: open(f"{out}/{s}.{q}.has", "w").write("".join(d + "\n" for d in sorted(H[s][q])))
print("codes in place of a value:", codes.most_common(12)); print(round(time.time() - t0), "s")
