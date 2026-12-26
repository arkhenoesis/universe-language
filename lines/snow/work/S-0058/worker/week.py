"""S-0058, choice only. Thunder at stations in the south-east of the USA (box of Bell and others 2008), June to August.
usage: python3 -I week.py alone|noise|printed|cross MATERIAL OUTFOLDER [OMNI folder]
FIXED BEFORE ANY LOOK (written before the first run):
  station counts in a summer with >= 80 of 92 days and >= 5 thunder days
  day's value = share of counting stations with thunder; expected = 27-day smooth season of all years in use x the summer's mean
  MAIN NUMBER R = (thunder over expected, Tuesday to Thursday) / (the same, Saturday to Monday); direction known from print: R above 1
  printed years 1998-2009 may be looked at (practice); 1990-1997 and 2010-2024 are NEVER set beside the day of the week here
noise: false weeks of 6 and of 8 days with a free start in each summer (3 days in a row against 3 others); 7 is never used outside 1998-2009."""
import sys, site, os, csv, glob, datetime
sys.path.append(site.getusersitepackages())
import numpy as np
from concurrent.futures import ProcessPoolExecutor
what, M, OUT = sys.argv[1:4]; YS = list(range(1990, 2025)); PR = list(range(1998, 2010)); TE = [y for y in YS if y not in PR]
JJA = lambda y: (datetime.date(y, 6, 1) - datetime.date(y, 1, 1)).days
def read(p):
    y = int(p.split("/")[-2]); x = np.full(366, -1, np.int8); n = np.zeros(366, np.int16)
    for r in csv.DictReader(open(p)):
        d = datetime.date.fromisoformat(r["DATE"]); i = d.timetuple().tm_yday - 1; x[i] = r["FRSHTT"][4] == "1"; n[i] = int(r["TEMP_ATTRIBUTES"])
    return x, n
def data():
    f = M + "/us.npz"
    if not os.path.exists(f):
        P = sorted(glob.glob(M + "/gsod/*/*.csv")); st = sorted({os.path.basename(p) for p in P}); X = np.full((len(YS), len(st), 366), -1, np.int8); N = np.zeros((len(YS), len(st), 366), np.int16)
        with ProcessPoolExecutor(4) as ex:
            for p, (x, n) in zip(P, ex.map(read, P, chunksize=32)): i, j = int(p.split("/")[-2]) - 1990, st.index(os.path.basename(p)); X[i, j], N[i, j] = x, n
        np.savez_compressed(f, X=X, N=N, st=st)
    z = np.load(f); return z["X"], z["N"]
def summer(X):
    """share per year and day, 92 days; stations that count"""
    S, k = [], []
    for i, y in enumerate(YS):
        x = X[i][:, JJA(y):JJA(y) + 92]; q = ((x >= 0).sum(1) >= 80) & ((x == 1).sum(1) >= 5); x = x[q]; S.append((x == 1).sum(0) / np.maximum((x >= 0).sum(0), 1)); k.append((len(q), int(((x >= 0).sum(1) >= 80).sum()), int(q.sum())))
    return np.array(S), k
def ratio(S):
    """thunder over expected, 1 on average"""
    a = S / S.mean(1, keepdims=True); c = a.mean(0); p = np.concatenate([c[13:0:-1], c, c[-2:-15:-1]]); c = np.convolve(p, np.ones(27) / 27, "valid"); a = a / c; return a / a.mean(1, keepdims=True)
