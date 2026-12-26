"""S-0060, attack on the conclusion: do stations truly differ? And the middle station's mud. Real flow against flow moved by whole years. Args: npz of concl_load.py"""
import sys; from concl import *
S = []
for i in range(len(Z['ids'])):
    t = np.full(N, np.nan)
    for x in Z[f'T{i}']: t = np.where(np.isnan(t), x, t)
    if (~np.isnan(t)).sum() >= 1000: S.append((Z[f'q{i}'].astype(float), t, state(~np.isnan(t))[0]))
rst = lambda t: np.log(((t[:, 0] + .5) / (t[:, 1] + 1)) / ((t[:, 2] + .5) / (t[:, 3] + 1)))
def go(k):
    m = moved(k); A = []; W = []
    for q, t, o in S:
        q = np.where(m >= 0, q[m], np.nan); u = (o < 2) & ~np.isnan(q); L = o == 1; A.append(tab(u, flood(q, u)[0], L))
        tt = np.where(m >= 0, t[m], np.nan); g = u & ~np.isnan(tt); g &= q > 0; x = np.where(g, q * tt, 0); W.append((x[L].sum() / x.sum(), (g & L).sum() / g.sum()) if (g & L).sum() > 4 else (np.nan, np.nan))
    A = np.array(A, float); ok = A[:, 0] + A[:, 2] >= 100; l = rst(A); W = np.array(W); return [np.mean(l[A[:, 0] + A[:, 2] > 0] > 0), l[ok].std(), np.percentile(l[ok], 75) - np.percentile(l[ok], 25), ok.sum(), np.nanmean(W[:, 0]), np.nanmean(W[:, 1]), np.nanmedian(W[:, 0]), np.nanmedian(W[:, 1])]
a = go(0); print("real flow: share of stations with R above 1, spread of log R (100 lost days or more), its middle half, stations", np.round(a[:4], 3))
z = np.array([go(k) for k in (-4, -3, -2, -1, 1, 2, 3, 4)]); print("moved, mean:", z.mean(0)[:4].round(3), "sd", z.std(0)[:3].round(3)); print("moved, true mud: mean share, mean days, median share, median days (%)", (100 * z.mean(0)[4:]).round(2))
