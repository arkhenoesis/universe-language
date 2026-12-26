"""S-0058, attack on the conclusion: what makes the thunder digit, and how many more thunder days does a larger rainy area bring? Hourly records of 10 stations a summer
(1992, 2004, 2007, 2020). No day of the week is used.   usage: python3 -I concl_isd.py MATERIAL"""
import sys, glob, gzip, re, os, csv, datetime as T, collections, site
sys.path.append(site.getusersitepackages()); import numpy as np
M = sys.argv[1]; TS = re.compile(r"(?<![A-Z0-9])[+-]?(VC)?TS[A-Z]*(?![A-Z0-9])"); RA = re.compile(r"(?<![A-Z0-9])[+-]?(TS|SH)?(RA|DZ)[A-Z]*(?![A-Z0-9])"); D = collections.defaultdict(list)
for p in sorted(glob.glob(M + "/critic/isd/*.gz")):
    a, w, y = os.path.basename(p)[:-3].split("-"); z = T.date(int(y), 6, 1).toordinal(); f = np.full(92, -1)
    kind = {k: np.zeros((92, 24), bool) for k in ("over the station, hourly report", "over the station, extra report", "near only (VCTS)", "far lightning only", "rain", "report")}; no = 0; rep = 0; au = 0
    for r in gzip.open(p, "rt", errors="replace"):
        d = T.date(int(r[15:19]), int(r[19:21]), int(r[21:23])).toordinal() - z; h = int(r[23:25])
        if not 0 <= d < 92 or r[41:46].strip() in ("SOD", "SOM", "NSRDB"): continue
        b = r[105:]; m = re.search(r"REM(.*)", b); t = m.group(1).split("EQD")[0] if m else ""; body, _, rmk = t.partition("RMK"); code = b.split("REM")[0]
        k = [int(x) for x in re.findall(r"MW\d(\d\d)", code)]; rep += 1; no += "TSNO" in t; au += "AUTO" in body
        s = [q.group(0) for q in TS.finditer(body)]; on = any("VC" not in q for q in s) or any(x == 17 or 91 <= x <= 99 for x in k); near = any("VC" in q for q in s)
        kind["over the station, extra report" if r[41:46].strip() in ("FM-16", "SAOSP") else "over the station, hourly report"][d, h] |= on; kind["near only (VCTS)"][d, h] |= near; kind["far lightning only"][d, h] |= "LTG DSNT" in rmk
        kind["rain"][d, h] |= bool(RA.search(body)) or any(50 <= x <= 69 or 80 <= x <= 82 or 91 <= x <= 99 for x in k); kind["report"][d, h] = True
    for r in csv.DictReader(open(f"{M}/gsod/{y}/{a}{w}.csv")):
        d = T.date.fromisoformat(r["DATE"]).toordinal() - z
        if 0 <= d < 92: f[d] = r["FRSHTT"][4] == "1"
    D[y].append((f, kind, rep, no, au))
print("thunder day in the daily file, by the best thing in the hourly records of that Greenwich day: days (share with the digit)")
for y, v in D.items():
    c = collections.defaultdict(list)
    for f, k, *_ in v:
        for d in np.flatnonzero(f >= 0): n = next((q for q in list(k)[:4] if k[q][d].any()), "none"); c[n].append(f[d])
    print(y, "stations", len(v), "| reports", sum(x[2] for x in v), "with TSNO %.3f" % (sum(x[3] for x in v) / sum(x[2] for x in v)), "marked AUTO %.2f" % (sum(x[4] for x in v) / sum(x[2] for x in v)), "|", "; ".join("%s: %d (%.2f)" % (n, len(q), np.mean(q)) for n, q in c.items()))
print("\nif rain covers more of the box, how many more thunder days? blocks of 3 days; sorted by rain hours at one half of the stations, measured at the other half")
g = np.random.default_rng(581); out = []
for t in range(400):
    lo = np.zeros(2); hi = np.zeros(2)
    for y, v in D.items():
        rain = np.array([k["rain"].sum(1) for _, k, *_ in v])[:, 1:91].reshape(len(v), 30, 3).sum(2); th = np.array([f == 1 for f, *_ in v])[:, 1:91].reshape(len(v), 30, 3).sum(2); p = g.permutation(len(v)); q = len(v) // 2; o = np.argsort(rain[p[:q]].sum(0) + g.random(30) * .1)
        for s, side in ((lo, o[:15]), (hi, o[15:])): s += rain[p[q:]][:, side].sum(), th[p[q:]][:, side].sum()
    out.append(np.log(hi / lo))
out = np.array(out).mean(0); e = out[1] / out[0]; print("wetter half over drier half: rain hours %.2f, thunder days %.2f | gain passed on: %.2f of the log | so 1.16 in rain hours goes with %.3f in thunder days" % (*np.exp(out), e, 1.16 ** e))
by = []
for t in range(300):
    a = []; b = []
    for y, v in D.items():
        i = g.integers(0, 30, 30); rain = np.array([k["rain"].sum(1) for _, k, *_ in v])[:, 1:91].reshape(len(v), 30, 3).sum(2)[:, i]; th = np.array([f == 1 for f, *_ in v])[:, 1:91].reshape(len(v), 30, 3).sum(2)[:, i]
        for _ in range(6):
            p = g.permutation(len(v)); q = len(v) // 2; o = np.argsort(rain[p[:q]].sum(0)); a.append([rain[p[q:]][:, o[s]].sum() for s in (slice(0, 15), slice(15, 30))]); b.append([th[p[q:]][:, o[s]].sum() for s in (slice(0, 15), slice(15, 30))])
    a, b = np.sum(a, 0), np.sum(b, 0); by.append(1.16 ** (np.log(b[1] / b[0]) / np.log(a[1] / a[0])))
print("95 of 100 draws of blocks: %.3f to %.3f" % tuple(np.quantile(by, [.025, .975])))
