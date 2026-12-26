"""S-0057, the locked count. Is British thunder more frequent on days when the Sun's field near the Earth points toward the Sun (T) than away (A)?
usage: python3 -I run.py STAGE MATERIAL OUTFOLDER, stages in this order: thunder, check, main, second, looks. Each stage refuses if the one before is missing.
Station: the 183 British stations of worker and critic (number 03..., country UK, no WBAN number, open through 2001-2006), files from NOAA's open door.
A station counts in a year with >= 90 % of days and one thunder day; a year counts with >= 30 such stations and 100 station-days of thunder."""
import sys, site, os, csv, glob, datetime
sys.path.append(site.getusersitepackages())
import numpy as np
from concurrent.futures import ProcessPoolExecutor
STAGE, M, OUT = sys.argv[1:4]; G = M + "/gsod_open"; L = np.log; N = 10000
PAPER = list(range(2001, 2007)); TESTY = [y for y in range(1975, 2025) if y not in PAPER]
MINUS = set(range(1981, 1990)) | set(range(2001, 2013)); PLUS = set(range(1975, 1980)) | set(range(1991, 2000)) | set(range(2015, 2024))
leap = lambda y: y % 4 == 0
nd = lambda y: 366 if leap(y) else 365
MON = np.array([(datetime.date(2004, 1, 1) + datetime.timedelta(d)).month for d in range(366)])      # calendar with 366 places; place 59 = 29 February
def cal(x, y, gap):
    """year's days on 366 calendar places; a common year gets `gap` on 29 February ('28' = value of the 28th)"""
    if leap(y): return x
    return np.insert(x, 59, x[58] if gap == "28" else gap)

# ---- thunder alone
def read(a):
    y, p = a; x = np.full(nd(y), -1, np.int8)
    for r in csv.DictReader(open(p)):
        d = datetime.date.fromisoformat(r["DATE"]); assert d.year == y; x[d.timetuple().tm_yday - 1] = r["FRSHTT"][4] == "1"
    return x
def share(X):
    """share of the counting stations with thunder, day by day; number of stations; station-days of thunder"""
    q = ((X == 1).sum(1) >= 1) & ((X >= 0).mean(1) >= .9); X = X[q]; return (X == 1).sum(0) / np.maximum((X >= 0).sum(0), 1), int(q.sum()), int((X == 1).sum())
def thunder():
    ids = {l.strip().split("/")[1] for l in open(M + "/gsod/list.txt")}; out = {}; rows = []
    with ProcessPoolExecutor(4) as ex:
        for y in range(1975, 2025):
            P = sorted(glob.glob(f"{G}/{y}/*.csv")); k = np.array([os.path.basename(p) in ids for p in P]); X = np.array(list(ex.map(read, [(y, p) for p in P], chunksize=8)))
            s, n, c = share(X[k]); w, nw, cw = share(X); out[f"s{y}"], out[f"w{y}"] = s, w; full = int(((X[k] >= 0).mean(1) >= .9).sum())
            rows.append((y, int(k.sum()), full, n, c, n >= 30 and c >= 100, len(P), nw, cw))
    np.savez(G + "/shares.npz", **out)
    print("year | files, with 90 % of days, of these with thunder = COUNT | station-days of thunder | passes || all British stations: files, count, thunder")
    for r in rows: print("%d | %3d %3d %3d | %4d | %s || %3d %3d %4d" % (*r[:5], "yes" if r[5] else "NO", *r[6:]))
    ok = [r[0] for r in rows if r[5] and r[0] in TESTY]; print("test years that pass:", len(ok)); print("LIST", *ok); print("2001-2006 that pass:", *[r[0] for r in rows if r[5] and r[0] in PAPER])

