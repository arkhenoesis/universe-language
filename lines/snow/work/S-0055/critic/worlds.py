# Worse invented Suns, against the rule. All numbers are invented; levels of noise come from facts.txt (practice, blind) and the
# spotless days, spells and spreads from the sunspot column. use: python3 -I worlds.py WORLD[,WORLD] NUMBER SEED
import sys, site; sys.path.append(site.getusersitepackages())
import numpy as np
ND = 39 * 365; CY = 4018
BASE = dict(rate0=.06, rate1=5., nest=0., nlife=150., nrate=.035, pre=0., prefrac=1., tail=20., spread=0., limb=.10, bare=0., slowsd=.7, slowtau=60., netw=0., nettau=90.,
            flare=0., miss=0., missold=0., hour=1/3, noise=.9, amp=1.9, lifek=3., size=.7, vary=0.)
W = {  # truth, changes
 'mirror':            dict(pre=20.),
 'mirror, nests':     dict(pre=20., nest=.5),
 'memory':            dict(),
 'memory 10 d':       dict(tail=10.),
 'memory 60 d':       dict(tail=60., amp=1.6),
 'memory, nests':     dict(nest=.5),
 'memory, strong nests 40 d': dict(nest=.8, tail=40., nrate=.05, amp=1.7),
 'memory, all bad':   dict(nest=.6, tail=40., amp=1.6, bare=.4, slowsd=.8, netw=.004, flare=.003, miss=.3, missold=.4, hour=.8, limb=.25, spread=.5),
 'mirror, all bad':   dict(pre=40., nest=.6, tail=40., amp=1.6, bare=.4, slowsd=.8, netw=.004, flare=.003, miss=.3, missold=.4, hour=.8, limb=.25, spread=.5),
 'mirror, missed old': dict(pre=20., miss=.2, missold=.7),
 'mirror, hour off':  dict(pre=20., hour=1.3),
 'mirror, network memory': dict(pre=20., netw=.012),
 'memory, bare patches': dict(bare=1.),
 'long groups, limb': dict(lifek=20., tail=20., pre=20., rate0=.02, rate1=1.2),
 'long groups, memory': dict(lifek=20., tail=20., rate0=.02, rate1=1.2),
 'foretells':         dict(pre=20., tail=.7),
}
for q in (.1, .2, .3, .45, .6, .75): W['mix %.2f' % q] = dict(pre=20., prefrac=q)   # this share of groups has a bright patch before its first spot
AMP = {'memory 10 d': 1.19, 'memory': 1.11, 'mirror': 0.62, 'mirror, nests': 0.6, 'memory, nests': 1.07, 'memory, strong nests 40 d': 1.06, 'memory, all bad': 1.0, 'memory 60 d': 1.3, 'mirror, missed old': 0.53, 'mirror, hour off': 0.6, 'mirror, network memory': 0.6, 'foretells': 0.88, 'mix 0.10': 1.05, 'mix 0.20': 0.93, 'mix 0.30': 0.85, 'mix 0.45': 0.74, 'mix 0.60': 0.76, 'mix 0.75': 0.68, 'mirror, all bad': 0.6, 'memory, bare patches': 1.2, 'long groups, limb': 1.4, 'long groups, memory': 2.0}
def sun(rng, **k):
    P = {**BASE, **k}; t = np.arange(ND)
    def shape(x): ph = (x % CY) / CY; return np.where(ph < .38, np.sin(np.pi * ph / .76) ** 2, np.sin(np.pi * (1 - ph) / 1.24) ** 2)   # quick rise, slow fall
    h = np.repeat([1., .75, .55, .6], CY)[:ND]; rate = P['rate0'] + P['rate1'] * shape(t) * h
    nb = rng.poisson(rate * (1 - P['nest'])); T = np.repeat(t, nb) + rng.random(nb.sum()); L = rng.random(len(T)) * 360
    if P['nest']:   # active places: live about nlife days, give birth again and again at the same longitude
        mu = P['nlife'] * P['nrate']; ns = rng.poisson(rate * P['nest'] / mu); T0 = np.repeat(t, ns).astype(float); l0 = rng.random(len(T0)) * 360; TT, LL = [T], [L]
        for a, l in zip(T0, l0):
            d = rng.exponential(P['nlife']); m = rng.poisson(d * P['nrate']); TT.append(a + rng.random(m) * d); LL.append(l + rng.normal(0, 5, m))
        T, L = np.concatenate(TT), np.concatenate(LL)
    n = len(T); S = rng.lognormal(0, P['size'], n); B = np.zeros(n, bool)
    if P['bare']: m = rng.poisson(P['bare'] * n); T, L, S, B = np.r_[T, rng.random(m) * ND], np.r_[L, rng.random(m) * 360], np.r_[S, .25 * rng.lognormal(0, .5, m)], np.r_[B, np.ones(m, bool)]
    sn, fl, act = np.zeros(ND), np.zeros(ND), np.zeros(ND)
    life = P['lifek'] * S; tail = np.full(len(T), P['tail']); pre = np.where(rng.random(len(T)) < P['prefrac'], P['pre'], 0.)
    i0 = np.maximum(0, T - 4 * pre - 1).astype(int); i1 = np.minimum(ND, (T + life + 4.5 * tail).astype(int) + 2); ln = i1 - i0; od = np.argsort(ln); od = od[ln[od] > 0]
    for g in np.array_split(od, len(od) // 400 + 1):          # many groups at once, sorted by length
        i = i0[g][:, None] + np.arange(ln[g].max()); ok = i < i1[g][:, None]; a, l, s, lf, tl, pr, bare = (z[g][:, None] for z in (T, L, S, life, tail, pre, B))
        x = i; f = np.clip((x - a) / lf, 0, 1); on = (x >= a) & (x < a + lf); mu = np.cos(np.radians(l + 13.2 * (x - a)))
        big = s * np.where(f < .25, f / .25, (1 - f) / .75)                                         # grows quickly, shrinks slowly
        tiny = big < .35; seen = on & ok & ~bare & (mu > .12 + .08 * (big < .3)) & (rng.random(i.shape) >= P['miss'] * tiny + P['missold'] * (tiny & (f > .25)))
        sn += np.bincount(i[seen], np.round(11 + 3 * big)[seen], ND)
        x = i + P['hour']; mu = np.cos(np.radians(l + 13.2 * (x - a)))
        amp = np.where(x < a, np.where(pr > 0, np.exp(np.minimum(x - a, 0) / np.maximum(pr, .01)), 0), np.where(x < a + lf, np.where(pr > 0, 1., np.minimum((x - a) / (.25 * lf), 1)), np.exp(-np.maximum(x - a - lf, 0) / tl)))
        lc = np.maximum(mu + P['limb'], 0) / (1 + P['limb'])
        if P['spread']: lc = lc * (1 - P['spread']) + P['spread'] * np.minimum(1.2 - .4 * mu, 1.2) * np.clip((mu + P['limb']) / .3, 0, 1)      # brighter at the edge
        fl += np.bincount(i[ok], (P['amp'] * s * amp * lc)[ok], ND); act += np.bincount(i[ok], (s * (amp > .5))[ok], ND)
    r = np.exp(-1 / P['slowtau']); e = rng.normal(0, 1, ND); o = np.zeros(ND); o[0] = e[0]
    for j in range(1, ND): o[j] = r * o[j - 1] + (1 - r * r) ** .5 * e[j]
    fl += P['slowsd'] * o + rng.normal(0, P['noise'], ND) + 67
    if P['netw']:
        w = np.exp(-np.arange(900) / P['nettau']); fl += P['netw'] * np.convolve(act, w / w.sum() * 10, 'full')[:ND]          # old field, over the whole Sun
    if P['flare']: fl += (rng.random(ND) < P['flare'] * np.minimum(act, 5)) * rng.exponential(12, ND)
    return sn, fl
def lean(sn, f, rng, N=5, nb=200, shift=True):
    cs = np.r_[0, np.cumsum(sn)]; m = lambda a, b: (cs[b] - cs[a]) / (b - a); f = np.r_[f[0], .5 * (f[1:] + f[:-1])] if shift else f
    t = np.flatnonzero(sn == 0); t = t[(t > 200) & (t < ND - 200)]; p, q, s = m(t - N, t), m(t + 1, t + 1 + N), m(t - 182, t + 183)
    c = (t + CY // 2) // CY; M = np.column_stack([p + q, p - q, s] + [c == u for u in np.unique(c)]).astype(float); y = f[t]; k = abs(y - np.median(y)) < 15; M, y, t = M[k], y[k], t[k]
    b = t // 81; ub = np.unique(b); A = np.array([M[b == u].T @ M[b == u] for u in ub]); V = np.array([M[b == u].T @ y[b == u] for u in ub]); rd = 1e-9 * np.eye(M.shape[1])
    g = lambda w: np.linalg.solve(np.tensordot(w, A, 1) + rd, w @ V)[:2]; c0 = g(np.ones(len(ub))); C = np.array([g(np.bincount(rng.integers(0, len(ub), len(ub)), minlength=len(ub)).astype(float)) for _ in range(nb)])
    return dict(v=c0[1] / c0[0], e=np.std(C[:, 1] / C[:, 0]), sum=c0[0], dif=c0[1], esum=C[:, 0].std(), edif=C[:, 1].std(), a=c0.sum(), b=c0[0] - c0[1], eb=(C[:, 0] - C[:, 1]).std(), **{'z%+.2f' % h: (c0[1] - h * c0[0]) / (C[:, 1] - h * C[:, 0]).std() for h in (-.1, 0, .1, .5, .6)}, vall=every(cs, m, sn, f, N), n=len(y), sd=np.std(y - M @ np.linalg.lstsq(M, y, rcond=None)[0]),
                spells=int(np.sum(np.diff(t) > 1)) + 1, spq=np.std(p - q))
def every(cs, m, sn, f, N):       # ALL days: flux on number of the day, 5 days before, 5 days after, slow part
    t = np.arange(200, ND - 200); p, q = m(t - N, t), m(t + 1, t + 1 + N); c = np.linalg.lstsq(np.column_stack([p + q, p - q, sn[t], m(t - 182, t + 183), np.ones(len(t))]), f[t], rcond=None)[0]; return c[1] / c[0]
def word(v, e, mir=.10, mem=.60):      # the worker's rule, unchanged
    e = np.hypot(e, .05); nomir, nomem = v - 2 * e > mir, v + 2 * e < mem
    if v + 2 * e < -mir: return 'FORETELLS'
    return 'PAST STRONGER' if nomir and nomem else 'REMEMBERS' if nomir else 'MIRROR' if nomem else 'CANNOT TELL'
WORDS = ('REMEMBERS', 'PAST STRONGER', 'MIRROR', 'FORETELLS', 'CANNOT TELL')
if __name__ == '__main__':
    import json
    rng = np.random.default_rng(int(sys.argv[3]))
    for nm in sys.argv[1].split(';'):
        for _ in range(int(sys.argv[2])):
            r = lean(*sun(rng, **{**W[nm], 'amp': W[nm].get('amp', BASE['amp']) * AMP[nm]}), rng); print(json.dumps(dict(w=nm, **{k: round(float(x), 4) for k, x in r.items()})), flush=True)
