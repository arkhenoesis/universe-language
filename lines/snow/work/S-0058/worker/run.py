"""S-0058, the locked run. Rules: ../orchestrator/plan_locked.md and ../critic/plan_attack.md, parts 4 and 7.
usage: python3 -I run.py stations|check|false|main|second MATERIAL OUTFOLDER    (in this order; each step refuses to start before the one before it)
MADE EXACT HERE, before any weekday of thunder in a test year was formed:
  a station counts in a summer: >= 80 of 92 days, >= 5 thunder days, >= 20 hours a day on average, |hours Monday-Friday less Saturday-Sunday| <= 1
  a day's value = share of the counting stations with thunder; over the summer's mean; over the 27-day smooth of the mean summer of the years read together; mean 1 in each summer
  R = mean over all days Tuesday-Thursday / mean over all days Saturday-Monday. Both blocks together have one season; a block alone has its own
  false weeks: free start in each summer, 3 days in a row against 3 others (6: 0-2 and 3-5; 8: 0-2 and 4-6), 10000 of each; share as high, share as low
  spring: 1 March, 92 days; the stations that counted in the summer of the same year and have >= 80 days in spring; no least number of thunder days
  days moved one later: Wednesday-Friday against Sunday-Tuesday
  without 2020: that summer left out of the means; without 4 July: that day set to 1 (both as in the attack)
  western USA: only if files west of 100 W are on disk"""
import sys, os, site, datetime, hashlib
sys.path.append(site.getusersitepackages()); import numpy as np
what, M, OUT = sys.argv[1:4]; z = np.load(M + "/us.npz"); X, N, ST = z["X"], z["N"], z["st"]
PR, T1, T2 = list(range(1998, 2010)), list(range(1990, 1998)), list(range(2010, 2025)); TE = T1 + T2; ORDER = ["stations", "check", "false", "main", "second"]; NF = 10000
f = lambda s: f"{OUT}/run_{s}.txt"
assert all(os.path.exists(f(s)) for s in ORDER[:ORDER.index(what)]), "order"
if os.path.exists(f(what)): sys.exit("this step was already done; it is done once")
buf = []
def say(*a): t = " ".join(str(x) for x in a); buf.append(t); print(t)
def cut(y, m0): s = (datetime.date(y, m0, 1) - datetime.date(y, 1, 1)).days; return X[y - 1990][:, s:s + 92], N[y - 1990][:, s:s + 92]
def week(ys, m0): return np.array([[(datetime.date(y, m0, 1) + datetime.timedelta(d)).weekday() for d in range(92)] for y in ys])
def keep(y):
    x, h = cut(y, 6); w = week([y], 6)[0]; k = np.zeros(len(x), bool)
    for j in range(len(x)):
        g = x[j] >= 0
        if g.sum() >= 80 and (x[j] == 1).sum() >= 5: k[j] = h[j][g].mean() >= 20 and abs(h[j][g & (w < 5)].mean() - h[j][g & (w > 4)].mean()) <= 1
    return k
KEEP = {y: keep(y) for y in range(1990, 2025)}
MARK = hashlib.sha256("\n".join(f"{y} {s}" for y in KEEP for s in ST[KEEP[y]]).encode()).hexdigest()
def share(ys, m0=6):
    o = []
    for y in ys:
        x = cut(y, m0)[0]; k = KEEP[y] & ((x >= 0).sum(1) >= 80); x = x[k]; o.append((x == 1).sum(0) / (x >= 0).sum(0))
    return np.array(o)
def over(S):
    a = S / S.mean(1, keepdims=True); c = np.pad(a.mean(0), 13, mode="reflect"); a = a / np.convolve(c, np.ones(27) / 27, "valid"); return a / a.mean(1, keepdims=True)
def ratio(a, l, k): return a[l < 3].mean() / a[(l >= k) & (l < k + 3)].mean()
def R(a, w, late=0): return ratio(a, (w - 1 - late) % 7, 4)
def false(a, P, seed=5801):
    rng = np.random.default_rng(seed + P); d = np.arange(92)[None]; k = P // 2
    return np.array([np.log(ratio(a, (d + rng.integers(0, P, (len(a), 1))) % P, k)) for _ in range(NF)])
