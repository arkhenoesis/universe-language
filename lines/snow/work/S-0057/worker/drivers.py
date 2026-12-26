"""Which days carry the printed link? Paper's years only. Also: the paper's kind of chance (gaps between quakes shuffled)
against real noise (the real list moved along the calendar). usage: as sohoquake.py"""
import sys, io, contextlib
sys.path.insert(0, sys.argv[1])
with contextlib.redirect_stdout(io.StringIO()):
    from sohoquake import *
def day(i): return datetime.date.fromordinal(D0 + int(i)).isoformat()
x = q[:P]; ok = np.isfinite(x); k = perday(E); kl = perday(L); th = 15.5
cs = cond2(x, th); co = cond(n[:P], th)
print("days: SOHO", cs.sum(), " OMNI", co.sum(), " the same day in both", (cs & co).sum(), "; OMNI day within 1 day of SOHO day", (cs & (co | np.roll(co, 1) | np.roll(co, -1))).sum())
print("mean quakes per day: %.2f" % k[ok].mean())
i = np.flatnonzero(cs); i = i[np.argsort(-k[i])]
for j in i[:8]: print(f"  {day(j)}  quakes {k[j]:.0f}, without followers {kl[j]:.0f}, SOHO density before/on {x[j-1]:.1f}/{x[j]:.1f} ({h[j-1]:.0f}/{h[j]:.0f} hours), OMNI {n[j-1]:.1f}/{n[j]:.1f}")
print("R all: %.3f" % R(k, cs, ok))
for m in (1, 2, 3):
    o = ok.copy(); o[i[:m]] = False; print(f"without the {m} fullest day(s): {R(k, cs, o):.3f}")
g = np.diff(np.concatenate([[D0], E[:, 0]])); top = 0; N = 20000; real = R(k, cs, ok); vals = np.empty(N)
for a in range(N):
    t = D0 + np.cumsum(rng.permutation(g)); vals[a] = R(np.bincount(np.minimum(t.astype(int) - D0, P - 1), minlength=P).astype(float), cs, ok)
print("gaps shuffled (the paper's way): sd %.3f, %d of %d reach R" % (vals.std(), (vals >= real).sum(), N))
z = np.array([R(np.roll(k, a), cs, ok) for a in range(30, P - 30)])
print("list moved along the calendar: sd %.3f, %d of %d reach R" % (z.std(), (z >= real).sum(), len(z)))