# ---- field
def field(y, rule="paper"):
    """+1 toward, -1 away, 0 neither, 9 unknown"""
    if rule == "daily":
        g = np.full((nd(y), 2), np.nan)
        for r in DAILY[DAILY[:, 0] == y]:
            if r[2] < 999 and r[3] < 999: g[int(r[1]) - 1] = r[2:]
        a, b = g.T; return np.where(np.isnan(a), 9, np.where((a > 0) & (b < 0), 1, np.where((a < 0) & (b > 0), -1, 0)))
    s, k = np.zeros(nd(y)), np.zeros(nd(y))
    for d, bx, by in np.loadtxt(f"{M}/omni/h/{y}.dat", usecols=(1, 12, 13)):
        if bx < 999 and by < 999: d = int(d) - 1; k[d] += 1; s[d] += (bx > 0 and by < 0) * 1 - (bx < 0 and by > 0) * 1
    m = s / np.maximum(k, 1); return np.where(k == 0, 9, np.where(m > .3, 1, np.where(m < -.3, -1, 0)))

# ---- counting
def smooth(c, w=27): k = w // 2; return np.convolve(np.concatenate([c[-k:], c, c[:k]]), np.ones(w) / w, "valid")
def thunders(ys, key="s"):
    """thunder on 366 places; places that do not exist hold 0 and are masked"""
    z = np.load(G + "/shares.npz"); return np.array([cal(z[f"{key}{y}"], y, 0.) for y in ys]), np.array([cal(np.ones(nd(y)), y, 0.) for y in ys])
def expect(T, W):
    """season: every year over its own mean, mean of all years, 27-day smooth over the ring of 365 days; times the year's mean"""
    m = (T.sum(1) / W.sum(1))[:, None]; c = np.delete(T / m, 59, 1).mean(0); return np.insert(smooth(c), 59, smooth(c)[58]) * m * W
def fields(ys, rule="paper"): return np.array([cal(field(y, rule), y, "28") for y in ys])
def table(T, E, W, S):
    """row = thunder year, column = field year: thunder on T, expected on T, thunder on A, expected on A"""
    a, b = (S == 1) * 1., (S == -1) * 1.; T = T * W; return np.array([T @ a.T, E @ a.T, T @ b.T, E @ b.T])
def lr(q): return L(q[0] / q[1] / (q[2] / q[3]))
def derange(n, m, rng, ban=None):
    """m shuffles of n years in which no year keeps its own"""
    out = []; c = 0
    while c < m:
        P = rng.permuted(np.tile(np.arange(n), (4 * m, 1)), axis=1); P = P[(P != np.arange(n)).all(1)]; out.append(P); c += len(P)
    return np.concatenate(out)[:m]
def swaps(Q, P): return lr(Q[:, np.arange(P.shape[1]), P].sum(2))
def own(Q): return lr(np.trace(Q, axis1=1, axis2=2))
def tell(name, Q, rng):
    r = own(Q); v = swaps(Q, derange(Q.shape[1], N, rng)); lo, mid, hi95, hi = np.exp(np.quantile(v, [.025, .5, .95, .975]))
    print("%-34s R %.3f | swaps: middle %.3f, 95 of 100 between %.3f and %.3f, one-side 95 %% border %.3f, sd of log %.4f | chance: as high %.4f, as far either way %.4f | years %d" % (name, np.exp(r), mid, lo, hi, hi95, v.std(), (v >= r).mean(), (abs(v - np.median(v)) >= abs(r - np.median(v))).mean(), Q.shape[1])); return r, v
def poles(Q, ys, rng):
    k = np.array([y in MINUS for y in ys]); p = np.array([y in PLUS for y in ys]); assert not (k & p).any()
    sub = lambda k: Q[:, k][:, :, k]; return sub(k), sub(p)
def word(R, beats, Rm, d): return "seen again" if R >= 1.15 and beats else "not seen again" if R < 1.10 and Rm < 1.15 and abs(d) <= 1.96 else "cannot tell"
def years(): return [int(v) for v in next(l for l in open(OUT + "/thunder_alone.txt") if l.startswith("LIST")).split()[1:]]

