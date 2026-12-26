"""S-0058 critic. Own program. FORBIDDEN and not done: thunder by true day of the week outside 1998-2009. Guard: weekday() refuses those years.
usage: python3 -I attack.py back|hours|noise|shuffle|worlds|choices|control MATERIAL"""
import sys, datetime
import site; sys.path.append(site.getusersitepackages()); import numpy as np
what, M = sys.argv[1:3]; z = np.load(M + "/us.npz"); X, N, st = z["X"], z["N"], z["st"]; Y0 = 1990; rng = np.random.default_rng(580)
PR, T1, T2 = list(range(1998, 2010)), list(range(1990, 1998)), list(range(2010, 2025)); BL = {"1990-1997": T1, "2010-2024": T2, "both": T1 + T2, "1998-2009": PR}
def true_week(ys, a0, n, thunder=True):
    assert not thunder or set(ys) <= set(PR), "forbidden"
    return np.array([[(datetime.date(y, *a0) + datetime.timedelta(d)).weekday() for d in range(n)] for y in ys])
def share(ys, a0=(6, 1), n=92, few=5, days=80 / 92, hours=0., part=None):
    out = []
    for y in ys:
        s = (datetime.date(y, *a0) - datetime.date(y, 1, 1)).days; x = X[y - Y0][:, s:s + n]; h = N[y - Y0][:, s:s + n]
        k = ((x >= 0).sum(1) >= days * n) & ((x == 1).sum(1) >= few) & (np.where(x >= 0, h, 0).sum(1) / np.maximum((x >= 0).sum(1), 1) >= hours)
        if part is not None: k &= part[y - Y0]
        x = x[k]; out.append((x == 1).sum(0) / np.maximum((x >= 0).sum(0), 1))
    return np.array(out)
def rel(S, w=27):
    a = S / S.mean(1, keepdims=True); c = a.mean(0); h = w // 2; c = np.convolve(np.r_[c[h:0:-1], c, c[-2:-h - 2:-1]], np.ones(w) / w, "valid"); a = a / c; return a / a.mean(1, keepdims=True)
def W(l, P, q=0.):
    """weights of the two sides; l = place in the week, 0 = first middle day; q = part of a day by which both sides are moved later"""
    k = (P + 1) // 2; m = lambda s: ((l - s) % P < 3) * 1.; f = lambda s: (1 - q) * m(s) + q * m(s + 1); return f(0), f(k)
def R(a, l, P, q=0.): m, w = W(l, P, q); return (a * m).sum() / m.sum() / ((a * w).sum() / w.sum())
def false(a, P, n=3000, q=0., f=None):
    v = np.zeros(n); d = np.arange(a.shape[1])[None]
    for i in range(n): l = (d + rng.integers(0, P, (len(a), 1))) % P; v[i] = np.log(R(a if f is None else a * f(l, P), l, P, q))
    return v
if what == "back":
    a = rel(share(PR)); w = true_week(PR, (6, 1), 92); l = (w - 1) % 7
    print("printed years 1998-2009: R %.3f |" % R(a, l, 7), "days Mon..Sun", *["%.3f" % a[w == d].mean() for d in range(7)])
    print("each printed summer, R:", *["%.2f" % R(a[i:i + 1], l[i:i + 1], 7) for i in range(12)])
    for q in (.25, .5): print("both sides moved later by %.2f day: R %.3f" % (q, R(a, l, 7, q)))
    c = np.array([a[w == d].mean() for d in range(7)]); f = np.fft.fft(c)[1] / 7 * 2; print("sinus fit: amplitude %.3f, peak at day %.1f (0 = noon of Monday in Greenwich)" % (abs(f), (-np.angle(f)) * 7 / 2 / np.pi % 7))
