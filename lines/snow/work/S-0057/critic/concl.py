"""Critic, conclusion of S-0057: own count, shares no code with worker or lead. usage: python3 -I concl.py CACHE.npz base|field|variants|six|power"""
import sys, site; sys.path.append(site.getusersitepackages())
import numpy as np
C, WHAT = sys.argv[1:3]; L = np.log; z = np.load(C); Y, A, LI = z["y"], z["a"], z["listed"]; FZ = np.load(C.replace(".npz", "_f.npz"))
ALL = np.arange(1975, 2025); SIX = np.arange(2001, 2007); NEW = np.array([y for y in ALL if y not in SIX]); rng = np.random.default_rng(5705)
def drop(x, y): return np.delete(x, 59, 0) if y % 4 == 0 else x
def field(y, hours=1, lag=0, how="paper", lim=.3):
    """+1 toward, -1 away, 0 neither, 9 unknown; lag k: field of k days BEFORE"""
    def day(v):
        phi, bx, by = v[..., 0], v[..., 1], v[..., 2]; k = (bx < 999) & (by < 999)
        f = np.where(k, 1. * ((bx > 0) & (by < 0)) - 1. * ((bx < 0) & (by > 0)), 0); n = k.sum(1); m = f.sum(1) / np.maximum(n, 1)
        return np.where(n < hours, 9, np.where(m > lim, 1, np.where(m < -lim, -1, 0)))
    d = day(FZ[str(y)])
    if lag:
        p = day(FZ[str(y - 1)]) if str(y - 1) in FZ else np.full(400, 9); q = day(FZ[str(y + 1)]) if str(y + 1) in FZ else np.full(400, 9)
        full = np.concatenate([p, d, q]); d = full[len(p) - lag:len(p) - lag + len(d)]
    return drop(d, y)
def shares(ys, listed=True, need=1, other=0., nobs=0, halves=False, cap=None, any_=False):
    out, n = [], []
    for y in ys:
        k = (Y == y) & (LI if listed else True); a = A[k]; th = a[:, 0]; ok = ((th >= 0).mean(1) >= .9) & ((th == 1).sum(1) >= need)
        if other: ok &= ((a[:, 1] == 1).sum(1) / np.maximum((a[:, 1] >= 0).sum(1), 1) >= other)
        if nobs: ok &= np.median(np.where(a[:, 2] < 0, 0, a[:, 2]), 1) >= nobs
        if halves: ok &= ((th[:, 90:196] == 1).sum(1) >= 1) & ((th[:, 196:300] == 1).sum(1) >= 1)
        th = th[ok]; s = (th == 1).sum(0) / np.maximum((th >= 0).sum(0), 1)
        if any_: s = ((th == 1).sum(0) >= any_) * 1.
        if cap: s = np.minimum(s, cap)
        out.append(s); n.append(int(ok.sum()))
    return np.array(out), n
def season(T):
    m = T.mean(1, keepdims=True); c = (T / m).mean(0); e = np.concatenate([c[-13:], c, c[:13]]); return np.convolve(e, np.ones(27) / 27, "valid") * m
def tab(T, E, S): a, b = (S == 1) * 1., (S == -1) * 1.; return np.array([T @ a.T, E @ a.T, T @ b.T, E @ b.T])
def lr(q): return L(q[0] / q[1] / (q[2] / q[3]))
def der(n, m):
    out = []
    while len(out) < m:
        p = rng.permutation(n)
        if (p != np.arange(n)).all(): out.append(p)
    return np.array(out)
def judge(name, T, S, N=4000, E=None):
    E = season(T) if E is None else E; Q = tab(T, E, S); n = len(T); r = lr(np.trace(Q, axis1=1, axis2=2)); v = lr(Q[:, np.arange(n), der(n, N)].sum(2)); m, s = np.median(v), v.std()
    print("%-44s R %.3f | no link: middle %.3f sd %.4f, 95 of 100 %.2f to %.2f | %+.2f sd | fits true R %.2f to %.2f" % (name, np.exp(r), np.exp(m), s, *np.exp(np.quantile(v, [.025, .975])), (r - m) / s, *np.exp(r - np.quantile(v, [.975, .025])))); return r, v, Q