def check():
    print("A. The paper's own years, 2001-2006, files from the open door"); T, W = thunders(PAPER); E = expect(T, W); S = fields(PAPER); r = np.exp(own(table(T, E, W, S)))
    a, b = (S == 1) & (W == 1), (S == -1) & (W == 1); print("   R %.4f, raw %.4f, days T %d A %d" % (r, T[a].mean() / T[b].mean(), a.sum(), b.sum())); ok = abs(r - 1.23) <= .03; print("   asked: 1.23 within 0.03:", "HOLDS" if ok else "FAILS")
    if not ok: return
    ys = years(); n = len(ys); assert n >= 30, "worthless"; rng = np.random.default_rng(570); T, W = thunders(ys); E = expect(T, W); S = fields(ys)
    def swapped(T, E): Q = table(T, E, W, S); Q[:, np.arange(n), np.arange(n)] = np.nan; return Q          # the true pairs are wiped out here
    Q = swapped(T, E); P = derange(n, N, rng); v = swaps(Q, P); print(f"B. {n} test years, thunder beside the field of OTHER years only; the true pairs are wiped out")
    print("   middle of R %.3f, sd of log %.4f, 95 of 100 between %.3f and %.3f" % (np.exp(np.median(v)), v.std(), *np.exp(np.quantile(v, [.025, .975]))))
    mi, pl = np.array([y in MINUS for y in ys]), np.array([y in PLUS for y in ys]); C = {}
    dsd = np.std(lr(Q[:, np.arange(n), P][:, :, mi].sum(2)) - lr(Q[:, np.arange(n), P][:, :, pl].sum(2)))
    for f in (1., 1.10, 1.23, 1.37):
        w, R = [], []
        for j in range(600):
            p = P[j]; t = T.copy()
            if f > 1: t[(S[p] == -1) & (rng.random(T.shape) > 1 / f)] = 0
            q = swapped(t, expect(t, W)); u = P[(P != p).all(1)]; v = swaps(q, u); x = q[:, np.arange(n), p]; r = lr(x.sum(1)); a, b = lr(x[:, mi].sum(1)), lr(x[:, pl].sum(1))
            w.append(word(np.exp(r), (r > np.quantile(v, .95)), np.exp(a), (a - b) / dsd)); R.append((r, r > np.quantile(v, .95)))
        R = np.array(R); print("   planted %.2f: middle R %.3f; above 95 %% of swaps %.3f; words: seen %.3f, not seen %.3f, cannot tell %.3f (600 worlds)" % (f, np.exp(np.median(R[:, 0])), R[:, 1].mean(), *[np.mean([c == k for c in w]) for k in ("seen again", "not seen again", "cannot tell")])); C[f] = np.mean([c == "seen again" for c in w])
    print("   planted 1.37 found:", "HOLDS" if C[1.37] >= .9 else "FAILS")

def main():
    assert open(OUT + "/check.txt").read().count("HOLDS") == 2, "check first"
    ys = years(); rng = np.random.default_rng(57); T, W = thunders(ys); Q = table(T, expect(T, W), W, fields(ys)); r, v = tell("MAIN NUMBER", Q, rng)
    A, B = poles(Q, ys, rng); a, va = tell("paper's poles", A, rng); b, vb = tell("other poles", B, rng); sd = (va - vb).std(); d = (a - b) / sd
    print("difference of the poles in log R %.3f, sd %.3f: %.2f sd" % (a - b, sd, d)); print("WORD:", word(np.exp(r), r > np.quantile(v, .95), np.exp(a), d))
    np.save(G + "/main_done.npy", np.array([r]))

def second():
    assert os.path.exists(G + "/main_done.npy"); ys = np.array(years()); rng = np.random.default_rng(58); T, W = thunders(ys); E = expect(T, W); S = fields(ys); Q = table(T, E, W, S)
    global DAILY; DAILY = np.loadtxt(M + "/omni/omni_01_av.dat", usecols=(0, 1, 12, 13))
    for n, k in (("1975-2000", ys <= 2000), ("2007-2024", ys >= 2007)): tell(n, Q[:, k][:, :, k], rng)
    c = np.isin(MON, range(3, 9)); tell("March to August", table(T * c, E * c, W, S), rng); tell("daily-mean direction", table(T, E, W, fields(ys, "daily")), rng)