if what == "hours":
    print("hours reported per station-day by day of the week, June to August, stations with 80 days or more. No thunder here.\nyears | Mon..Sun | station-days with files, share of the mean Mon..Sun | under 20 hours, share Mon-Fri, Sat-Sun")
    bad = []
    for n, ys in [(str(y), [y]) for y in T1] + [("1998-2009", PR), ("2010-2016", list(range(2010, 2017))), ("2017-2024", list(range(2017, 2025)))]:
        w = true_week(ys, (6, 1), 92, False); H = np.zeros(7); C = np.zeros(7); U = np.zeros(7)
        for i, y in enumerate(ys):
            s = (datetime.date(y, 6, 1) - datetime.date(y, 1, 1)).days; x = X[y - Y0][:, s:s + 92] >= 0; h = N[y - Y0][:, s:s + 92]; x &= (x.sum(1) >= 80)[:, None]
            for d in range(7): g = x & (w[i] == d); H[d] += h[g].sum(); C[d] += g.sum(); U[d] += (g & (h < 20)).sum()
            for j in range(len(x)):
                if x[j].sum() < 80: continue
                e = h[j][x[j] & (w[i] < 5)].mean() - h[j][x[j] & (w[i] > 4)].mean()
                if abs(e) > 1 or h[j][x[j]].mean() < 20: bad.append((y, str(st[j]), round(float(h[j][x[j]].mean()), 1), round(float(e), 1)))
        nd = np.array([(w == d).sum() for d in range(7)]); r = C / nd; print(n, "|", *["%.2f" % v for v in H / C], "|", *["%.3f" % v for v in r / r.mean()], "| %.3f %.3f" % (U[:5].sum() / C[:5].sum(), U[5:].sum() / C[5:].sum()))
    print("station-summers under 20 hours a day or more than 1 hour between work days and weekend:", len(bad), "in", len({b[1] for b in bad}), "stations; by block", {k: sum(b[0] in v for b in bad) for k, v in BL.items()}, "\nmore than 1 hour between:", [b for b in bad if abs(b[3]) > 1][:40])
if what == "noise":
    print("sd of log R, false weeks of 6 8 9 10 days (free start in each summer; a week of 5 has no room for 3 days against 3); in 1998-2009 also 7")
    for n, ys in BL.items():
        a = rel(share(ys)); print("%-10s" % n, *["%d: %.4f" % (P, false(a, P).std()) for P in (6, 8, 9, 10)], "| 7: %.4f" % false(a, 7).std() if ys == PR else "", "| moved .25: 6: %.4f 8: %.4f" % (false(a, 6, q=.25).std(), false(a, 8, q=.25).std()))
if what == "shuffle":
    print("whole pieces of 7 days, each from another summer of the same block and moved by 1 to 6 days either way, put into a week of 7: sd of log R, 95 and 97.5 of 100 under")
    for n, ys in BL.items():
        a = rel(share(ys)); v = []; k = len(a)
        for _ in range(900):
            b = np.empty_like(a)
            for i in range(k):
                s = rng.integers(0, 7)
                for u in range(-s, 92, 7):
                    j = (i + rng.integers(1, k)) % k; o = u + rng.integers(1, 7) * rng.choice([-1, 1]); c = np.arange(o, o + 7); c = np.where(c < 0, c + 7, np.where(c > 91, c - 7, c)); c = np.clip(c, 0, 91); t = np.arange(u, u + 7); g = (t >= 0) & (t < 92); b[i, t[g]] = a[j, c[g]]
            v.append(np.log(R(b, (np.arange(92)[None] + rng.integers(0, 7, (k, 1))) % 7, 7)))
        v = np.array(v); print("%-10s sd %.4f | R %.3f, %.3f" % (n, v.std(), *np.exp(np.quantile(v, [.95, .975]))))