F = lambda ys, **k: np.array([field(y, **k) for y in ys])
if WHAT == "base":
    T, n = shares(NEW); S = F(NEW); print("stations a year", min(n), "to", max(n), "; days T A neither unknown", *[(S == k).sum() for k in (1, -1, 0, 9)])
    r, v, Q = judge("44 years, 183 stations", T, S); T6, _ = shares(SIX); judge("44 years, all UK stations", shares(NEW, False)[0], S)
    r6 = lr(np.trace(tab(T6, season(T6), F(SIX)), axis1=1, axis2=2)); print("2001-2006 R %.3f" % np.exp(r6)); d = np.array([Q[:, i, i] for i in range(44)])
    j = np.array([lr(np.delete(d, i, 0).sum(0)) for i in range(44)]); print("leave one year out: R %.3f to %.3f; sd of log %.4f" % (np.exp(j.min()), np.exp(j.max()), np.sqrt(43 / 44 * ((j - j.mean()) ** 2).sum())))
    b = np.array([lr(d[rng.integers(0, 44, 44)].sum(0)) for _ in range(10000)]); print("years drawn again: 95 of 100 %.3f to %.3f" % tuple(np.exp(np.quantile(b, [.025, .975])))); y = lr(d.T); print("mean of the 44 yearly logs %.3f +- %.3f" % (y.mean(), y.std(ddof=1) / 44 ** .5))
if WHAT == "field":
    print("share toward among T+A days: February-April, August-October (thunder not used)")
    for n, a, b in (("1975-1979", 1975, 1980), ("1981-1989", 1981, 1990), ("1991-1999", 1991, 2000), ("2001-2006", 2001, 2007), ("2007-2012", 2007, 2013), ("2015-2023", 2015, 2024)):
        S = F(range(a, b)); g = lambda s: (s == 1).sum() / ((s == 1) | (s == -1)).sum(); print("  %s  %.2f  %.2f" % (n, g(S[:, 31:120]), g(S[:, 212:304])))
    for y in (1976, 1985, 1986, 1995, 1996, 2008, 2018, 2019): S = field(y)[None]; print("  %d  %.2f  %.2f" % (y, g(S[:, 31:120]), g(S[:, 212:304])))
    k = tot = 0
    for y in ALL: v = FZ[str(y)].reshape(-1, 3); q = (v[:, 0] < 999) & (v[:, 1] < 999) & (v[:, 2] < 999); k += (abs((np.degrees(np.arctan2(v[q, 2], v[q, 1])) - v[q, 0] + 180) % 360 - 180) < 6).sum(); tot += q.sum()
    print("Bx, By columns agree with the angle column in %.4f of hours" % (k / tot))
    k = [np.mean(field(y)[:-1][(np.abs(field(y)[:-1]) == 1) & (np.abs(field(y)[1:]) == 1)] == field(y)[1:][(np.abs(field(y)[:-1]) == 1) & (np.abs(field(y)[1:]) == 1)]) for y in NEW]; print("next day has the same direction: %.3f" % np.mean(k))
if WHAT == "variants":
    T, _ = shares(NEW); S = F(NEW)
    for l in (-1, 1, 2, 3): judge("field %+d days before thunder" % l, T, F(NEW, lag=l))
    for h in (6, 12, 20): judge("at least %d known hours" % h, T, F(NEW, hours=h))
    judge("field days beyond 0.6", T, F(NEW, lim=.6)); full = np.array([(field(y) == 9).mean() < .02 for y in NEW]); judge("only the %d years without gaps" % full.sum(), T[full], S[full]); judge("only the %d years with gaps" % (~full).sum(), T[~full], S[~full])
    for n, k in (("stations with 3 thunder days", dict(need=3)), ("stations with 5 thunder days", dict(need=5)), ("thunder logged in both halves of summer", dict(halves=True)), ("other weather logged on 40 % of days", dict(other=.4)), ("20 or more reports a day", dict(nobs=20)), ("share of a day capped at 0.10", dict(cap=.10)), ("days with thunder at 1 station", dict(any_=1)), ("days with thunder at 3 stations", dict(any_=3))):
        t, m = shares(NEW, **k); g = np.array(m) >= 10; judge("%s (%d-%d; %d y)" % (n, min(m), max(m), g.sum()), t[g], S[g])
        t6, _ = shares(SIX, **k); print("      the six years: %.3f" % np.exp(lr(np.trace(tab(t6, season(t6), F(SIX)), axis1=1, axis2=2))))
def spread6():
    """six thunder years beside 6 different field years drawn from all 50, none its own"""
    T, _ = shares(SIX); E = season(T); Q = tab(T, E, F(ALL)); own = SIX - 1975; r = lr(Q[:, np.arange(6), own].sum(1)); P = np.array([p for p in (rng.permutation(50)[:6] for _ in range(20000)) if (p != own).all()]); return T, E, r, lr(Q[:, np.arange(6)[None], P].sum(2))
