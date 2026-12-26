# Invented Suns: what lean (a-b)/(a+b) does each story forecast, and how often does the rule give each word?
# Noise per day and its slow part are taken from the practice years (blind_noise.py: 1.6 sfu between ends of a run of 6 or more days).
import sys, site; sys.path.append(site.getusersitepackages())
import numpy as np
SUM = []; rng = np.random.default_rng(57); ND = 39 * 365; RATE = .05
def sun(kind, noise=1.1):
    t = np.arange(ND); rate = RATE + .75 * np.sin(np.pi * t / 4018) ** 2          # new regions a day on the whole Sun, 11-year cycle
    T0 = np.repeat(t, rng.poisson(rate)) + rng.random(1); n = len(T0); T0 = T0 + rng.random(n); lon = rng.random(n) * 360
    size = rng.lognormal(0, .8, n); sn = np.zeros(ND); fl = np.zeros(ND)
    for a, l, s in zip(T0, lon, size):
        life = 4 * s; tail = 18.                       # days with spots; e-fold of the bright patch afterwards
        if kind == 'turns':  life, pre, tail = 25 * s, 40., 40.      # everything lives longer than a turn of the Sun, bright before and after alike
        elif kind == 'both': pre = 18.                 # bright patch before the first spot as long as after the last
        elif kind == 'remembers': pre = .5
        elif kind == 'foretells': pre, tail = 18., .5
        elif kind == 'half': pre, tail = 6., 18.
        i = np.arange(max(0, int(a - 5 * pre)), min(ND, int(a + life + 5 * tail) + 1))
        for off, w in ((.0, 'S'), (.4, 'F')):          # sunspots are counted about 10 hours before the radio reading
            x = i + off; mu = np.cos(np.radians(l + 13.2 * (x - a)))
            if w == 'S': sn[i] += (mu > .2) * (x >= a) * (x < a + life) * (11 + 4 * s)
            else:
                amp = np.where(x < a, np.exp(-(a - x) / pre), np.where(x < a + life, 1., np.exp(-np.maximum(x - a - life, 0) / tail)))
                fl[i] += 3. * s * amp * np.maximum(mu + .1, 0)
    slow = np.convolve(rng.normal(0, 1, ND + 60), np.ones(61) / 61 ** .5, 'valid') * .5
    return sn, 67 + fl + slow + rng.normal(0, noise, ND)
def lean(sn, f, N=7, nb=120):
    cs = np.concatenate([[0], np.cumsum(sn)]); m = lambda a, b: (cs[b] - cs[a]) / (b - a)
    f = np.concatenate([[f[0]], .5 * (f[1:] + f[:-1])])      # mean of two readings: centred on the hour of the sunspot count
    t = np.flatnonzero(sn == 0); t = t[(t > 200) & (t < ND - 200)]; p, q, s = m(t - N, t), m(t + 1, t + 1 + N), m(t - 182, t + 183)
    M = np.column_stack([p + q, p - q, s] + [t // 4018 == c for c in np.unique(t // 4018)]).astype(float); y = f[t]
    k = abs(y - np.median(y)) < 15; M, y, t = M[k], y[k], t[k]; g = lambda i: (lambda c: c[1] / c[0])(np.linalg.lstsq(M[i], y[i], rcond=None)[0])
    bl = t // 81; ub = np.unique(bl); ix = [np.flatnonzero(bl == u) for u in ub]
    return g(np.arange(len(y))), SUM.append(np.linalg.lstsq(M, y, rcond=None)[0][0]) or np.std([g(np.concatenate([ix[j] for j in rng.integers(0, len(ub), len(ub))])) for _ in range(nb)]), len(y)
def word(v, e, mir=.10, mem=.60):
    """mir: forecast of a Sun bright alike before and after; mem: of a Sun that only remembers"""
    e = np.hypot(e, .05); nomir, nomem = v - 2 * e > mir, v + 2 * e < mem
    if v + 2 * e < -mir: return 'FORETELLS'
    return 'PAST STRONGER, BOTH' if nomir and nomem else 'REMEMBERS' if nomir else 'MIRROR' if nomem else 'cannot tell'
if __name__ == '__main__':
    for N in [int(x) for x in sys.argv[2].split(',')]:
      for kind in (sys.argv[4].split(',') if len(sys.argv) > 4 else ('turns', 'both', 'half', 'remembers', 'foretells')):
        RATE = float(sys.argv[3]) * (.1 if kind == 'turns' else 1); SUM.clear(); R = [lean(*sun(kind), N=N) for _ in range(int(sys.argv[1]))]; v, e, n = np.array(R).T; w = [word(a, b) for a, b in zip(v, e)]
        print('N %d (a+b)/2 %.3f' % (N, np.mean(SUM)), '%-10s lean %.2f, scatter %.2f, own error %.2f, spotless days %.0f |' % (kind, v.mean(), v.std(), e.mean(), n.mean()), {k: round(100 * w.count(k) / len(w)) for k in ('REMEMBERS', 'PAST STRONGER, BOTH', 'MIRROR', 'FORETELLS', 'cannot tell')}, flush=True)