if what == "worlds":
    """truth f in the local afternoon of the three middle days, 1 on the three opposite, root between. The daily file writes part of it on the next day."""
    lo = np.log(float(sys.argv[3])) if len(sys.argv) > 3 else np.log(1.03); q0 = .25
    def plant(f, late=.25, pm=1., yr=None):
        def g(l, P):
            k = (P + 1) // 2; w = np.where(l < 3, f, np.where((l - k) % P < 3, 1., f ** .5)); w = 1 + pm * (w - 1); L = int(late); r = late - L; w = np.roll(w, L, 1); w = (1 - r) * w + r * np.roll(w, 1, 1); return w if yr is None else np.where(yr[:, None], w, 1.)
        return g
    for n, ys, q in (("both", T1 + T2, 0.), ("both", T1 + T2, .25), ("2010-2024", T2, 0.), ("2010-2024", T2, .25)):
        a = rel(share(ys)); yy = np.array(ys); Z = {P: false(a, P, q=q) for P in (6, 8)}; s = np.mean([Z[P].std() for P in Z]); hi = max(np.quantile(Z[P], .95) for P in Z)
        print("\n%s, sides moved later by %.2f day | seen from R %.3f | not seen under %.3f | mean sd %.4f\nworld | week of 6: seen, cannot tell, not seen | week of 8" % (n, q, np.exp(hi), np.exp(lo), s))
        for t, kw in [("%.2f, evening written next day (0.25)" % f, dict(f=f)) for f in (1., 1.03, 1.06, 1.09, 1.13, 1.18)] + [("1.13, clock as the claim", dict(f=1.13, late=0.)), ("1.13, after noon only (0.77)", dict(f=1.13, pm=.77)), ("1.13, a full day later (1.25)", dict(f=1.13, late=1.25)), ("1.13, years to 2015 only", dict(f=1.13, yr=yy < 2016)), ("1.13, years to 1997 only", dict(f=1.13, yr=yy < 1998)), ("1.13, years from 1995 only", dict(f=1.13, yr=yy > 1994))]:
            v = [false(a, P, 2000, q, plant(**kw)) for P in (6, 8)]; print("%-38s" % t, *["| %.2f %.2f %.2f" % ((x >= hi).mean(), ((x < hi) & (x >= lo)).mean(), (x < lo).mean()) for x in v])
if what == "choices":
    print("printed years only: R under other choices (as it is, both sides moved later by .25)")
    w = true_week(PR, (6, 1), 92); l = (w - 1) % 7; j4 = np.ones((12, 92)); j4[:, 33] = 0
    for n, a in (("as it is", rel(share(PR))), ("season 15 days", rel(share(PR), 15)), ("season 41 days", rel(share(PR), 41)), ("no thunder-day rule", rel(share(PR, few=0))), ("20 thunder days or more", rel(share(PR, few=20))), ("23 hours a day or more", rel(share(PR, hours=23)))): print("%-26s %.3f %.3f" % (n, R(a, l, 7), R(a, l, 7, .25)))
    a = rel(share(PR)); a2 = a.copy(); a2[:, 33] = 1; print("%-26s %.3f %.3f" % ("4 July set to 1", R(a2, l, 7), R(a2, l, 7, .25)))
    for i, y in enumerate(PR): k = np.arange(12) != i; print("without", y, "%.3f" % R(a[k], l[k], 7), end="; ")
    a = rel(share(T1 + T2)); d = np.arange(92)[None]; v = []; u = []
    b = a.copy(); b[:, 33] = 1; k = np.array(T1 + T2) != 2020
    for _ in range(3000): P = 6; q = (d + rng.integers(0, P, (len(a), 1))) % P; r = np.log(R(a, q, P)); v.append(np.log(R(b, q, P)) - r); u.append(np.log(R(a[k], q[k], P)) - r)
    print("\ntest years, false week of 6: change of log R (sd) if 4 July is set to 1: %.4f; without 2020: %.4f" % (np.std(v), np.std(u)))
if what == "control":
    print("cold half as control (same watchers, same flag; claim expects no week): false weeks of 6 and 8 days, sd of log R; no true weekday")
    for t, a0, n, few in (("January to March", (1, 1), 90, 0), ("March to May", (3, 1), 92, 0), ("October to December", (10, 1), 92, 0)):
        for m, ys in BL.items():
            if m == "1998-2009": continue
            S = share(ys, a0, n, few); a = S / S.mean(1, keepdims=True); print("%-20s %-10s mean share of stations %.3f | sd 6: %.3f 8: %.3f" % (t, m, S.mean(), false(a, 6, 1500).std(), false(a, 8, 1500).std()))