def R(a, m, w): return a[m].mean() / a[w].mean()
def noise(a, rng, n=4000):
    out = {}
    for P in (6, 8):
        d = np.arange(92)[None]; v = []
        for _ in range(n): l = (d + rng.integers(0, P, (len(a), 1))) % P; v.append(np.log(R(a, l < 3, (l >= P // 2) & (l < P // 2 + 3))))
        out[P] = np.std(v)
    return out
X, N = data(); S, k = summer(X); I = lambda ys: [y - 1990 for y in ys]
if what == "alone":
    print("year | stations with files, all | counting | mean share of stations with thunder on a summer day | daily sd over mean")
    for y, s, q in zip(YS, S, k): print(y, "|", q[2], "| %.3f | %.2f" % (s.mean(), s.std() / s.mean()))
    a = ratio(S); b = a - 1; print("day-to-day correlation at 1, 2, 3, 4 days:", *["%.2f" % ((b[:, :-j] * b[:, j:]).mean() / (b * b).mean()) for j in (1, 2, 3, 4)])
if what == "noise":
    rng = np.random.default_rng(58)
    for n, ys in (("printed 1998-2009", PR), ("test 1990-1997", list(range(1990, 1998))), ("test 2010-2024", list(range(2010, 2025))), ("test, both", TE)):
        a = ratio(S[I(ys)]); v = noise(a, rng); s = max(v.values()); print("%-18s summers %d | sd of log R: false week of 6 days %.4f, of 8 days %.4f | 1.64 sd = %.3f, 1.96 sd = %.3f" % (n, len(ys), v[6], v[8], np.exp(1.64 * s), np.exp(1.96 * s)))
if what == "printed":
    ys = PR; a = ratio(S[I(ys)]); w = np.array([[(datetime.date(y, 6, 1) + datetime.timedelta(d)).weekday() for d in range(92)] for y in ys]); s = max(noise(a, np.random.default_rng(59)).values()); r = R(a, (w >= 1) & (w <= 3), (w >= 5) | (w == 0))
    print("1998-2009, one look: R %.3f, log R over sd %.2f (sd %.4f)" % (r, np.log(r) / s, s)); print("Monday to Sunday:", *["%.3f" % a[w == d].mean() for d in range(7)])
    print("hours reported per day, Monday to Sunday:", *["%.2f" % np.mean([N[y - 1990][:, JJA(y):JJA(y) + 92][:, w[i] == d][X[y - 1990][:, JJA(y):JJA(y) + 92][:, w[i] == d] >= 0].mean() for i, y in enumerate(ys)]) for d in range(7)])
if what == "cross":
    """first candidate: thunder of one year beside turns of the Sun's field of ANOTHER year only; the true pairs are never formed"""
    F = {}; O = sys.argv[4]
    for y in YS:
        k, s = np.zeros(366), np.zeros(366)
        for d, bx, by in np.loadtxt(f"{O}/{y}.dat", usecols=(1, 12, 13)):
            if bx < 999 and by < 999: k[int(d) - 1] += 1; s[int(d) - 1] += (bx > 0 and by < 0) * 1 - (bx < 0 and by > 0) * 1
        g = np.where(k > 0, np.sign(s), 9); t = [d for d in range(4, 362) if len(set(g[d - 4:d])) == 1 and len(set(g[d:d + 4])) == 1 and g[d] * g[d - 1] == -1]; F[y] = t
    print("clean turns a year (4 days of one direction, then 4 of the other):", *[len(F[y]) for y in YS])
    T = np.array([(X[i] == 1).sum(0) / np.maximum((X[i] >= 0).sum(0), 1) for i in range(len(YS))])[:, :365]; m = T.mean(1, keepdims=True); c = (T / m).mean(0); c = np.convolve(np.concatenate([c[-13:], c, c[:13]]), np.ones(27) / 27, "valid"); E = c * m
    Z = np.zeros((len(YS), len(YS), 2, 2))
    for i in range(len(YS)):
        for j, y in enumerate(YS):
            if i == j: Z[i, j] = np.nan; continue
            for d in F[y]:
                u = d + 1; o = [d + l for l in (-4, -3, -2, 3, 4) if d + l < 365]; Z[i, j] += [[T[i, u], E[i, u]], [T[i, o].sum(), E[i, o].sum()]]
    rng = np.random.default_rng(60); v = []
    while len(v) < 4000:
        p = rng.permutation(len(YS))
        if (p == np.arange(len(YS))).any(): continue
        z = Z[np.arange(len(YS)), p].sum(0); v.append(np.log(z[0, 0] / z[0, 1] / (z[1, 0] / z[1, 1])))
    v = np.array(v); print("day +1 against days -4 to -2, +3, +4: turns %d, middle %.3f, sd of log %.4f; 1.96 sd = %.3f" % (sum(map(len, F.values())), np.exp(np.median(v)), v.std(), np.exp(1.96 * v.std())))