def line(name, a, r):
    v = {P: false(a, P) for P in (6, 8)}; s = {P: v[P].std() for P in v}
    say("%-22s R %.3f | sd of log R: 6 days %.4f, 8 days %.4f | log R over sd %.2f, %.2f | share of false weeks as high %.3f, %.3f; as low %.3f, %.3f" % (name, r, s[6], s[8], np.log(r) / s[6], np.log(r) / s[8], *[(v[P] >= np.log(r)).mean() for P in v], *[(v[P] <= np.log(r)).mean() for P in v]))
if what == "stations":
    say("stations that count, each summer (no weekday of thunder formed)")
    for n, ys in (("1990-1997", T1), ("1998-2009", PR), ("2010-2024", T2)): say(n, *[f"{y}:{KEEP[y].sum()}" for y in ys])
    m = min(KEEP[y].sum() for y in TE); say("fewest in a test summer:", m, "| at least 70:", "yes" if m >= 70 else "NO, STOP"); say("SHA-256 of the list 'year station':", MARK)
else: assert MARK in open(f("stations")).read(), "station list changed"; assert "yes" in open(f("stations")).read()
if what == "check":
    a = over(share(PR)); r = R(a, week(PR, 6)); say("1998-2009: R %.4f | wanted 1.130 within 0.01: %s" % (r, "yes" if abs(r - 1.130) <= .01 else "NO, STOP"))
if what not in ("stations", "check"): assert "yes" in open(f("check")).read(), "check failed"
if what == "false":
    for n, ys in (("both", TE), ("1990-1997", T1), ("2010-2024", T2)):
        a = over(share(ys)); v = [false(a, P) for P in (6, 8)]; say("%-10s sd of log R: false week of 6 days %.4f, of 8 days %.4f | 95 of 100 under R %.3f, %.3f" % (n, *[x.std() for x in v], *[np.exp(np.quantile(x, .95)) for x in v]))
if what == "main":
    A = {n: (over(share(ys)), week(ys, 6)) for n, ys in (("both", TE), ("1990-1997", T1), ("2010-2024", T2))}; r = {n: R(*A[n]) for n in A}
    for n in A: line(n, A[n][0], r[n])
    b, o, q = r["both"], r["1990-1997"], r["2010-2024"]; say("WORD BY THE FIXED BORDERS:", "seen again" if b >= 1.06 else "not seen again" if b < 1.03 and o < 1.10 and q < 1.06 else "cannot tell")
    say("\nthunder over expected, Monday to Sunday")
    for n, (a, w) in A.items(): say("%-10s" % n, *["%.3f" % a[w == d].mean() for d in range(7)])
    a, w = A["both"]; say("\nR of each summer (season of both blocks together), stations")
    for i, y in enumerate(TE): say(y, "%.2f" % R(a[i:i + 1], w[i:i + 1]), KEEP[y].sum())
    e = np.log([R(a[i:i + 1], w[i:i + 1]) for i in range(len(TE))]); say("summers over 1:", (e > 0).sum(), "of", len(e), "| sd of log R between summers %.3f, over root of 23: %.4f" % (e.std(ddof=1), e.std(ddof=1) / len(e) ** .5))
    k = np.array(TE) != 2020; b4 = a.copy(); b4[:, 33] = 1; say("without 2020: %.3f | with 4 July set to 1: %.3f" % (R(a[k], w[k]), R(b4, w)))
if what == "second":
    say("March to May, stations each spring:", *[int((KEEP[y] & ((cut(y, 3)[0] >= 0).sum(1) >= 80)).sum()) for y in TE])
    for n, ys in (("both", TE), ("1990-1997", T1), ("2010-2024", T2)): a = over(share(ys, 3)); line("spring " + n, a, R(a, week(ys, 3)))
    a = over(share(TE)); say(""); line("summer, a day later", a, R(a, week(TE, 6), 1)); say("western USA: not done, no files on disk")
open(f(what), "w").write("\n".join(buf) + "\n")
