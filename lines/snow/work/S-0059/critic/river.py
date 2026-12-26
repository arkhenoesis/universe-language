"""Points 2 and 3: the computer river, driven by the real flow and real salt at Lees Ferry. Arg: data folder.
Speeds: wave times 0-88 and 88-226 as measured from flow; water 52.6 miles a day at 15,000 cfs (printed dye, 1991: 0.98 m/s), growing with flow as pools + channel."""
import sys, ctypes, warnings; warnings.filterwarnings("ignore"); import numpy as np, mine as m
from numpy.ctypeslib import ndpointer as nd
D = sys.argv[1]; L = ctypes.CDLL(f"{D}/critic/river.so").run; d1 = nd(float, flags="C"); i1 = nd(np.int32, flags="C"); f = ctypes.c_double
L.argtypes = [ctypes.c_int, d1, d1, f, d1, d1, f, f, d1, d1, f, f, f, ctypes.c_int, i1, d1, d1]; L.restype = None
F = m.flow(D); X = np.arange(241)
def fill(x): i = np.arange(len(x)); k = np.isfinite(x); return np.interp(i, i[k], x[k])
Q0 = fill(F["09380000"])/1000; C0 = fill(m.salt(D, "09380000")); T = fill(np.maximum(F["09402000"], 0))/1000   # floods at Cameron, above the springs
b, U15 = .84, 52.6; cw = np.where(X < 88, 92., 132.)*1.02             # wave speed at 12,500 cfs
def channel(equal=True, u15=U15):
    a = 1/(b*12.5**(b-1)*cw); full = 15/u15
    A0 = full - a*15**b if equal else None
    if not equal: k = 15/u15*241/(a*15**b/(a.mean()*15**b)*np.ones(241)).sum(); A0 = a/a.mean()*k - a*15**b
    return np.maximum(A0, .005), a
ST = [61, 87, 166, 226]
def sim(per, src, mark=True, daily=.2, K=8., flood=False, equal=True, u15=U15, sh=0., kex=0.):
    """src: {mile: rise in uS at 12,000 cfs}; K in miles^2 a day (8 = 240 m2/s)"""
    i, j = m.day(per[0]), m.day(per[1])+1; n = j-i; A0, a = channel(equal, u15); inp = np.zeros(241)
    for x, r in src.items(): inp[x] += r*12
    q = Q0[i:j].copy(); c = C0[i:j].copy() if mark else np.full(n, 750.); oq, oc = np.zeros((n, 4)), np.zeros((n, 4))
    L(n, q, c, daily, A0, a, b, K, inp, T[i:j].copy() if flood else np.zeros(n), 500., sh, kex, 4, np.array(ST, np.int32), oq, oc)
    return oq, oc, i
def gaps(oq, oc, ok=None):
    o = []
    for k in range(4):
        q, c = m.week(m.lg(oq[:, k])), m.week(m.lg(oc[:, k])); q[:14] = np.nan
        if ok is not None: q = np.where(ok, q, np.nan)
        o.append(m.gap(*m.harm(q, c)[:3], B=300))
    return o
def line(g, mi=(87, 166, 226), se=(.08, .11, .11)):
    w = 1/np.array(se)**2; mi = np.array(mi, float); xm = (w*mi).sum()/w.sum(); gm = (w*g).sum()/w.sum(); s = (w*(mi-xm)*(g-gm)).sum()/(w*(mi-xm)**2).sum(); return xm-gm/s, s
SPR = {61: 78}
WORLDS = [("springs only, no dam's mark", dict(src=SPR, mark=False)), ("springs + dam's real mark", dict(src=SPR)),
 ("springs + mark, no daily wave", dict(src=SPR, daily=0)), ("springs + 6 above + 25 spread below", dict(src={61: 78, **{x: .1 for x in range(1, 61)}, **{x: 25/138 for x in range(88, 226)}})),
 ("same, with floods of side river", dict(src={61: 78, **{x: .1 for x in range(1, 61)}, **{x: 25/138 for x in range(88, 226)}}, flood=True)),
 ("two thirds spread over all 226 miles", dict(src={x: 69/225 + (34 if x == 61 else 0) for x in range(1, 226)})),
 ("all spread evenly over 226 miles", dict(src={x: 103/225 for x in range(1, 226)})),
 ("all at the dam (mile 1)", dict(src={1: 78})), ("all at the dam, no other mark", dict(src={1: 78}, mark=False)), ("half springs, half dam", dict(src={1: 39, 61: 39})),
 ("springs, banks hold salt (30 %, 1 day)", dict(src=SPR, sh=.3, kex=.3)), ("springs, water speed by reach like wave", dict(src=SPR, equal=False)),
 ("springs, water 10 % slower", dict(src=SPR, u15=.9*U15)), ("springs, water 10 % faster", dict(src=SPR, u15=1.1*U15)), ("springs, much spreading (x4)", dict(src=SPR, K=32.))]
def one(a):
    per, nm, k = a; oq, oc, i = sim(per, **k); g = gaps(oq, oc); x0, s = line(np.array([z[0] for z in g[1:]]))
    return f"{nm:42s}|" + "  ".join(f"{z[0]:5.2f} ({z[4]:.4f})" for z in g) + f"| {x0:5.0f} {s:.4f}"
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as p:
        for per in (("1996-10-01", "2003-03-30"), ("2011-10-01", "2022-09-30")):
            print(per, "\nworld | gap (salt wave) at miles 61, 87, 166, 226 | straight line: x0, slope", flush=True)
            for o in p.imap(one, [(per, nm, k) for nm, k in WORLDS]): print(o, flush=True)
    per = ("2011-10-01", "2022-09-30"); oq, oc, i = sim(per, SPR); y = [m.week(m.lg(oq[:, k])) for k in range(4)]; y0 = m.week(m.lg(Q0[i:i+len(oq)]))
    print("wave time 0-87, 87-226 on the computer: %.2f %.2f (real 0.95, 1.03)" % (m.gap(*m.harm(y0, y[1])[:3], sign=1)[0], m.gap(*m.harm(y[1], y[3])[:3], sign=1)[0]))
