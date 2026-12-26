"""How large is the season's own ratio (no link)? Thunder's season (27-day smooth mean of thunder of 2001-2006 only) under the field of each year.
usage: python3 -I season.py CRITIC MATERIAL"""
import sys; sys.path.insert(0, sys.argv[1])
from base import *
z = load(sys.argv[2])
def smooth(x, w=27):
    k = w // 2; e = np.concatenate([x[-k:], x, x[:k]]); return np.convolve(e, np.ones(w) / w, "valid")
ty = sorted(int(k[3:]) for k in z if k.startswith("thr"))
A = {y: rate(z[f"thr{y}"])[0][:365] for y in ty}; clim = lambda ys, w=27: smooth(np.mean([A[y] / A[y].mean() for y in ys], 0), w)
six = clim(range(2001, 2007)); allc = clim(ty)
print("season alone (raw ratio T/A expected without any link), by year of the field:")
q = {y: (lambda s: six[s == 1].mean() / six[s == -1].mean())(sect(z, y, "daily")[:365]) for y in range(1971, 2026)}
for a in range(1971, 2026, 11): print(" ", a, [round(q[y], 2) for y in range(a, min(a + 11, 2026))])
for n, ys in (("1971-1979 +", range(1971, 1980)), ("1981-1989 -", range(1981, 1990)), ("1991-1999 +", range(1991, 2000)), ("2001-2006 -", range(2001, 2007)), ("2007-2012 -", range(2007, 2013)), ("2015-2023 +", range(2015, 2024))):
    s = np.concatenate([sect(z, y, "daily")[:365] for y in ys]); c = np.tile(six, len(ys)); print("  %s %.3f" % (n, c[s == 1].mean() / c[s == -1].mean()))
Y = range(2001, 2007); T = np.concatenate([A[y] for y in Y]); S = np.concatenate([sect(z, y)[:365] for y in Y]); yr = np.repeat(np.arange(6), 365)
def R(T, S, E): return (T[S == 1].sum() / E[S == 1].sum()) / (T[S == -1].sum() / E[S == -1].sum())
print("2001-2006, paper's rule: raw %.3f" % R(T, S, np.ones_like(T)))
for n, c, w in (("season of the six years, 27 days", six, 0), ("season of all 14 years, 27 days", allc, 0), ("all 14, 61 days", clim(ty, 61), 0)):
    print("  divided by %s: %.3f; and by the year's own level: %.3f" % (n, R(T, S, np.tile(c, 6)), R(T, S, np.concatenate([c * A[y].mean() for y in Y]))))
E = np.concatenate([allc * A[y].mean() for y in Y])
for rule in ("strict", "loose", "daily", "daily45"): print("   rule %s: %.3f" % (rule, R(T, np.concatenate([sect(z, y, rule)[:365] for y in Y]), E)))
print("by year:", [round(R(T[yr == k], S[yr == k], E[yr == k]), 2) for k in range(6)], " leaving one year out:", [round(R(T[yr != k], S[yr != k], E[yr != k]), 2) for k in range(6)])
b = np.array([R(T, np.roll(S, k), E) for k in range(30, 2160)]); r = R(T, S, E); print("season divided, field moved: sd of log %.3f, one side %.4f, two sides %.4f" % (np.log(b).std(), (b >= r).mean(), (abs(np.log(b)) >= np.log(r)).mean()))
