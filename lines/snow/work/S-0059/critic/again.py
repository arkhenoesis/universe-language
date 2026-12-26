"""Point 1: do the practice numbers come back? Arg: data folder."""
import sys, numpy as np, mine as m
D = sys.argv[1]; F = m.flow(D)
S = [("09380000", 0), ("09383100", 61), ("09402500", 88), ("09404200", 226)]
x = np.full(m.N, np.nan)
for l in open(f"{D}/canyon/09383100.00060"):
    p = l.split()
    if len(p) == 2 and 0 <= m.day(p[0]) < m.N: x[m.day(p[0])] = float(p[1])
F["09383100"] = x
print("gauge, blocks, week: n blocks | flow wave (errors) | salt wave (errors) | gap +- error")
for s, mi in S:
    q0, c0 = m.lg(F[s][:m.SHUT]), m.lg(m.salt(D, s)[:m.SHUT])
    for L in (28, 56, 112):
        for P in (7,):
            g, e, a, sa, c, sc = m.gap(*(r := m.harm(m.week(q0, P), m.week(c0, P), P, L))[:3], P)
            print(f"mile {mi:3d} {L:3d} d  week {P}: n {len(r[2]):3d} | {a:.4f} ({a/sa:4.1f}) | {c:.4f} ({c/sc:4.1f}) | {g:5.2f} +- {e:.2f}")
    # false weeks, not whole days either
    out = []
    for P in (5, 6, 8, 9, 10):
        L = {5: 30, 6: 30, 8: 32, 9: 36, 10: 30}[P]
        g, e, a, sa, c, sc = m.gap(*m.harm(m.week(q0, P), m.week(c0, P), P, L)[:3], P); out.append(f"{P}: q {a:.4f} ({a/sa:.1f}) c {c:.4f} ({c/sc:.1f})")
    print("    false weeks", "; ".join(out))
# mile 88: spells
s = "09402500"; q, c = m.week(m.lg(F[s])), m.week(m.lg(m.salt(D, s)))
for a, b in ((1986, 1991), (1991, 1996), (1996, 2000), (2000, 2004)):
    i, j = m.day(f"{a}-10-01"), m.day(f"{b}-09-30"); g, e, A, sa, C, sc = m.gap(*(r := m.harm(q[i:j], c[i:j]))[:3]); print(f"mile 88 {a}-{b}: n {len(r[2])} gap {g:.2f} +- {e:.2f}  flow {A:.3f} salt {C:.4f} ({C/sc:.1f})  mean flow {np.nanmean(F[s][i:j]):.0f}")
s = "09404200"; q, c = m.week(m.lg(F[s])), m.week(m.lg(m.salt(D, s)))
for a, b in ((1989, 1996), (1996, 2002), (2002, 2007)):
    i, j = m.day(f"{a}-10-01"), m.day(f"{b}-09-30"); r = m.harm(q[i:j], c[i:j]); g, e, A, sa, C, sc = m.gap(*r[:3]); ok = np.isfinite(q[i:j]+c[i:j]); print(f"mile 226 {a}-{b}: n {len(r[2])} days {ok.sum()} gap {g:.2f} +- {e:.2f}  flow {A:.3f} salt {C:.4f} ({C/sc if sc else 0:.1f}) mean flow {np.nanmean(F[s][i:j][ok]) if ok.any() else np.nan:.0f}")