def looks():
    assert os.path.exists(OUT + "/second.txt"); ys = np.array(years()); rng = np.random.default_rng(59); T, W = thunders(ys); E = expect(T, W); S = fields(ys); Q = table(T, E, W, S); n = len(ys)
    tab = {int(l.split("|")[0]): l.split("|") for l in open(OUT + "/thunder_alone.txt") if l[4:6] == " |" and l[:4].isdigit()}; on = W == 1
    print("TOLD IN ANY CASE\nyear | stations | station-days of thunder | R | days T, A, neither, unknown")
    for i, y in enumerate(ys): print(y, "|", tab[y][1].split()[2], "|", tab[y][2].strip(), "| %.2f |" % np.exp(lr(Q[:, i, i])), *[int(((S[i] == v) & on[i]).sum()) for v in (1, -1, 0, 9)])
    print("all years: days T %d, A %d, neither %d, unknown %d of %d; years with R above 1: %d of %d" % (*[((S == v) & on).sum() for v in (1, -1, 0, 9)], on.sum(), sum(lr(Q[:, i, i]) > 0 for i in range(n)), n))
    a, b = (S == 1) & on, (S == -1) & on; print("raw ratio without season: %.3f" % (T[a].mean() / T[b].mean())); r = own(Q)
    t, e = np.concatenate([T[a], T[b]]), np.concatenate([E[a], E[b]]); na = a.sum(); s = []
    for _ in range(N): p = rng.permutation(len(t))[:na]; x, y = t[p].sum(), e[p].sum(); s.append(lr([x, y, t.sum() - x, e.sum() - y]))
    s = np.array(s); v = swaps(Q, derange(n, N, rng)); print("days shuffled one by one: sd of log %.4f, as high %.4f, either way %.4f | our swaps: sd %.4f, as high %.4f, either way %.4f" % (s.std(), (s >= r).mean(), (abs(s) >= abs(r)).mean(), v.std(), (v >= r).mean(), (abs(v - np.median(v)) >= abs(r - np.median(v))).mean()))
    print("LOOKS (no word rests on them)"); F = {y: field(y) for y in range(1975, 2025)}; line = np.concatenate([F[y] for y in F]); start = {y: sum(nd(x) for x in range(1975, y)) for y in F}; pad = np.full(10, 9)
    line = np.concatenate([pad, line, pad]); P = derange(n, N, rng); lag = []
    for k in range(-10, 11):       # k > 0: field k days BEFORE the thunder
        s = np.array([cal(line[10 + start[y] - k:10 + start[y] - k + nd(y)], y, "28") for y in ys]); q = table(T, E, W, s); u = swaps(q, P); lag.append((k, np.exp(own(q)), (u >= own(q)).mean()))
    print("field moved by days (+ = field before the thunder): R (chance of as high)\n  ", ", ".join("%+d: %.3f (%.2f)" % x for x in lag))
    x = np.concatenate([T[i][on[i]] for i in range(n)]).copy(); own_i = np.concatenate([[i] * int(on[i].sum()) for i in range(n)]); pos = np.concatenate([np.flatnonzero(on[i]) for i in range(n)]); w = W.copy(); sp = []
    for _ in range(5):             # spell = the seven days in a row with the most thunder
        c = np.convolve(x, np.ones(7), "valid"); c[own_i[:-6] != own_i[6:]] = -1; j = int(c.argmax()); sp.append((int(ys[own_i[j]]), int(MON[pos[j]]))); w[own_i[j:j + 7], pos[j:j + 7]] = 0; x[j:j + 7] = -9
    print("five biggest spells of 7 days (year, month):", sp); g = w == 1; tell("without the five spells", table(T * g, E * g, w, S), rng)
    c = np.isin(MON, (9, 10, 11, 12, 1, 2)); tell("September to February", table(T * c, E * c, W, S), rng)
    print("ADDED BY THE WORKER, not in the plan: all British stations of each year, not only those open through 2001-2006"); T, W = thunders(ys, "w"); tell("all British stations", table(T, expect(T, W), W, S), rng)
{"thunder": thunder, "check": check, "main": main, "second": second, "looks": looks}[STAGE]()
