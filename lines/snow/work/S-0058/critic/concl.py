"""S-0058, attack on the conclusion. Own program; own reader (concl_load.py). Counts only.
usage: python3 -I concl.py CACHE.npz flag|error|gap|step"""
import sys, datetime as T, site, warnings; warnings.simplefilter("ignore")
sys.path.append(site.getusersitepackages()); import numpy as np
z = np.load(sys.argv[1]); th, rn, hr, pr, ll, ID = [z[k] for k in ("th", "rn", "hr", "pr", "ll", "id")]; Y = np.arange(1990, 2025); what = sys.argv[2]
def zeller(y, m, d):  # 0 = Monday, by formula, not by the library
    if m < 3: m += 12; y -= 1
    return (d + 13 * (m + 1) // 5 + y + y // 4 - y // 100 + y // 400 + 5) % 7
W = np.array([[zeller((T.date(y, 6, 1) + T.timedelta(d)).year, (T.date(y, 6, 1) + T.timedelta(d)).month, (T.date(y, 6, 1) + T.timedelta(d)).day) for d in range(92)] for y in Y])
assert W[Y == 2023][0][0] == 3 and W[Y == 1990][0][0] == 4  # 1 June 2023 Thursday, 1 June 1990 Friday
ok = th >= 0; n = ok.sum(2); td = (th == 1).sum(2); H = np.where(ok, hr, 0).sum(2) / np.maximum(n, 1); wk = W[:, None, :] < 5
dh = np.where(ok & wk, hr, 0).sum(2) / np.maximum((ok & wk).sum(2), 1) - np.where(ok & ~wk, hr, 0).sum(2) / np.maximum((ok & ~wk).sum(2), 1)
KEEP = (n >= 80) & (td >= 5) & (H >= 20) & (abs(dh) <= 1)
PR = (Y >= 1998) & (Y <= 2009); A = Y < 1998; B = Y > 2009; TE = ~PR
def table(x, good, keep):  # share of stations by day, one row a summer
    k = keep[:, :, None] & good; return (np.where(k, x, 0)).sum(1) / k.sum(1)
def over(S):  # over the summer's mean, over a 27-day smooth of the mean summer
    a = S / S.mean(1, keepdims=True); c = np.pad(a.mean(0), 13, mode="reflect"); a = a / np.convolve(c, np.ones(27) / 27, "valid"); return a / a.mean(1, keepdims=True)
def rat(a, w, late=0): v = (w - 1 - late) % 7; return a[v < 3].mean() / a[(v >= 4)].mean()
def R(ys, x=th == 1, good=ok, keep=KEEP, late=0): return rat(over(table(x, good, keep)[ys]), W[ys], late)
def rows(ys, late=0):  # one log ratio a summer is noisy; sums of the two sides are kept instead
    a = over(table(th == 1, ok, KEEP)[ys]); v = (W[ys] - 1 - late) % 7; return np.stack([(a * (v < 3)).sum(1), (v < 3).sum(1), (a * (v >= 4)).sum(1), (v >= 4).sum(1)], 1)
lr = lambda c: np.log(c[..., 0] / c[..., 1] / (c[..., 2] / c[..., 3])); g = np.random.default_rng(5899)
blocks = (("23 other summers", TE), ("1990-1997", A), ("2010-2024", B), ("1998-2009", PR))
if what == "flag":
    print("R by the plan:", *["%s %.3f" % (t, R(y)) for t, y in blocks])
    s = np.where(KEEP, td / np.maximum(n, 1), np.nan); print("\nshare of days with the thunder digit, mean of counting stations, by summer"); print(*["%d %.3f" % (y, np.nanmean(s[i])) for i, y in enumerate(Y)])
    raw = np.where(n >= 80, td / np.maximum(n, 1), np.nan)
    print("station-summers with 80 days but under 5 thunder days, by summer:", *["%d:%d" % (y, ((n[i] >= 80) & (td[i] < 5)).sum()) for i, y in enumerate(Y)])
    rel = raw / np.nanmedian(raw, 1, keepdims=True); jumps = []
    for j in range(len(ID)):
        for i in range(3, 33):
            a, b = rel[i - 3:i, j], rel[i:i + 3, j]
            if np.isfinite(a).all() and np.isfinite(b).all() and max(a.mean(), .01) / max(b.mean(), .01) > 2 or np.isfinite(a).all() and np.isfinite(b).all() and max(b.mean(), .01) / max(a.mean(), .01) > 2: jumps.append((Y[i], j))
    js = {j for _, j in jumps}; print("stations whose share against the others changes by a factor over 2 from three summers to the next three:", len(js), "| by summer of the change", *["%d:%d" % (y, sum(q == y for q, _ in jumps)) for y in Y if any(q == y for q, _ in jumps)])
    nj = np.array([j not in js for j in range(len(ID))]); st = KEEP.sum(0) >= 30
    la = np.nanmean(ll[:, :, 0], 0); lo = np.nanmean(ll[:, :, 1], 0); hi = np.nanmean(s, 0) > np.nanmedian(np.nanmean(s, 0))
    tests = [("no jump", KEEP & nj), ("count in 30 of 35 summers", KEEP & st), ("all 92 days there", KEEP & (n == 92)), ("23 hours or more", KEEP & (H >= 23)), ("no station rule but 80 days", n >= 80), ("20 thunder days or more", KEEP & (td >= 20)), ("much thunder", KEEP & hi), ("little thunder", KEEP & ~hi), ("east of 90 W", KEEP & (lo > -90)), ("west of 90 W", KEEP & (lo <= -90)), ("north of 36 N", KEEP & (la > 36)), ("south of 36 N", KEEP & (la <= 36))]
    print("\nR under other choices (all looks): 23 summers, 1990-1997, 2010-2024, 1998-2009 | stations a summer")
    for t, k in tests: print("%-30s" % t, *["%.3f" % R(y, keep=k) for _, y in blocks], "| %.0f" % k.sum(1).mean())
    print("days one later", *["%.3f" % R(y, late=1) for _, y in blocks]); print("days one earlier", *["%.3f" % R(y, late=-1) for _, y in blocks])
    k = KEEP[:, :, None] & ok; print("share of days without report among counting stations, Mon..Sun", *["%.4f" % (1 - (k & (W[:, None] == d))[TE].sum() / (KEEP[TE][:, :, None] & (W[TE][:, None] == d)).sum()) for d in range(7)])
if what == "error":
    print("one 95 percent interval for R, each way of counting the noise")
    for t, y in blocks:
        for late in (0, 1):
            c = rows(y, late); m = len(c); r = lr(c.sum(0)); bs = lr(c[g.integers(0, m, (20000, m))].sum(1)); jk = np.array([lr(np.delete(c, i, 0).sum(0)) for i in range(m)]); sj = np.sqrt((m - 1) / m * ((jk - jk.mean()) ** 2).sum())
            a = over(table(th == 1, ok, KEEP)[y]); f = {}
            for P in (6, 8):
                d = np.arange(92)[None]; v = []
                for _ in range(4000): l = (d + g.integers(0, P, (m, 1))) % P; q = P // 2; v.append(np.log(a[l < 3].mean() / a[(l >= q) & (l < q + 3)].mean()))
                f[P] = np.std(v)
            t975 = {23: 2.074, 8: 2.365, 15: 2.145, 12: 2.201}[m]; s = np.sqrt((sj ** 2 + f[6] ** 2 + f[8] ** 2) / 3)
            print("%-17s %s R %.3f | sd of log R: summers left out %.4f, false weeks %.4f %.4f, middle %.4f | drawn summers %.3f to %.3f | t with the middle sd %.3f to %.3f, with the largest %.3f to %.3f" % (t, "a day late" if late else "same day  ", np.exp(r), sj, f[6], f[8], s, *np.exp(np.quantile(bs, [.025, .975])), *np.exp([r - t975 * s, r + t975 * s]), *np.exp([r - t975 * max(sj, f[6], f[8]), r + t975 * max(sj, f[6], f[8])])))
    print("\nany phase: largest R over the seven choices of three days in a row against the three opposite; share of false weeks of 7 (free start each summer) as high")
    for t, y in blocks:
        a = over(table(th == 1, ok, KEEP)[y]); m = len(a); top = max(rat(a, W[y], s) for s in range(7)); d = np.arange(92)[None]; v = []
        for _ in range(3000): w = (d + g.integers(0, 7, (m, 1))) % 7; v.append(max(rat(a, w, s) for s in range(7)))
        print("%-17s largest %.3f | middle of false weeks %.3f | as high %.3f" % (t, top, np.median(v), np.mean(np.array(v) >= top)))
if what == "gap":
    c = rows(np.ones(35, bool)); r1, r2 = lr(c[PR].sum(0)), lr(c[TE].sum(0)); gap = r1 - r2; print("one season for all 35: printed %.3f, others %.3f, all %.3f, gap in log %.3f" % (*np.exp([r1, r2, lr(c.sum(0))]), gap))
    m = 35; jk = np.array([lr(np.delete(c, i, 0).sum(0)) for i in range(m)]); sj = np.sqrt((m - 1) / m * ((jk - jk.mean()) ** 2).sum()); e = lr(c); r = lr(c.sum(0)); print("all 35: sd %.4f, R %.3f to %.3f | trimmed: middle summer %.3f, mean of logs %.3f" % (sj, *np.exp([r - 2.03 * sj, r + 2.03 * sj]), np.exp(np.median(e)), np.exp(e.mean())))
    v = []
    for _ in range(40000): p = g.permutation(35); v.append(lr(c[p[:12]].sum(0)) - lr(c[p[12:]].sum(0)))
    v = np.array(v); print("12 summers drawn at random: gap as large one way %.4f, either way %.4f" % ((v >= gap).mean(), (abs(v) >= gap).mean()))
    u = []
    for _ in range(20000): p = c[g.permutation(35)]; u.append(max(lr(p[i:i + 12].sum(0)) - lr(np.delete(p, range(i, i + 12), 0).sum(0)) for i in range(24)))
    print("best run of 12 summers in a row, order shuffled: gap as large %.4f" % (np.array(u) >= gap).mean())
    o = ~np.isin(Y, (2021, 2023)); c3 = c[o]; P3 = PR[o]; g3 = lr(c3[P3].sum(0)) - lr(c3[~P3].sum(0)); v = []
    for _ in range(40000): p = g.permutation(33); v.append(lr(c3[p[:12]].sum(0)) - lr(c3[p[12:]].sum(0)))
    print("without 2021 and 2023: gap %.3f, as large one way %.4f" % (g3, (np.array(v) >= g3).mean()))
    a = over(table(th == 1, ok, KEEP)); k = []; d = np.arange(92)[None]
    for P in (6, 8):
        q = P // 2
        for _ in range(6000):
            l = (d + g.integers(0, P, (35, 1))) % P; h = lambda y: np.log(a[y][l[y] < 3].mean() / a[y][(l[y] >= q) & (l[y] < q + 3)].mean()); k.append((h(PR), h(TE)))
    k = np.array(k); q = k[:, 0] - k[:, 1]; print("false weeks: gap as large one way: 6 days %.4f, 8 days %.4f | sd %.4f %.4f" % ((q[:6000] >= gap).mean(), (q[6000:] >= gap).mean(), q[:6000].std(), q[6000:].std()))
    print("if the true R is x: chance that the printed years give 1.13 or more | that the 23 give 0.975 or less (false weeks of 6; 8)")
    for x in (1.0, 1.02, 1.04, 1.05, 1.06, 1.08, 1.10, 1.13): print("%.2f | %.4f; %.4f | %.4f; %.4f" % (x, *[(np.log(x) + k[i, 0] >= r1).mean() for i in (slice(0, 6000), slice(6000, 12000))], *[(np.log(x) + k[i, 1] <= r2).mean() for i in (slice(0, 6000), slice(6000, 12000))]))
    f = [np.std(e), np.sqrt(np.mean([np.log(a[i][(np.arange(92) + s) % Q < 3].mean() / a[i][((np.arange(92) + s) % Q >= Q // 2) & ((np.arange(92) + s) % Q < Q // 2 + 3)].mean()) ** 2 for i in range(35) for Q in (6, 8) for s in range(Q)]))]; print("one summer: sd of log R %.3f, false weeks %.3f: no room for a true size that changes by summer if about equal" % tuple(f))
if what == "step":
    print("printed years only, rain in the same files (no look at rain by weekday in the test years)")
    w = np.nan_to_num(pr) > 0.005; o2 = ok & np.isfinite(pr)
    print("R of days with 0.01 inch or more %.3f | of the rain digit %.3f | of the thunder digit %.3f" % (R(PR, w, o2), R(PR, rn == 1), R(PR)))
    print("R of the mean amount %.3f | of days with 0.25 inch or more %.3f, 1 inch %.3f" % (R(PR, np.nan_to_num(pr), o2), R(PR, np.nan_to_num(pr) > .245, o2), R(PR, np.nan_to_num(pr) > .995, o2)))
