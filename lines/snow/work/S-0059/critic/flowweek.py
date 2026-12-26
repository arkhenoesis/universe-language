"""Point 3: the weekly wave after 2007 from FLOW ALONE; which years; wave time between gauges against flow; false weeks; season; steady weekends. Arg: data folder."""
import sys, numpy as np, datetime as dt, mine as m
D = sys.argv[1]; F = m.flow(D); G = {0: "09380000", 88: "09402500", 226: "09404200"}
y = {k: m.week(m.lg(F[s])) for k, s in G.items()}
dates = [dt.date.fromordinal(m.O+i) for i in range(m.N)]; yr = np.array([d.year + (d.month > 9) for d in dates]); mo = np.array([d.month for d in dates])
t = np.arange(m.N); dow = t % 7
print("water year: mean flow at mile 88 | weekly wave of flow at 0, 88, 226 with (errors) | low day of the week at mile 0 (0 = Monday) | wave time 0-88, 88-226, days")
for a in range(1990, 2027):
    r = yr == a; o = [f"{a} {np.nanmean(F[G[88]][r]):6.0f} |"]
    z = {}
    for k in G:
        x = np.where(r, y[k], np.nan); h = m.harm(x, x); g, e, A, sa, *_ = m.gap(*h[:3], B=400); z[k] = h; o.append(f"{A:.3f} ({A/sa:4.1f})")
    x = np.where(r, y[0], np.nan); low = -np.angle(-np.nansum(x*np.exp(-2j*np.pi*t/7)))*7/2/np.pi % 7; o.append(f"| {low:.1f} |")
    for i, j in ((0, 88), (88, 226)):
        h = m.harm(np.where(r, y[i], np.nan), np.where(r, y[j], np.nan)); g, e, *_ = m.gap(*h[:3], sign=1, B=400); o.append(f"{g:5.2f} +- {e:.2f}")
    print(*o)
print("\nby months, 2008-2026, mile 88; and 2018-2026 May-Aug beside the rest; false weeks; wave time by flow")
P = yr >= 2008
def show(nm, r, P=7):
    L = {5: 30, 6: 30, 7: 28, 8: 32, 9: 36}[P]; o = []
    for k in G:
        q = m.week(m.lg(F[G[k]]), P); x = np.where(r, q, np.nan); h = m.harm(x, x, P, L); g, e, A, sa, *_ = m.gap(*h[:3], P, B=400); o.append(f"{A:.4f} ({A/sa:4.1f}) n {len(h[2])}")
    print(f"{nm:28s}", " | ".join(o))
for w in range(12): show(f"month {w+1}", P & (mo == w+1))
s = np.isin(mo, (5, 6, 7, 8))
show("May-Aug 2008-17", s & (yr >= 2008) & (yr < 2018)); show("May-Aug 2018-26", s & (yr >= 2018)); show("rest 2018-26", ~s & (yr >= 2018))
for q in (5, 6, 7, 8, 9): show(f"week of {q}, 2008-26", P, q)
sm = np.convolve(np.nan_to_num(F[G[88]]), np.ones(29)/29, "same")
for lo, hi in ((5000, 9000), (9000, 11000), (11000, 13500), (13500, 17000), (17000, 26000)):
    r = (sm >= lo) & (sm < hi); o = []
    for i, j in ((0, 88), (88, 226)):
        h = m.harm(np.where(r, y[i], np.nan), np.where(r, y[j], np.nan), least=.5); g, e, *_ = m.gap(*h[:3], sign=1, B=400); o.append(f"{g:5.2f} +- {e:.2f} (n {len(h[2])})")
    print(f"flow {lo}-{hi}, all years: wave time 0-88 {o[0]}; 88-226 {o[1]}")
    for d in (4, 14):                        # all changes, not only the week: lag of best fit from cross phase in band 4-14 days
        pass
print("\nshape of the week at mile 0 (mean by weekday, percent), 2008-17 May-Aug, 2018-26 May-Aug, rest 2008-26")
for r in (s & P & (yr < 2018), s & (yr >= 2018), ~s & P): print(" ".join(f"{100*np.nanmean(y[0][r & (dow == d)]):6.1f}" for d in range(7)))
