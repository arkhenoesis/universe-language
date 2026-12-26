"""PRACTICE stations only: gap between the weekly dip in flow and the weekly peak in salt (daily means, 2007-2026).
Refuses stations of the test group. Args: weekly csv, flow folder, salt folder."""
import sys, csv, os, subprocess, time, numpy as np, weekwave as w
wk, fq, fc = sys.argv[1:4]
print("site       river km err(flow) | week: flow, salt height (errors) gap +- error in days; n blocks of 4 weeks")
for r in csv.DictReader(open(wk)):
    if r["group"] != "practice": continue
    s = r["site"]; f = f"{fc}/{s}.c"
    if not os.path.exists(f):
        u = f"https://waterservices.usgs.gov/nwis/dv/?format=rdb&parameterCd=00095&statCd=00003&startDT=2007-10-01&endDT=2026-09-30&sites={s}"
        t = subprocess.run(["curl", "-sS", "--compressed", "-m", "90", u], capture_output=True, text=True).stdout
        o = []
        for l in t.splitlines():
            p = l.split("\t")
            if len(p) > 4 and p[0] == "USGS":
                v = next((x for x in p[3::2] if x), "")
                try: o.append(f"{p[2]} {float(v)}")
                except ValueError: pass
        open(f, "w").write("\n".join(o) + "\n"); time.sleep(.5)
    q, c = w.load(f"{fq}/{s}.q"), w.load(f); print(s, r["name"][:60])
    for P in (6, 7, 8):
        bq, bc = w.blocks(q, P, 4), w.blocks(c, P, 4); ok = np.isfinite(bq) & np.isfinite(bc)
        bq, bc = np.where(ok, bq, np.nan), np.where(ok, bc, np.nan)
        a, sa, n = w.wave(bq); k, sk, _ = w.wave(bc); g, sg, _ = w.gap(bq, bc, P)
        print(f"      {P}: flow {abs(a):.4f} ({abs(a)/sa:4.1f})  salt {abs(k):.4f} ({abs(k)/sk:4.1f})  gap {g:5.2f} +- {sg:4.2f}  n {n}")
