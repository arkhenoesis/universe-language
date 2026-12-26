"""Truth against word. Storms shared inside basins. Args: folder, practice basins, test list, part (0..3)"""
from eng import *
from collections import Counter
def onset(w, L):
    """gaps that begin on a flood day or up to 3 days after one, against all other beginnings, each per day at risk"""
    f = w["F"]["month"]; e = f.copy()
    for j in (1, 2, 3): e[j:] |= f[:-j]
    risk = w["use"] & np.r_[False, w["use"][:-1] & ~L[:-1]]; b = risk & L; return (b & e).sum(), (risk & e).sum(), (b & ~e).sum(), (risk & ~e).sum()
def water(w, L):
    u = w["use"]; q = np.clip(w["q"][u], 0, None); l = L[u]; return q[l].sum() / q.sum(), l.mean()
part = int(sys.argv[4]); rng = np.random.default_rng(100 + part); P = prep(nmax=12); W = 80
def old(lo, hi): return "more" if lo > 1.25 else "little more" if lo > 1 else "less" if hi < 1 else "alike" if lo > .8 and hi < 1.25 else "cannot tell"
def new(lo, hi):
    if lo > 1.25: return "more"
    if lo > 1: return "little more" if hi <= 1.5 else "more, size open"
    if hi < .8: return "less"
    if hi < 1: return "little less"
    return "alike" if lo > .8 and hi < 1.25 else "cannot tell"
def flat(p): return lambda s: p
def mixed(p): return lambda s: 3 * p if hash_(s) % 3 == 0 else 0  # only a third of the stations has the link
def hash_(s): return int(s[-3:-1])
JOBS = [[("none", flat(0), "truth 1"), ("flood", flat(.0115), "truth 1.1"), ("flood", flat(.03), "truth 1.25")],
        [("flood", flat(.06), "truth 1.5"), ("flood", flat(.115), "truth 2"), ("flood", flat(.235), "truth 3")],
        [("less", flat(.4), "truth 0.66"), ("after", flat(.115), "gap begins the day after a flood spell, same share as world 2"), ("top1", flat(.115), "gap begins on the largest 1 % days, same share")],
        [("ceiling", flat(.115), "gap begins on muddiest 1 % days, same share"), ("season", flat(.115), "11 % of gaps begin 1-5 June or 1-5 December"), ("flood", mixed(.06), "a third of the stations only, same mean as 1.5")]][part]
for link, pf, name in JOBS:
    A, B, R, O, V, OW = Counter(), Counter(), [], [], [], Counter()
    for w in range(W):
        D = draw(P, rng, True); b = np.array([x[0] for x in D]); LM = [lostmask(P[s][k], link, pf(s), rng) for _, s, k in D]
        t = np.array([cnt(P[s][k], l) for (_, s, k), l in zip(D, LM)], float); r = pooled(t.sum(0)); R.append(r)
        t2 = np.array([onset(P[s][k], l) for (_, s, k), l in zip(D, LM)], float); O.append(pooled(t2.sum(0))); lo, hi = interval(t2, b, rng); OW["above 1" if lo > 1 else "below 1" if hi < 1 else "holds 1"] += 1
        v = np.array([water(P[s][k], l) for (_, s, k), l in zip(D, LM)]).sum(0); V.append(v[0] / v[1])
        A[old(*interval(t, np.arange(len(t)), rng))] += 1; B[new(*interval(t, b, rng))] += 1
    print(f"{name} | R mean {np.mean(R):.2f} sd {np.std(R):.3f} | water factor {np.mean(V):.2f} sd {np.std(V):.3f} | begin ratio {np.mean(O):.2f} sd {np.std(O):.3f} {dict(OW)} | worker's words, stations drawn {dict(A.most_common())} | new words, basins drawn {dict(B.most_common())}", flush=True)
