"""S-0029: can ice with counted years judge the half-life of argon-39? INVENTED ice only.
No measured argon value is used. Model, for the air in sample i, t = counted age of the AIR:
  ln(activity / modern) = a - L*t + old air + noise,   L = ln2 / half-life.
Known only roughly: a (natural share of modern air), old air, count, age gap air/ice.
Weighted fit, straight line; errors are set from the counted age, never from the measured value."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "4")
import numpy as np
rng = np.random.default_rng(29)
LN2 = np.log(2); L268, L302 = LN2/268, LN2/302; LM = (L268+L302)/2
S268, S302 = L268*8/268, L302*10/302          # +-8 ; +-8 and +-6 together = 10
A0, SA = np.log(0.90), 0.07                   # start: 90 +- 7 percent of modern
AIR, MEM = 0.05, 400.                         # old air: +-5 percent, memory 400 years
COUNT, GAP = 0.02, 20.                        # count +-2 percent; age gap +-20 years
FLOOR = 0.01                                  # smallest error: 1 percent modern
def errs(t, r):
    p = np.exp(A0 - LM*t); return np.sqrt((r*p)**2 + FLOOR**2)/p
def cov(t, e, air=AIR):
    return (np.diag(e**2) + air**2*np.exp(-np.abs(t[:, None]-t)/MEM)
            + LM**2*(COUNT**2*np.outer(t, t) + GAP**2))
def fit(y, t, e, sa=SA, a0=A0, C=None):
    """y: worlds x samples. Returns L, its error (raised if points scatter too much)."""
    n = len(t); C = cov(t, e) if C is None else C
    X = np.vstack([np.ones(n), -t]).T
    W = np.linalg.inv(C); P = np.diag([1/sa**2, 0.])
    V = np.linalg.inv(X.T@W@X + P)
    b = (y@W@X + np.array([a0/sa**2, 0.]))@V
    # scatter is judged against the samples' own errors, about a free line
    w = 1/e**2; Vo = np.linalg.inv((X*w[:, None]).T@X)
    q = y - (y*w)@X@Vo@X.T
    k = np.sqrt(np.maximum(1, (q**2*w).sum(1)/max(n-2, 1)))
    return b[:, 1], np.sqrt(V[1, 1])*k
def verdict(L, s):
    z2, z3 = np.abs(L-L268)/np.hypot(s, S268), np.abs(L-L302)/np.hypot(s, S302)
    return np.where((z3 >= 2) & (z2 < 2), 268, np.where((z2 >= 2) & (z3 < 2), 302, 0))
def rule(y, t, e, C=None):
    """Whole rule: main analysis decides, free start must lie nearer to the same value."""
    L, s = fit(y, t, e, C=C); Lf, sf = fit(y, t, e, 5.); v = verdict(L, s)
    return np.where(v == np.where(Lf > LM, 268, 302), v, 0), L, s, sf
def world(t, e, T, N, rival=None):
    n = len(t); L = LN2/T
    K = np.linalg.cholesky(AIR**2*np.exp(-np.abs(t[:, None]-t)/MEM) + 1e-12*np.eye(n))
    a = rng.normal(A0, SA, (N, 1)); c = rng.normal(0, COUNT, (N, 1)); g = rng.normal(0, GAP, (N, 1))
    air = rng.normal(size=(N, n))@K.T
    tt = t*(1+c) + g
    if rival == "missed": tt = tt + 0.10*t
    if rival == "extra": tt = tt - 0.10*t
    if rival == "gap": tt = np.maximum(tt - 200, 0)
    if rival == "airlow": air = air - 0.17*t/1000
    if rival == "airhigh": air = air + 0.17*t/1000
    if rival == "start80": a = a - A0 + np.log(0.80)
    if rival == "start100": a = a - A0
    A = np.exp(a + air - L*tt)
    if rival == "leak": A = A + 0.03
    if rival == "site": A = A + 0.005
    p = np.exp(A0 - LM*t)
    A = np.maximum(A + rng.normal(size=A.shape)*e*p, 0.2*FLOOR)
    return np.log(A)
def shares(v, T):
    o = 570-T; return "%3.0f %3.0f %3.0f" % tuple(100*np.mean(v == x) for x in (T, o, 0))
N = 20000
print("Signal between 268 and 302 in ln(activity): 300 y %.3f, 500 y %.3f, 1000 y %.3f" % tuple(x*(L268-L302) for x in (300, 500, 1000)))
print("Start known as 90 +- 7 percent. Error in rate, in units of the gap between 268 and 302: 268 +-8: %.2f, 302 +-10: %.2f\n" % (S268/(L268-L302), S302/(L268-L302)))
print("A. The whole rule. Shares in percent: right / wrong / cannot tell. Errors in units of the gap 268-302")
print("samples ages       error | fit err | 268 true    | 302 true    | fit err with free start")
for lo, hi in ((100, 1000), (100, 500)):
    for n in (5, 8, 12, 20):
        for r in (.03, .07, .15):
            t = np.linspace(lo, hi, n); e = errs(t, r); keep = e <= .25; t, e = t[keep], e[keep]
            if len(t) < 5: print("%3d %4d-%4d  %3.0f%%  | fewer than 5 samples left" % (n, lo, hi, 100*r)); continue
            row = []
            for T in (268, 302):
                v, L, se, sf = rule(world(t, e, T, N), t, e); row.append(shares(v, T))
            g = L268-L302
            print("%3d %4d-%4d  %3.0f%%  | %.2f    | %s | %s | %.2f" % (n, lo, hi, 100*r, np.median(se)/g, *row, np.median(sf)/g))
print("\nB. What limits it? 12 samples, 100-1000 years, error 3 percent: one unknown switched off (fit and world)")
for name in ("all on", "start exact", "old air exact", "start and air exact", "all exact, only the two printed errors"):
    t = np.linspace(100, 1000, 12); e = errs(t, .03); t, e = t[e <= .25], e[e <= .25]
    old = (SA, AIR, COUNT, GAP)
    if "start" in name or name[:9] == "all exact": SA = 1e-4
    if "air" in name or name[:9] == "all exact": AIR = 1e-4
    if name[:9] == "all exact": COUNT, GAP = 1e-5, 1e-3
    row = []
    for T in (268, 302):
        L, s = fit(world(t, e, T, N), t, e, SA, C=cov(t, e, AIR)); row.append(shares(verdict(L, s), T))
    print("%-40s fit err %.2f | %s | %s" % (name, np.median(s)/(L268-L302), *row)); SA, AIR, COUNT, GAP = old
print("\nC. Rivals that the fit does not know. 8 samples, 100-1000 years, error 7 percent.")
print("half-life read (middle) if 268 true, if 302 true | right wrong none: 268 true; 302 true")
t = np.linspace(100, 1000, 8); e = errs(t, .07); t, e = t[e <= .25], e[e <= .25]
print("ages used after the error rule:", np.round(t).astype(int), " errors:", np.round(e, 2))
names = dict(none="no rival", missed="10% of the years missed in the count", extra="10% too many years counted",
  gap="age of ice taken for age of air, 200 y", airlow="old air lower, 17% per 1000 y", airhigh="old air higher, 17% per 1000 y",
  start80="start 80% of modern", start100="start 100% of modern", leak="modern air leaked in, 3%", site="made in the ice, 0.5% modern")
for k, nm in names.items():
    m, sh = [], []
    for T in (268, 302):
        v, L, s, _ = rule(world(t, e, T, N, k), t, e); m.append(LN2/np.median(L)); sh.append(shares(v, T))
    print("%-42s %4.0f %4.0f | %s | %s" % (nm, *m, *sh))
print("Test of the test, no rival: true value -> says 268, says 302, cannot tell")
for T in (230, 250, 285, 320, 350):
    v = rule(world(t, e, T, N), t, e)[0]; print("   %d -> %3.0f %3.0f %3.0f" % (T, *[100*np.mean(v == x) for x in (268, 302, 0)]))
print("\nD. The old way: start = 100 percent, old air like today, line through the start. Half-life read (middle),")
print("   and share of worlds that lie nearer to 268 than to 302. True start is 80, 90, 100 percent of modern.")
for f in (.8, .9, 1.):
    r = []
    for T in (268, 302):
        y = world(t, e, T, N) - A0 + np.log(f)
        L, s = fit(y, t, e, 1e-4, 0., np.diag(e**2)); r += [LN2/np.median(L), 100*np.mean(L > LM)]
    print("true start %3.0f%%: 268 true -> %4.0f, nearer 268 in %3.0f%% ; 302 true -> %4.0f, nearer 268 in %3.0f%%" % (100*f, *r))
print("\nE. Samples left out because they look too old in argon-268 terms ('leaked'): 302 true, no leak,")
print("   every sample more than 1 error above the 268 line (start 90%) is dropped. Middle half-life read:")
y = world(t, e, 302, 3000); res = []
for v in y:
    k = (v - (A0 - L268*t))/e < 1
    if k.sum() >= 3: res.append(fit(v[None, k], t[k], e[k])[0][0])
print("   %.0f with all, %.0f after dropping (%d of 3000 worlds keep 3 or more)" % (LN2/np.median(fit(y, t, e)[0]), LN2/np.median(res), len(res)))
print("\nF. Argon-39 made in the ice itself, upper sizes, share of modern activity")
mod = LN2/(268*365.25)                                    # decays per atom per day
atoms = 86400/mod                                         # atoms per kg argon at 1 decay/s per kg
print("   in argon, 1048 atoms/kg/day at sea level, for ever: %.1f%%; ten times that (high site) for 10 years: %.2f%%" % (100*1048/mod/atoms, 100*10480*3652/atoms))
