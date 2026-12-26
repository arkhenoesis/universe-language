"""S-0060, attack on the conclusion: M by three rules on the real gaps, and the rules tried on known days that are hidden. Args: npz of concl_load.py
Rules: A straight line in log flow + season, on both sides (worker). B mean mud in 12 classes of flow (lead). C ten days with the nearest flow, same season (new).
A2, C2: as A, C, but the days that are there keep their own mud (what a user does)."""
import sys, numpy as np; from concl import *
from multiprocessing import Pool
WV = 2 * np.pi * np.arange(N) / 365.25; RAT = np.array([1, 1.02, 1.09, 1.26, 1.55])
def cls(v, use):                                           # class of a day in its month: 0 lowest half .. 4 top 1 %
    r = np.full(N, -1)
    for m in range(12): i = np.flatnonzero(use & (MON == m)); k = np.argsort(np.argsort(v[i])); r[i] = np.digitize((k + .5) / max(len(i), 1), [.5, .8, .95, .99])
    return r
def rules(q, t, know, L):
    """share of mud on L, by each rule; know: days with turbidity used to fit"""
    al = know | L; lq = np.log(q); A = np.c_[np.ones(N), lq, np.cos(WV), np.sin(WV)]; f = know & (t > 0); y = np.log(np.where(f, t, 1)); c = np.linalg.lstsq(A[f], y[f], rcond=None)[0]; m = np.zeros(N); m[al] = np.exp(np.minimum(A[al] @ c, y[f].max())) * q[al]
    sm = np.exp(y[f] - np.minimum(A[f] @ c, y[f].max())).mean(); a = m[L].sum() / m[al].sum(); real = (q * t)[know].sum(); a2 = (e := sm * m[L].sum()) / (e + real)
    ed = np.unique(np.quantile(q[know], [.1, .2, .3, .4, .5, .6, .7, .8, .9, .95, .99])); g = np.searchsorted(ed, q); b = np.zeros(N)
    for j in range(len(ed) + 1): z = know & (g == j); b[al & (g == j)] = (q * t)[z].mean() if z.any() else 0
    B = b[L].sum() / b[al].sum(); k = np.flatnonzero(know); cc = np.zeros(N); doy = np.arange(N) % 365.25
    for i in np.flatnonzero(L): d = np.abs(doy[k] - doy[i]); w = k[np.minimum(d, 365.25 - d) <= 46]; w = w if len(w) > 9 else k; n = w[np.argpartition(np.abs(lq[w] - lq[i]), 9)[:10]]; cc[i] = t[n].mean() * q[i]
    C = cc[L].sum() / (cc[L].sum() + real); return a, B, C, a2
def job(s):
    q, t = s['q'], s['t']; pos = q > 0; use = (s['o'] < 2) & pos; L = use & (s['o'] == 1); there = use & (s['o'] == 0)
    if there.sum() < 1000 or L.sum() < 5: return None
    rng = np.random.default_rng(int(s['id'])); out = {'real': [L.sum() / use.sum(), q[L].sum() / q[use].sum(), np.nan, *rules(q, t, there, L), *tab(use, flood(q, use)[0], L)]}
    lq = np.log(np.where(pos, q, 1)); mu = np.where(there, q * t, 0)
    def world(nm, H):
        H = H & there
        if H.sum() < 5 or H.sum() > .5 * there.sum(): return
        out[nm] = [H.sum() / there.sum(), q[H].sum() / q[there].sum(), mu[H].sum() / mu.sum(), *rules(q, t, there & ~H, H), *tab(there, flood(q, there)[0], H)]
    for k in (-3, 2, 5): m = moved(k); world(f'moved {k}', (m >= 0) & (s['o'][m] == 1))
    H = np.zeros(N, bool)                                  # twins: for each lost day a day that is there, same month, nearest flow, used once
    for mo in range(12):
        c = np.flatnonzero(there & (MON == mo)); free = np.ones(len(c), bool)
        for i in rng.permutation(np.flatnonzero(L & (MON == mo))):
            if free.sum() < 20: break
            d = np.where(free, np.abs(lq[c] - lq[i]), 9e9); j = d.argmin(); free[j] = False; H[c[j]] = True
    world('flow twins', H); p = L.sum() / use.sum()
    for nm, v, k in (('by flow', q, 1), ('by turbidity', t, 1), ('by turbidity, 2 times', t, 2), ('by mud', mu, 1)): g = cls(np.where(there, v, -1), there); r = 1 + k * (RAT[g] - 1); world(nm, there & (rng.random(N) < p * .95 * r))
    y = np.log(np.where(there & (t > 0), t, np.nan)); f = ~np.isnan(y); A = np.c_[np.ones(N), lq, np.cos(WV), np.sin(WV)]; c = np.linalg.lstsq(A[f], y[f], rcond=None)[0]; r = (y - A @ c) / np.nanstd((y - A @ c)[f]); G = [(i, n) for i, n in s['G'] if n <= 30]
    be = np.array([r[i - 1] for i, n in G]); af = np.array([r[i + n] for i, n in G if i + n < N]); fl = near(s['F']); bf = np.array([r[i - 1] for i, n in G if fl[i]]); al = r[there & fl]
    return s['b'], out, [np.nansum(be), (~np.isnan(be)).sum(), np.nansum(af), (~np.isnan(af)).sum(), np.nansum(bf), (~np.isnan(bf)).sum(), np.nansum(al), (~np.isnan(al)).sum()], s['id']
