"""S-0058 critic: which 24 hours does the thunder flag of the daily files cover, and at what hour does thunder come? 10 stations, summers 2004 and 2007.
No day of the week is used. usage: python3 -I clock.py MATERIAL 2004,2007"""
import sys, glob, gzip, re, os, csv, datetime
import site; sys.path.append(site.getusersitepackages()); import numpy as np
M = sys.argv[1]; YS = sys.argv[2].split(","); TS = re.compile(r"(?<![A-Z0-9])[+-]?(VC)?TS[A-Z]*(?![A-Z0-9])"); A, F, V, L = [], [], [], []
for p in sorted(glob.glob(M + "/critic/isd/*.gz")):
    a, w, y = os.path.basename(p)[:-3].split("-"); y = int(y)
    if str(y) not in YS: continue
    t0 = datetime.datetime(y, 5, 25); H = np.zeros((106, 24), bool); C = np.zeros((106, 24), bool)
    for r in gzip.open(p, "rt", errors="replace"):
        t = datetime.datetime.strptime(r[15:27], "%Y%m%d%H%M"); d = t - t0; i, h = d.days, d.seconds // 3600
        if not 0 <= i < 106: continue
        lon = float(r[34:41]) / 1000; b = r[105:]; m = re.search(r"REM.*", b); body = m.group(0).split("RMK")[0].split("EQD")[0] if m else ""
        k = re.findall(r"MW\d(\d\d)", b.split("REM")[0]) + re.findall(r"AU\d\d(\d)", "")
        H[i, h] |= bool(TS.search(body)) or any(x in ("17", "29") or 91 <= int(x) <= 99 for x in k); C[i, h] |= "VCTS" in body and not re.search(r"(?<!VC)TS", body)
    f = np.full(106, -1)
    for r in csv.DictReader(open(f"{M}/gsod/{y}/{a}{w}.csv")):
        i = (datetime.datetime.fromisoformat(r["DATE"]) - t0).days
        if 0 <= i < 106: f[i] = r["FRSHTT"][4] == "1"
    A.append(H.ravel()); F.append(f); L.append(lon)
A, F = np.array(A), np.array(F); print("stations x summers", len(A), "| hours with thunder", int(A.sum()), "| flagged days", int((F == 1).sum()))
print("start of the 24 hours (Greenwich hour, minus: evening before) | flag and hours agree, share of days | flag but no thunder hour | thunder hour but no flag")
for s in range(-12, 13, 2):
    g = np.array([[a[24 * i + s:24 * i + s + 24].any() for i in range(2, 103)] for a in A]); f = F[:, 2:103]; ok = f >= 0
    print("%4d | %.3f | %d | %d" % (s, (g == f)[ok].mean(), (~g & (f == 1)).sum(), (g & (f == 0)).sum()))
LS = np.round(np.array(L) / 15).astype(int); z = np.zeros(24)
for a, l in zip(A, LS): z += np.roll(a.reshape(106, 24).sum(0), l)
print("thunder hours by local sun hour 0..23, share:", *["%.3f" % x for x in z / z.sum()])
q = np.zeros(5, int); share = []
for a, l in zip(A, LS):
    for i in range(3, 102):
        g = a[24 * i:24 * i + 24]  # Greenwich day; local sun time = Greenwich + l (l is -5 to -7)
        e = g[:-l].any(); n = g[-l:].any(); q += [e or n, e and not n, n and not e, e and n, 0]
print("Greenwich days with thunder %d: only in the hours that belong to the local evening before %d (%.2f), only on the day itself %d (%.2f), both %d (%.2f)" % (q[0], q[1], q[1] / q[0], q[2], q[2] / q[0], q[3], q[3] / q[0]))
P = np.zeros(3)
for a, l in zip(A, LS):
    for i in range(3, 101):
        s = 24 * i - l; m, n = a[s:s + 12].any(), a[s + 12:s + 24].any(); P += [m or n, n, m and not n]
print("local days (sun time) with thunder %d, with thunder noon to midnight %d (%.2f), only in the morning %.2f" % (P[0], P[1], P[1] / P[0], P[2] / P[0]))
