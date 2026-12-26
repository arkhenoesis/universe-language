"""Shares of the proposed words, mean over 12 draws of the missing days. Word 'springs': crossing (Lees Ferry's mark out) in 40-82 and 1.65 errors below it still above 25;
'far above': x0 < 25 and 1.65 errors above it still below 40; else 'cannot tell'. Beside it the worker's line and words. Arg: folder"""
import sys, pickle, warnings, numpy as np; warnings.filterwarnings("ignore")
import power2 as p
R = p.R; se = np.array([.08, .12, .11]); print("world | weekday: springs, far above, cannot tell | all changes: the same | worker: springs, dam | middle x0, half width; water speed; mean gaps at 87, 166, 226 and error")
for nm, z in R.items():
    o = {"weekday": [], "all": []}; k = []; xs = []; us = []; gs = []
    for i in range(12):
        for way in o:
            W, G = p.draw(z, way, sub=True, T=500); x, u = p.cross(W, G[:, 1:], se); s = min(np.subtract(*np.quantile(x, (.84, .16)))/2, 60)
            a = (x >= 40) & (x <= 82) & (x-1.65*s > 25); b = (x < 25) & (x+1.65*s < 40); o[way].append((a.mean(), b.mean(), 1-a.mean()-b.mean()))
            if way == "weekday": xs.append(x); us.append(u)
        W, G = p.draw(z, "weekday", T=500); l, _ = p.line(G[:, 1:], se); k.append((((l > 30) & (l < 90)).mean(), ((l > -50) & (l < 15)).mean())); gs.append(G)
    f = lambda v: " ".join("%.2f" % q for q in np.mean(v, 0)); x = np.concatenate(xs); u = np.concatenate(us); G = np.concatenate(gs)
    print(f"{nm:28s}| {f(o['weekday'])} | {f(o['all'])} | {f(k)} | {np.median(x):.0f}, {np.subtract(*np.quantile(x, (.84, .16)))/2:.0f}; {np.median(u):.0f} +- {u.std():.0f}; {G.mean(0)[1:].round(2)} +- {G.std(0)[1:].round(2)}")