if WHAT == "six":
    T, E, r, v = spread6(); print("2001-2006: R %.3f; field of other years: middle %.3f, sd %.3f" % (np.exp(r), np.exp(np.median(v)), v.std()))
    for x in (r, L(1.29), L(1.37)): print("  as high as %.3f: one side %.4f, either way %.4f" % (np.exp(x), (v >= x).mean(), (abs(v - np.median(v)) >= x - np.median(v)).mean()))
    S = F(SIX); a = np.abs(S) == 1; t, e, s = T[a], E[a], S[a]; d = []
    for _ in range(20000): q = rng.permutation(s) == 1; d.append(lr([t[q].sum(), e[q].sum(), t[~q].sum(), e[~q].sum()]))
    d = np.array(d); print("single days shuffled, season out: sd %.3f" % d.std())
    for x in (r, L(1.37)): print("  as high as %.3f: one side %.4f, either way %.4f" % (np.exp(x), (d >= x).mean(), (abs(d) >= x).mean()))
    u = T[a] / E[a]; w = np.array([(lambda q: u[q].mean() - u[~q].mean())(rng.permutation(s) == 1) for _ in range(20000)]); o = u[s == 1].mean() - u[s == -1].mean(); print("  difference of means of thunder over expected %.3f, chance one side %.4f" % (o, (w >= o).mean()))
    T44, _ = shares(NEW); r44, v44, _ = judge("44 years", T44, F(NEW)); m6, m44 = np.median(v), np.median(v44); a, b = r - m6, r44 - m44; s6, s44 = v.std(), v44.std()
    print("difference six - 44: ratio %.3f, %.2f sd" % (np.exp(a - b), (a - b) / np.hypot(s6, s44))); dd = rng.choice(v, 40000) - rng.choice(v44, 40000); print("  chance of a difference this large with one true value: one side %.3f, either way %.3f" % ((dd >= r - r44).mean(), (abs(dd - np.median(dd)) >= abs(r - r44 - np.median(dd))).mean()))
    w6, w44 = s6 ** -2, s44 ** -2; best = (a * w6 + b * w44) / (w6 + w44); se = (w6 + w44) ** -.5; print("best single value %.3f, 95 of 100: %.3f to %.3f" % (np.exp(best), np.exp(best - 1.96 * se), np.exp(best + 1.96 * se)))
    for f in (1., 1.03, 1.05, 1.08, 1.10, 1.15, 1.23, 1.37): print("  truth %.2f: six years as high %.3f; 44 years as low %.4f; both, squares %.2f" % (f, (v + L(f) >= r).mean(), (v44 + L(f) <= r44).mean(), ((a - L(f)) / s6) ** 2 + ((b - L(f)) / s44) ** 2))
if WHAT == "power":
    T, _ = shares(NEW); S = F(NEW); n = 44; P = der(n, 1500); N = 400; E0 = season(T); h = T / E0; big = h > np.quantile(h, .95); summer = np.zeros(365, bool); summer[151:243] = True; Lg = {k: F(NEW, lag=k) for k in (1, 2)}
    print("share of thunder on the 5 percent biggest days: %.2f; June to August: %.2f" % (T[big].sum() / T.sum(), T[:, summer].sum() / T.sum()))
    def world(kind, f, p):
        s = S[p]; t = T.copy()
        if kind == "whole A days taken out": t[(s == -1) & (rng.random(t.shape) > 1 / f)] = 0
        if kind == "each A day weakened": t = np.where(s == -1, t / f, t)
        if kind == "same, field of the day before": t = np.where(Lg[1][p] == -1, t / f, t)
        if kind == "same, field two days before": t = np.where(Lg[2][p] == -1, t / f, t)
        if kind == "strength differs by year (sd 0.3)": g = f * np.exp(rng.normal(0, .3, (n, 1))); t = np.where(s == -1, t / g, t)
        if kind == "June to August only, size f there": t = np.where((s == -1) & summer, t / f, t)
        if kind in ("biggest 5 % of days only, whole ratio f", "June to August only, whole ratio f"):
            m = big if kind[0] == "b" else np.broadcast_to(summer, big.shape); a = s == -1; tot, part = t[a].sum(), t[a & m].sum(); keep = max(0., 1 - (tot - tot / f) / part)
            if kind[0] == "b": t[a & m & (rng.random(t.shape) > keep)] = 0
            else: t = np.where(a & m, t * keep, t)
        return t, s
    for kind in ("whole A days taken out", "each A day weakened", "same, field of the day before", "same, field two days before", "strength differs by year (sd 0.3)", "biggest 5 % of days only, whole ratio f", "June to August only, whole ratio f", "June to August only, size f there"):
        for f in (1.10, 1.15, 1.23, 1.37):
            R, B = [], []
            for j in range(N):
                t, s = world(kind, f, P[j]); q = tab(t, season(t), S); v = lr(q[:, np.arange(n), P[-600:]].sum(2)); r = lr(q[:, np.arange(n), P[j]].sum(1)); R.append(r); B.append(r > np.quantile(v, .95))
            R = np.array(R); print("%-42s f %.2f | middle R %.3f | above border %.2f | seen again %.2f | R as low as 0.996: %.3f" % (kind, f, np.exp(np.median(R)), np.mean(B), np.mean(np.array(B) & (R >= L(1.15))), (R <= L(.996)).mean()), flush=True)
