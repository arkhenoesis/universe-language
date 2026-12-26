"""Points 2-5: the computer river over all closed years, real flow, real salt at Lees Ferry, real floods; noise of one block from practice.
Two readings of x0: the straight line in mile (worker), and the crossing: salt clock = flow clock + gap is a straight line in mile (water of one speed),
and x0 is the mile where it meets the flow clock, which is measured from flow. Arg: folder [run]"""
import sys, os, pickle, warnings, numpy as np; warnings.filterwarnings("ignore")
import mine as m, river as r, noise
D = sys.argv[1]; X = range(241); OK = noise.away(300)
hf = np.nan_to_num(m.flow(D)["09380000"]) > 25000; h2 = hf.copy()
for k in range(1, 8): h2[k:] |= hf[:-k]
for k in range(1, 4): h2[:-k] |= hf[k:]
OK &= ~h2
def src(**p):
    a = np.zeros(241); a[61] += p.get("spring", 0); a[1] += p.get("dam", 0)
    a[1:61] += p.get("above", 0)/60; a[88:226] += p.get("below", 0)/138; a[1:226] += p.get("all", 0)/225; return {x: v for x, v in enumerate(a) if v}
B = dict(spring=90, above=6, below=20); f = dict(flood=True)
W = {"springs": (dict(src=src(**B), **f)), "springs, dam's mark twice": None, "springs, water 15 % slower": dict(src=src(**B), u15=.85*r.U15, **f), "springs, water 10 % faster": dict(src=src(**B), u15=1.1*r.U15, **f),
 "springs, upper reach slow": dict(src=src(**B), equal=False, **f), "springs, banks hold salt": dict(src=src(**B), sh=.3, kex=.3, **f), "springs, 60 more below": dict(src=src(spring=60, above=6, below=60), **f),
 "half dam, half springs": dict(src=src(spring=50, dam=50, below=20), **f), "even from mile 1 to 226": dict(src=src(all=116), **f), "half springs, half even": dict(src=src(spring=58, all=58), **f),
 "all at the dam": dict(src=src(dam=96, below=20), **f)}
def one(nm):
    k = W[nm]; oq, oc, i = r.sim(("2007-10-01", "2026-09-30"), **(k or W["springs"])); ok = OK[i:i+len(oq)]
    if k is None:                                # the dam's own mark twice as big
        c0 = r.C0.copy(); r.C0[:] = c0 + np.nan_to_num(m.week(c0)); oq, oc, i = r.sim(("2007-10-01", "2026-09-30"), **W["springs"]); r.C0[:] = c0
    y0 = m.week(m.lg(r.Q0[i:i+len(oq)])); t = np.arange(len(oq)); e = np.exp(-2j*np.pi*t/7); L = 28; n = len(t)//L; o = []
    for g in range(4):
        q, c = m.week(m.lg(oq[:, g])), m.week(m.lg(oc[:, g])); k = np.isfinite(q+c+y0) & ok; k[:14] = False
        s = lambda z: np.where(k, z, 0)[:n*L].reshape(n, L).sum(1)
        o.append((2*s(q*e), 2*s(c*e), s(1.*k), 2*s(y0*e), s(np.where(k, oq[:, g], 0))))
    return nm, np.array(o)                       # gauge, (q, c, days, q0, sum flow), block
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as p: R = dict(p.imap(one, W))
    pickle.dump(R, open(f"{D}/critic/worlds.pkl", "wb"))
    print("usable days", OK[m.SHUT:].mean().round(3), "blocks with 60 % of days", int((np.real(R["springs"][1, 2]) > 17).sum()), "high releases: days out", int(h2[m.SHUT:].sum()))