def keep():
    """station rule: in a summer at least 20 hours a day on average and at most 1 hour between Monday-Friday and Saturday-Sunday. Hours only, no thunder."""
    K = np.zeros((35, X.shape[1]), bool)
    for y in range(1990, 2025):
        w = true_week([y], (6, 1), 92, False)[0]; s = (datetime.date(y, 6, 1) - datetime.date(y, 1, 1)).days; x = X[y - Y0][:, s:s + 92] >= 0; h = N[y - Y0][:, s:s + 92]
        for j in range(len(x)):
            if x[j].sum() >= 80: K[y - Y0, j] = h[j][x[j]].mean() >= 20 and abs(h[j][x[j] & (w < 5)].mean() - h[j][x[j] & (w > 4)].mean()) <= 1
    return K
if what == "final":
    """the rule for the lock: all 23 summers, station rule, guard on the two blocks"""
    K = keep(); ys = T1 + T2; print("stations kept, each summer 1990-1997:", *K[:8].sum(1), "| 1998-2009:", *K[8:20].sum(1), "| 2010-2024:", *K[20:].sum(1))
    p = rel(share(PR, part=K)); l = (true_week(PR, (6, 1), 92) - 1) % 7; print("printed years with the station rule: R %.3f" % R(p, l, 7))
    a = rel(share(ys, part=K)); old = np.array(ys) < 1998; d = np.arange(92)[None]; yy = np.array(ys); n = 3000
    sd = {}
    for m, g in (("all", old | True), ("1990-1997", old), ("2010-2024", ~old)): e = [false(a[g], P).std() for P in (6, 8)]; sd[m] = (e[0] * e[1]) ** .5; print("sd", m, "6: %.4f 8: %.4f middle %.4f" % (*e, sd[m]))
    b6 = {P: np.quantile(false(a, P), .95) for P in (6, 8)}; print("95 of 100 under: R %.3f (6), %.3f (8)" % (np.exp(b6[6]), np.exp(b6[8])))
    def words(f, late=.25, pm=1., yr=None, P=6):
        c = np.zeros(3); c0 = np.zeros(3)
        for _ in range(n):
            l = (d + rng.integers(0, P, (len(a), 1))) % P; k = (P + 1) // 2; w = 1 + pm * (np.where(l < 3, f, np.where((l - k) % P < 3, 1., f ** .5)) - 1); L = int(late); r = late - L; w = np.roll(w, L, 1); w = (1 - r) * w + r * np.roll(w, 1, 1)
            if yr is not None: w = np.where(yr[:, None], w, 1.)
            x = a * w; t = R(x, l, P); o, q = R(x[old], l[old], P), R(x[~old], l[~old], P); s = t >= 1.06; no = t < 1.03; c0 += [s, not s and not no, no]; no = no and o < 1.10 and q < 1.06; c += [s, not s and not no, no]
        return c / n, c0 / n
    print("SEEN AGAIN R >= 1.06; NOT SEEN R < 1.03 and 1990-1997 under 1.10 and 2010-2024 under 1.06; else CANNOT TELL\nworld | week of 6: seen, cannot tell, not seen | week of 8 | not seen without the guard, 6 and 8")
    for t, kw in [("%.2f" % f, dict(f=f)) for f in (1., 1.03, 1.06, 1.09, 1.13, 1.18)] + [("1.13 only 1990-1997", dict(f=1.13, yr=old)), ("1.13 only 2010-2024", dict(f=1.13, yr=~old)), ("1.13 after noon only", dict(f=1.13, pm=.77)), ("1.13 a full day later", dict(f=1.13, late=1.25)), ("1.07 (printed area, passive eye)", dict(f=1.07))]:
        u = [words(P=P, **kw) for P in (6, 8)]; print("%-34s" % t, *["| %.2f %.2f %.2f" % tuple(x[0]) for x in u], "| %.2f %.2f" % (u[0][1][2], u[1][1][2]))
