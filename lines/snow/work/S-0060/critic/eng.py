"""Engine for made-up worlds. SAFE RULE: the pattern of gaps is always moved by whole years, round a ring of years, against the flow before the two meet.
Links are then planted by hand. A row of counts per station: a = flood days lost, F = flood days, c = other days lost, O = other days."""
import sys; from load import *
from scipy.stats import rankdata
S0 = load(sys.argv[1]); BAS = {l.split()[0]: l.split()[2][:4] for l in open(sys.argv[2])}; TEST = [l.split()[2][:4] for l in open(sys.argv[3])]
DOY = np.array([d.timetuple().tm_yday for d in DATES]); YM = (YR - 1990) * 12 + CM
def top(v, use, grp, f=.05):
    o = np.zeros(N, bool); idx = np.flatnonzero(use & ~np.isnan(v))
    if len(idx) == 0: return o
    g = grp[idx]; order = np.lexsort((-v[idx], g)); g2 = g[order]; first = np.r_[True, g2[1:] != g2[:-1]]; st = np.flatnonzero(first); n = np.diff(np.r_[st, len(g2)])
    r = np.arange(len(g2)) - np.repeat(st, n); nn = np.repeat(n, n); o[idx[order]] = (nn >= 40) & (r < np.maximum(1, (f * nn).astype(int))); return o
IDX = {d: i for i, d in enumerate(DATES)}
def src(y0, L, k):
    """for every date: the same calendar day k years on, going round inside the years y0..y0+L-1 (never the same year)."""
    o = np.empty(N, int)
    for i, d in enumerate(DATES):
        y = y0 + (d.year - y0 + k) % L; o[i] = IDX[dt.date(y, d.month, min(d.day, 28) if d.month == 2 else d.day)]
    return o
SRC = {}
def prep(lim=30, drop_e=False, nmax=99):
    P = {}
    for s, x in S0.items():
        has = ~np.isnan(x["t"])
        if has.sum() < 1000: continue
        o, g = gaps(has, lim); g = np.array([z for z in g if z[1] <= lim]); q = x["q"].copy(); fy = [y for y in range(1990, 2026) if (~np.isnan(q[YR == y])).sum() > 350]
        ye = fy[-1]; y0 = next(y for y in fy if all(z in fy for z in range(y, ye + 1))); L = ye + 1 - y0
        if drop_e: q[np.array(["e" in c.lower() for c in x["qc"]])] = np.nan
        pr = np.r_[np.nan, q[:-1]]; rise = np.where(pr > 0, q / np.where(pr > 0, pr, 1), np.nan); t = x["t"]; top1 = has & (t >= np.nanpercentile(t, 99))
        for k in range(1, min(L, nmax + 1)):
            # a move that would give back the same year is cut (ok)
            if (y0, L, k) not in SRC: SRC[(y0, L, k)] = src(y0, L, k)
            m = SRC[(y0, L, k)]; ok = YR[m] != YR; q2 = np.where(ok, q[m], np.nan); r2 = np.where(ok, rise[m], np.nan); use = (o < 2) & ~np.isnan(q2); r2[~use] = np.nan
            F = {"month": top(q2, use, CM), "year": top(q2, use, CM * 0), "rise": top(r2, use, CM), "month1": top(q2, use, CM, .01)}
            P.setdefault(s, {})[k] = dict(use=use, g=g, F=F, fs={n: np.flatnonzero(f) for n, f in F.items()}, nf=np.flatnonzero(use & ~F["month"]), hot=np.flatnonzero(top1[m] & use), q=q2)
    return P
def paint(a, n):
    z = np.zeros(N + 1, int); a = np.asarray(a); np.add.at(z, a, 1); np.add.at(z, np.minimum(a + n, N), -1); return np.cumsum(z)[:N] > 0
def lostmask(w, link, p, rng):
    a, n = w["g"][:, 0].copy(), w["g"][:, 1]
    if link == "none" or p == 0: return paint(a, n)
    if link == "less":
        c = np.r_[0, np.cumsum(w["F"]["month"])]; hit = (c[a + n] - c[a]) > 0; m = hit & (rng.random(len(a)) < p); a[m] = rng.choice(w["nf"], m.sum()); return paint(a, n)
    m = rng.random(len(a)) < p
    if link == "flood": T = w["fs"]["month"]
    elif link == "after": f = w["F"]["month"]; T = np.flatnonzero(f & ~np.r_[f[1:], False]) + 1
    elif link == "top1": T = w["fs"]["month1"]
    elif link == "ceiling": T = w["hot"]
    elif link == "season": T = np.flatnonzero(w["use"] & (DOM <= 5) & np.isin(CM, (5, 11)))
    if len(T): a[m] = rng.choice(T, m.sum())
    return paint(a, n)
def cnt(w, L, d="month"):
    f = w["F"][d]; u = w["use"]; L = L & u; a = (f & L).sum(); return a, f.sum(), L.sum() - a, u.sum() - f.sum()
def pooled(t): return (t[..., 0] / t[..., 1]) / (t[..., 2] / t[..., 3])
def stR(t): return ((t[:, 0] + .5) / (t[:, 1] + 1)) / ((t[:, 2] + .5) / (t[:, 3] + 1))
def interval(t, bas, rng, n=400):
    u, ix = np.unique(bas, return_inverse=True); T = np.zeros((len(u), 4)); np.add.at(T, ix, t)
    return np.percentile(pooled(rng.multinomial(len(u), np.ones(len(u)) / len(u), n) @ T), [2.5, 97.5])
def draw(P, rng, shared=True, npr=False):
    """A made-up test: every basin of the test list takes one practice basin and ONE move in years (storms shared). shared=False: each station its own move."""
    pb = {}
    for s in P: pb.setdefault(BAS[s], []).append(s)
    out = []; keys = sorted(pb)
    for b in sorted(set(TEST)):
        n = TEST.count(b); src = pb[keys[rng.integers(len(keys))]]; k0 = None
        for i in range(n):
            s = src[rng.integers(len(src))] if shared else list(P)[rng.integers(len(P))]; ks = list(P[s])
            if shared:
                if k0 is None or k0 not in P[s] : k0 = ks[rng.integers(len(ks))]
                k = k0
            else: k = ks[rng.integers(len(ks))]
            out.append((b, s, k))
    return out