if __name__ == '__main__':
    S = []
    for i in range(len(Z['ids'])):
        t = np.full(N, np.nan)
        for x in Z[f'T{i}']: t = np.where(np.isnan(t), x, t)
        if (~np.isnan(t)).sum() < 1000: continue
        s = dict(id=str(Z['ids'][i]), b=str(Z['bas'][i]), q=Z[f'q{i}'].astype(float), t=t); s['o'], _, s['G'] = state(~np.isnan(t)); s['F'], _ = flood(s['q'], (s['o'] < 2) & ~np.isnan(s['q'])); S.append(s)
    with Pool(4) as p: R = [r for r in p.map(job, S, chunksize=4) if r]
    print("stations", len(R)); nm = ("A straight", "B classes", "C nearest flow", "A2 straight, own mud kept")
    for w in R[0][1]:
        k = [r for r in R if w in r[1]]; b = np.array([r[0] for r in k]); t = np.array([r[1][w] for r in k], float); T1 = t.sum(0); m = T1[2:7] / T1[0]
        print(f"\n{w}: stations {len(k)}, days {100*t[:,0].mean():.1f} %, water factor {T1[1]/T1[0]:.2f}, R of flow {fr(T1[7:]):.2f}", "" if w == 'real' else f"| true M {m[0]:.3f}")
        for j, n in enumerate(nm): x = t[:, [3 + j, 0]]; print(f"   {n}: M {ci(x, b, lambda z: z[...,0]/z[...,1])}" + ("" if w == 'real' else f"  over true {ci(np.c_[t[:,3+j], t[:,2]], b, lambda z: z[...,0]/z[...,1])}"), f"mean share {100*t[:,3+j].mean():.1f} %")
        if w == 'real':
            for j, n in enumerate(nm):
                v = 100 * t[:, 3 + j]; d = 100 * t[:, 0]; x = v - d; o = np.argsort(-np.abs(x)); print(f"   {n}: share of mud 5,25,50,75,95 % of stations {np.percentile(v,[5,25,50,75,95]).round(1).tolist()}; days {np.percentile(d,[5,25,50,75,95]).round(1).tolist()}; above days at {(x>0).sum()} of {len(x)}; middle 80 % of stations by mud-days: M {np.sort(x)[len(x)//10:-(len(x)//10)].mean()/d.mean()+1:.3f}; without the ten farthest {v[o[10:]].sum()/d[o[10:]].sum():.3f}; over twice the days' share {(v>2*d).sum()}, under half {(v<.5*d).sum()}")
                short = 100 * (1 - (1 - v / 100) / (1 - d / 100)); print(f"      total after scaling by days: short by mean {short.mean():.1f} %, median {np.median(short):.1f}, 5 to 95 % {np.percentile(short,[5,95]).round(1).tolist()}; after leaving out: mean {v.mean():.1f}")
    b = np.array([r[0] for r in R]); x = np.array([r[2] for r in R], float); f = lambda j: (lambda z: z[..., j] / z[..., j + 1])
    print("\nturbidity against the line, in its own spread: last day before a gap", ci(x, b, f(0)), "first day after", ci(x, b, f(2)), "| near floods only: last day before", ci(x, b, f(4)), "all days near floods", ci(x, b, f(6)))
