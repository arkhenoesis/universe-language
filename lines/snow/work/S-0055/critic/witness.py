# Two witnesses of one invented Sun: radio (seen a little beyond the edge) and Mg II (not beyond the edge), each with its own noise.
# How far apart are their leans? And: reading hour, mean of two readings against weights 1/3, 2/3. use: python3 -I witness.py NUMBER SEED
import sys, site, os; sys.path.append(site.getusersitepackages()); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
n, seed = int(sys.argv[1]), int(sys.argv[2])
import numpy as np, worlds as w
for nm in ('mirror', 'mix 0.45', 'memory'):
    A, B, H = [], [], []
    for j in range(n):
        k = {**w.W[nm], 'amp': 1.9 * w.AMP[nm], 'noise': 0., 'slowsd': 0.}; r2 = np.random.default_rng([seed, j, 9])
        sn, f1 = w.sun(np.random.default_rng([seed, j]), **k); _, f2 = w.sun(np.random.default_rng([seed, j]), **{**k, 'limb': 0.})
        def nz(sh):
            a, e = np.exp(-1 / 60), r2.normal(0, 1, w.ND + 500); o = np.convolve(e, a ** np.arange(501), 'valid') * (1 - a * a) ** .5; return .7 * o + r2.normal(0, .9, w.ND)
        g1, g2 = f1 + nz(0), f2 + nz(0); a = w.lean(sn, g1, r2, nb=100); A.append((a['v'], a['e'])); b = w.lean(sn, g2, r2, nb=100); B.append((b['v'], b['e']))
        H.append(w.lean(sn, np.r_[g1[0], 2/3 * g1[1:] + 1/3 * g1[:-1]], r2, nb=2, shift=False)['v'])
    A, B, H = np.array(A), np.array(B), np.array(H); d = A[:, 0] - B[:, 0]; s = np.hypot(A[:, 1], B[:, 1])
    print('%-9s radio %.2f, Mg II %.2f | difference: mean %+.2f scatter %.2f, own errors added %.2f, within 2: %d%% | same sign %d%% | likeness of the two leans %.2f | radio with weights 1/3, 2/3: shift %+.3f' % (nm, A[:, 0].mean(), B[:, 0].mean(), d.mean(), d.std(), s.mean(), 100 * np.mean(abs(d) < 2 * s), 100 * np.mean(A[:, 0] * B[:, 0] > 0), np.corrcoef(A[:, 0], B[:, 0])[0, 1], (H - A[:, 0]).mean()), flush=True)
