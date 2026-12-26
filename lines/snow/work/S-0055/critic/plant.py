# A known lean planted into the REAL sunspot column of the test years; the flux is invented. No measured flux of any year is read.
# Noise: size and likeness from day to day as in the practice years (facts.txt). use: python3 -I plant.py FILE NUMBER
import sys, site; sys.path.append(site.getusersitepackages())
import numpy as np
Y, SN = [], []
for l in open(sys.argv[1]):
    if l[0] == '#': continue
    c = l.split(); Y.append(int(c[0])); SN.append(max(float(c[24]), 0))
Y, SN = np.array(Y), np.array(SN); n = len(Y); NR = int(sys.argv[2]); rng = np.random.default_rng(5); N = 5
def design(z, sn):
    cs = np.r_[0, np.cumsum(sn)]; m = lambda a, b: (cs[b] - cs[a]) / (b - a); t = np.array([i for i in z if 1988 <= Y[i] <= 2026 and 200 < i < n - 200])
    cy = np.digitize(Y[t], [2002, 2014]); return t, m(t - N, t), m(t + 1, t + 1 + N), m(t - 182, t + 183), cy
t, p, q, s, cy = design(np.flatnonzero(SN == 0), SN); X = lambda p, q, s, cy: np.column_stack([p + q, p - q, s] + [cy == c for c in range(3)]).astype(float)
M = X(p, q, s, cy); print('days', len(t), 'by minimum', np.bincount(cy)); A0 = .087
def noise():
    w = rng.normal(0, 1, n + 1); e = np.sqrt(.25) * (w[1:] + w[:-1]) / 2**.5
    for wt, tau, rot in ((.35, 6., 0), (.25, 60., 0), (.15, 60., 1)):
        r = np.exp(-1 / tau); from_ = []
        for _ in range(1 + rot):
            u = rng.normal(0, 1, n + 400); k = r ** np.arange(400); from_.append(np.convolve(u, k, 'valid')[:n] * (1 - r * r) ** .5)
        ph = 2 * np.pi * np.arange(n) / 27; e = e + wt ** .5 * (from_[0] if not rot else from_[0] * np.cos(ph) + from_[1] * np.sin(ph))
    return 2.17 * e
b = t // 81; ub = np.unique(b); ix = [np.flatnonzero(b == u) for u in ub]; A = np.array([M[i].T @ M[i] for i in ix])
def est(y, nb=300):
    V = np.array([M[i].T @ y[i] for i in ix]); g = lambda w: np.linalg.solve(np.tensordot(w, A, 1) + 1e-9 * np.eye(6), w @ V)[:2]; c = g(np.ones(len(ub)))
    C = np.array([g(np.bincount(rng.integers(0, len(ub), len(ub)), minlength=len(ub)).astype(float)) for _ in range(nb)]); return c[1] / c[0], (C[:, 1] / C[:, 0]).std(), line(c, C)
def old(v, e):
    e = np.hypot(e, .05); a, m = v - 2 * e > .1, v + 2 * e < .6
    return 'FORETELLS' if v + 2 * e < -.1 else 'PAST STRONGER' if a and m else 'REMEMBERS' if a else 'MIRROR' if m else 'CANNOT TELL'
def line(c, C):       # proposed: no quotient. t(h) = (a-b) - h(a+b), in units of its own error from the same redrawn blocks, 0.05(a+b) added in square
    t = lambda h: (c[1] - h * c[0]) / np.hypot((C[:, 1] - h * C[:, 0]).std(), .05 * c[0]); return words(t) if c[0] > 0 else 'CANNOT TELL'
def words(t):
    if t(-.1) < -2: return 'FORETELLS'
    if t(1/3) > 2: return 'REMEMBERS'
    if t(.1) > 2: return 'PAST STRONGER'
    if t(-1/3) > 2 and t(1/3) < -2: return 'ALIKE'
    return 'COMING SIDE COUNTS' if t(.5) < -2 else 'CANNOT TELL'
if __name__ == '__main__':
    E = [noise()[t] for _ in range(NR)]
    print('truth | mean, scatter, own error | old rule | proposed rule')
    for L in (0, .1, .2, .3, .4, .5, .6, .85, -.5):
        R = [est(A0 * ((1 + L) * p + (1 - L) * q) + .081 * s + 67 + e) for e in E]; v, e = np.array([r[:2] for r in R]).T
        o, w = [old(a, b) for a, b in zip(v, e)], [r[2] for r in R]; f = lambda x: ', '.join('%s %d' % (k, round(100 * x.count(k) / NR)) for k in sorted(set(x), key=x.count, reverse=True))
        print('%+.2f | %.2f %.2f %.2f | %s | %s' % (L, v.mean(), v.std(), e.mean(), f(o), f(w)), flush=True)
    print('No noise, truth 0 (or 0.6): what leans the lean?')
    fit = lambda M, y: (lambda c: c[1] / c[0])(np.linalg.lstsq(M, y, rcond=None)[0]); cs = np.r_[0, np.cumsum(SN)]; sl = lambda k: np.array([(cs[i - k + 183] - cs[i - k - 182]) / 365 for i in t])
    for L in (0, .6):
        base = A0 * ((1 + L) * p + (1 - L) * q)
        print(' truth %.1f: slow level late by' % L, ', '.join('%d d: %.3f' % (k, fit(M, base + .081 * sl(k))) for k in (0, 30, 90, 180, 365)), '| slow part left out of the fit: %.3f' % fit(np.delete(M, 2, 1), base + .081 * s),
              '| slow drift of 2 units in 10 years: %.3f' % fit(M, base + .081 * s + t / 1826.), '| level against number bent (square root): %.3f' % fit(M, base + 1.2 * np.sqrt(s)))
        z = np.flatnonzero(SN[:-1] == 0); last = z[SN[z - 1] > 0] - 1; first = z[SN[z + 1] > 0] + 1
        for nm, fo, fn in (('30 % of last days of old spots missed', .3, 0), ('30 % of last, 10 % of first days missed', .3, .1), ('10 % and 30 %', .1, .3)):
            r = []
            for _ in range(20):
                miss = np.r_[last[(rng.random(len(last)) < fo) & (SN[last] < 16)], first[(rng.random(len(first)) < fn) & (SN[first] < 16)]]; cnt = SN.copy(); cnt[miss] = 0
                T, P, Q, S, C = design(np.flatnonzero(cnt == 0), cnt); tr = cs; m = lambda a, b: (tr[b] - tr[a]) / (b - a)
                y = A0 * ((1 + L) * m(T - N, T) + (1 - L) * m(T + 1, T + 1 + N)) + 2 * A0 / 5 * SN[T] + .081 * m(T - 182, T + 183); r.append(fit(X(P, Q, S, C), y))
            print('   %s: %.3f' % (nm, np.mean(r)))
