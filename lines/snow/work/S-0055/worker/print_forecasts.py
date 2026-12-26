# What do the two printed filters forecast for the lean on spotless days? Only the SUNSPOT column of the real file is used, never the flux.
# Yeo and others 2020 (arXiv 2006.14274), eq. 3 (Preminger-Walton form) and eq. 6 (their own, symmetric first lobe); rotation 26.24 days.
import sys, site; sys.path.append(site.getusersitepackages())
import numpy as np
Y, SN = [], []
for l in open(sys.argv[1]):
    if l[0] == '#': continue
    c = l.split(); Y.append(int(c[0])); SN.append(max(float(c[24]), 0))
Y, SN = np.array(Y), np.array(SN); n = len(Y); T = 26.24
cs = np.concatenate([[0], np.cumsum(SN)]); m = lambda a, b: (cs[b] - cs[a]) / (b - a)
def lean(f, lo, hi, N):
    t = np.array([i for i in range(400, n - 400) if lo <= Y[i] <= hi and SN[i] == 0]); p, q, s = m(t - N, t), m(t + 1, t + 1 + N), m(t - 182, t + 183)
    cyc = (Y[t] - 1948) // 11; M = np.column_stack([p + q, p - q, s] + [cyc == c for c in np.unique(cyc)]).astype(float)
    c = np.linalg.lstsq(M, f[t], rcond=None)[0]; return c[1] / c[0], c[0]
lag = np.arange(-6, 375)
for h in (13.42, 30, 60):   # 13.42 days and power 1.092: printed for F10.7 and this sunspot number (their Table 1)
    for nm, env in (('symmetric first lobe', np.exp(-abs(lag) / h)), ('one-sided', np.exp(-lag / h)), ('one-sided, nothing before the spot', np.exp(-lag / h) * (lag >= 0))):
        k = np.maximum(env * np.cos(2 * np.pi * lag / T), 0)
        for pw in ((1.092,) if h < 14 else (1.,)):
            f = np.zeros(n)
            for j, w in zip(lag, k): f += w * np.roll(SN ** pw, j)
            print('memory %3.0f d, %-36s' % (h, nm), ' '.join('%s N%d lean %+.2f |' % (a, N, lean(f, lo, hi, N)[0]) for a, lo, hi in (('practice', 1947, 1987), ('test', 1988, 2025)) for N in (3, 5, 7)))
