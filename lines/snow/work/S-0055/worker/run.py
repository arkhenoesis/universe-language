# S-0055: does the extra radio flux of spotless days belong to the spots that have gone or to those that will come?
# The rule is the "Text for the lock" in critic/plan_attack.md, word for word. use:
#   python3 -I run.py test FILE PART      invented Suns (PART: critic1 critic2 plant worlds); flux of 1988 on is masked
#   python3 -I run.py practice FILE       1947 to 1987; flux of 1988 on is masked
#   python3 -I run.py final FILE          1988 to 2026, main fit, told cases, looks
#   python3 -I run.py mg2 FILE MGFILE     second witness
import sys, site, os; sys.path.append(site.getusersitepackages())
import numpy as np
NB = 2000; HERE = os.path.dirname(os.path.abspath(__file__))
def load(path, open_test=False):
    d, sn, f = [], [], []
    for l in open(path):
        if l[0] == '#': continue
        c = l.split(); d.append('%s-%s-%s' % tuple(c[:3])); sn.append(float(c[24])); f.append(float(c[26]))
    d = np.array(d, 'M8[D]'); sn, f = np.array(sn), np.array(f); assert (np.diff(d).astype(int) == 1).all()
    assert (sn[:-200] >= 0).all(); sn = np.maximum(sn, 0)      # one count is missing, 24 November 2026; the last 200 days are never used as spotless days
    f[f <= 0] = np.nan
    if not open_test: f[d >= np.datetime64('1988-01-01')] = np.nan
    return d, sn, f
def centred(f, hour=20., shift=0.):
    """flux at the hour of the count (12 UT + shift days), on the straight line between two readings made at `hour` UT; 20 UT gives 1/3 and 2/3"""
    x = np.broadcast_to((12 - np.asarray(hour, float)) / 24 + shift, f.shape); j = np.floor(x + 1e-9).astype(int); r = x - j; t = np.arange(len(f)); n = len(f)
    g = lambda i: np.where((i >= 0) & (i < n), f[np.clip(i, 0, n - 1)], np.nan)
    return np.where(r < 1e-6, g(t + j), (1 - r) * g(t + j) + r * g(t + j + 1))
def rows(sn, t, N):
    cs = np.r_[0, np.cumsum(sn)]; m = lambda a, b: (cs[b] - cs[a]) / (b - a)
    return m(t - N, t), m(t + 1, t + 1 + N), m(t - 182, t + 183)
class Fit:
    """y = level[group] + c slow + a before + b after; errors from redrawn blocks of 81 days"""
    def __init__(s, sn, y, t, group, N=5, cut=15., nb=NB, rng=None, blocks=None, source=None):
        t, group = np.asarray(t), np.asarray(group); ok = np.isfinite(y[t]); t, group = t[ok], group[ok]
        if cut: ok = abs(y[t] - np.median(y[t])) < cut; t, group = t[ok], group[ok]
        p, q, w = rows(sn, t, N); u = np.unique(group); X = np.column_stack([p, q, w] + [group == g for g in u]).astype(float); v = y[t]
        if source is not None:          # Mg II: own level for each source beside the level of each minimum; the most frequent source is the reference
            q_, m_ = np.unique(source[t], return_counts=True); X = np.column_stack([X] + [source[t] == g for g in np.delete(q_, m_.argmax())])
        s.t, s.group, s.n, s.levels = t, group, len(t), u; s.coef = np.linalg.lstsq(X, v, rcond=None)[0]; s.res = v - X @ s.coef
        s.a, s.b, s.c = s.coef[:3]; s.above = v - X[:, 2:] @ s.coef[2:]; s.spells = int((np.diff(t) > 1).sum()) + 1
        b = t // 81; ub = np.unique(b) if blocks is None else blocks; s.blocks = ub; k = X.shape[1]
        A = np.array([X[b == i].T @ X[b == i] for i in ub]); V = np.array([X[b == i].T @ v[b == i] for i in ub]); rng = rng or np.random.default_rng(5500)
        s.W = np.array([np.bincount(rng.integers(0, len(ub), len(ub)), minlength=len(ub)) for _ in range(nb)]).astype(float)
        s.C = np.linalg.solve(np.tensordot(s.W, A, 1) + 1e-9 * np.eye(k), (s.W @ V)[..., None])[:, :2, 0]
        s.sum = s.a + s.b; s.lean = (s.a - s.b) / s.sum; s.D, s.S = s.C[:, 0] - s.C[:, 1], s.C.sum(1); s.leans = s.D / s.S
    def t_(s, h): return ((s.a - s.b) - h * s.sum) / np.hypot((s.D - h * s.S).std(), .05 * s.sum)
    def word(s):
        t = s.t_
        if s.sum <= 0: return 'WORTHLESS (a+b not above 0)'
        if t(-.10) < -2: return 'FORETELLS'
        if t(1/3) > 2: return 'REMEMBERS'
        if t(.10) > 2: return 'PAST STRONGER'
        if t(-1/3) > 2 and t(1/3) < -2: return 'ALIKE'
        if t(.50) < -2: return 'COMING SIDE COUNTS'
        return 'CANNOT TELL'
    def range(s):
        h = np.arange(-3, 5, .005); ok = h[np.array([abs(s.t_(x)) < 2 for x in h])]; return (ok.min(), ok.max()) if len(ok) else (np.nan, np.nan)
    def line(s, name):
        lo, hi = s.range()
        return ('%-46s days %4d spells %3d blocks %3d | a %.4f+-%.4f b %.4f+-%.4f c %.3f | lean %+.2f (%+.2f to %+.2f) | t(-1/3) %+.1f t(-.10) %+.1f t(0) %+.1f t(.10) %+.1f t(1/3) %+.1f t(.50) %+.1f | %s'
            % (name, s.n, s.spells, len(s.blocks), s.a, s.C[:, 0].std(), s.b, s.C[:, 1].std(), s.c, s.lean, lo, hi, *[s.t_(h) for h in (-1/3, -.1, 0, .1, 1/3, .5)], s.word()))
def contradict(x, y):
    k = {x, y}; return ('FORETELLS' in k and k & {'REMEMBERS', 'PAST STRONGER'}) or ('REMEMBERS' in k and k & {'ALIKE', 'COMING SIDE COUNTS'})
def spotless(d, sn, lo, hi, borders):
    y = d.astype('M8[Y]').astype(int) + 1970; i = np.arange(len(d)); t = i[(sn == 0) & (y >= lo) & (y <= hi) & (i >= 200) & (i < len(d) - 200)]
    return t, np.digitize(y[t], borders)
def turned(d, sn, f, t, group, hour=20., **k):          # whole series turned round, from the raw readings on; 20 UT becomes 4 UT
    n = len(sn); return Fit(sn[::-1], centred(f[::-1], 24 - np.asarray(hour)[::-1] if np.ndim(hour) else 24 - hour), (n - 1 - t)[::-1], group[::-1], **k)
def told(d, sn, f, t, group, hour, names):
    y = centred(f, hour); out = {}
    def go(name, *a, **k): r = Fit(*a, **k); out[name] = r; print(r.line(name), flush=True)
    go('MAIN', sn, y, t, group); go('time turned round, weights too', sn[::-1], centred(f[::-1], 24 - np.asarray(hour)[::-1] if np.ndim(hour) else 24 - hour), (len(sn) - 1 - t)[::-1], group[::-1])
    for N in (3, 7): go('window %d days' % N, sn, y, t, group, N=N)
    go('no cut at 15 units', sn, y, t, group, cut=None)
    for g in np.unique(group): go('minimum %s alone' % names[g], sn, y, t[group == g], group[group == g])
    for h in (-.5, .5): go('count hour shifted by %+.1f day' % h, sn, centred(f, hour, h), t, group)
    return out
def looks(fit, sn, m=10):          # flux above level and slow part, spells of m days or more in the sunspot column
    z = sn == 0; since = np.zeros(len(sn), int); until = np.zeros(len(sn), int)
    for i in range(1, len(sn)): since[i] = since[i - 1] + 1 if z[i] else 0
    for i in range(len(sn) - 2, -1, -1): until[i] = until[i + 1] + 1 if z[i] else 0
    t = fit.t; ln = since[t] + until[t] - 1; k = ln >= m; t, e = t[k], fit.above[k]; sp = t - since[t]; us = np.unique(sp); rng = np.random.default_rng(5501)
    ix = [np.flatnonzero(sp == u) for u in us]; B = [np.concatenate([ix[j] for j in rng.integers(0, len(us), len(us))]) for _ in range(1000)]; S, U = since[t], until[t]
    print('LOOK, not a test: flux above level and slow part, spells of %d days or more: %d spells, %d days; errors by spells' % (m, len(us), len(t))); f = lambda c, r: e[r][c[r]].mean() if c[r].any() else np.nan; al = np.arange(len(t))
    for nm, lo, hi in [(str(i), i, i) for i in range(1, 11)] + [('1-5', 1, 5), ('6-10', 6, 10)]:
        a, b = (S >= lo) & (S <= hi), (U >= lo) & (U <= hi); dd = [f(a, r) - f(b, r) for r in B]
        print('  day %-4s since the last spot %+.2f +- %.2f (n %d) | until the next %+.2f +- %.2f (n %d) | difference %+.2f +- %.2f' % (nm, f(a, al), np.nanstd([f(a, r) for r in B]), a.sum(), f(b, al), np.nanstd([f(b, r) for r in B]), b.sum(), f(a, al) - f(b, al), np.nanstd(dd)))
    c = (S > 10) & (U > 10); print('  middle, more than 10 days from both: %+.2f +- %.2f (n %d)' % (f(c, al), np.nanstd([f(c, r) for r in B]), c.sum()))
def test(path, part):
    import copy; sys.path.insert(0, os.path.join(HERE, '..', 'critic')); d, sn, f = load(path)
    if part.startswith('critic'):          # the row "mirror" of critic/table.txt again: his seeds, his settings, both programs with the same draws
        import worlds as w; seed = {'critic1': 1, 'critic2': 11}[part]; rng = np.random.default_rng(seed); k = {**w.W['mirror'], 'amp': 1.9 * w.AMP['mirror']}; worst = 0
        for _ in range(30):
            s, g = w.sun(rng, **k); r2 = copy.deepcopy(rng); h = w.lean(s, g, rng); t = np.flatnonzero(s == 0); t = t[(t > 200) & (t < w.ND - 200)]
            m = Fit(s, centred(g, 24.), t, (t + w.CY // 2) // w.CY, nb=200, rng=r2); worst = max(worst, abs(h['v'] - m.lean), abs(h['e'] - m.leans.std()), abs(h['a'] * 1. - m.a), abs(h['b'] - m.b))
            print('critic lean %.4f own error %.4f days %d | mine %.4f %.4f %d %s' % (h['v'], h['e'], h['n'], m.lean, m.leans.std(), m.n, m.word()), flush=True)
        print('largest difference between the two programs: %.1e' % worst)
    if part == 'plant':          # known lean in the real sunspot column of the test years, invented flux
        sys.argv = ['plant.py', path, '1']; import plant; t, g = spotless(d, sn, 1988, 2026, [2002, 2014]); ev = np.arange(200, len(sn) - 200); p, q, s = rows(sn, ev, 5); E = [plant.noise() for _ in range(100)]
        for L in (-.5, 0, .3, .6, .85):
            y = np.full(len(sn), np.nan); y[ev] = 67 + .087 * ((1 + L) * p + (1 - L) * q) + .081 * s; R = [Fit(sn, y + e, t, g, nb=300) for e in E]; v = np.array([r.lean for r in R]); wd = [r.word() for r in R]
            print('planted lean %+.2f: found %+.3f, scatter %.2f, own error %.2f |' % (L, v.mean(), v.std(), np.mean([r.leans.std() for r in R])), {x: wd.count(x) for x in sorted(set(wd))}, flush=True)
    if part == 'worlds':          # whole path from readings at 20 UT; and time turned round
        import worlds as w
        for nm in ('memory', 'mirror', 'foretells'):
            rng = np.random.default_rng(77); V, T, U, wd = [], [], [], []
            for _ in range(15):
                s, g = w.sun(rng, **{**w.W[nm], 'amp': 1.9 * w.AMP[nm]}); t = np.arange(200, w.ND - 200); t = t[s[t] == 0]; gr = (t + w.CY // 2) // w.CY
                r = Fit(s, centred(g), t, gr, nb=500); V.append(r.lean); wd.append(r.word()); T.append(turned(None, s, g, t, gr, nb=2).lean); U.append(turned(None, s, g, t, gr, hour=4., nb=2).lean)
            V, T, U = map(np.array, (V, T, U)); print('%-9s lean %+.2f scatter %.2f | turned round, weights too: largest |lean + turned lean| %.1e | weights not turned: mean of turned lean %+.2f' % (nm, V.mean(), V.std(), abs(V + T).max(), U.mean()), {x: wd.count(x) for x in sorted(set(wd))}, flush=True)
def read_mg(path, d):
    v, src = np.full(len(d), np.nan), np.zeros(len(d), int)
    for l in open(path):
        if l[0] == ';' or not l.strip(): continue
        c = l.split(); i = int((np.datetime64('%s-%s-%s' % (c[0][:4], c[1], c[2])) - d[0]).astype(int))
        if 0 <= i < len(d): v[i], src[i] = 1000 * float(c[3]), int(c[5])
    v[np.isin(src, (0, 20, 21))] = np.nan; return v, src
def mg2(path, mgpath):
    '''Second witness. Settled before any lean of Mg II was seen: the days of the main radio fit (cut at 15 units included); the file gives no hour, so the value
    of the day is taken as it stands; sources with fewer than 30 of these days are left out. Same draws of the same blocks for both series.'''
    d, sn, f = load(path, True); mg, src = read_mg(mgpath, d)
    for name, lo, hi, bd, open_ in (('PRACTICE 1978 to 1987', 1978, 1987, [1981], 0), ('TEST 1988 to 2026', 1988, 2026, [2002, 2014], 1)):
        t, g = spotless(d, sn, lo, hi, bd); F = Fit(sn, centred(f), t, g); T, G = F.t, F.group; ok = np.isfinite(mg[T]); T, G = T[ok], G[ok]
        n = {int(k): int((src[T] == k).sum()) for k in np.unique(src[T])}; keep = np.array([n[int(x)] >= 30 for x in src[T]]); T, G = T[keep], G[keep]; print('==', name, '| Mg II days by source', n, '| kept', len(T))
        kw = dict(cut=None, blocks=F.blocks, source=src); print(F.line('radio, main fit')); M = Fit(sn, mg, T, G, **kw); print(M.line('Mg II (units of 0.001)'))
        def against(M, nm, F=F):
            e = (F.leans - M.leans).std(); x = F.lean - M.lean; print('   radio minus %s: %+.2f, error of the difference %.2f, %.1f errors | words contradict: %s | %s' % (nm, x, e, abs(x) / e, bool(contradict(F.word(), M.word())), 'AGREE' if abs(x) < 2 * e and not contradict(F.word(), M.word()) else 'DISAGREE'))
        against(M, 'Mg II'); same = Fit(sn, centred(f), T, G, cut=None, blocks=F.blocks); print(same.line('radio on the days of Mg II')); against(M, 'Mg II, same days only', same)
        k = len(sn); R = Fit(sn[::-1], mg[::-1], (k - 1 - T)[::-1], G[::-1], cut=None, source=src[::-1]); print(R.line('Mg II, time turned round')); print('   lean + turned lean %.1e' % (M.lean + R.lean))
        for N in (3, 7): print(Fit(sn, mg, T, G, N=N, **kw).line('Mg II, window %d days' % N))
        if open_:
            for m in np.unique(G): print(Fit(sn, mg, T[G == m], G[G == m], cut=None, source=src).line('Mg II, minimum %s alone' % {0: '1996', 1: '2008', 2: '2019'}[int(m)]))
            pair = 100 * G + src[T]; big = np.array([(pair == x).sum() >= 30 for x in pair]); print(Fit(sn, mg, T[big], pair[big], cut=None, blocks=F.blocks).line('Mg II, a level for each pair minimum + source'))
        print(Fit(sn, centred(mg), T, G, **kw).line("Mg II with the radio's weights 1/3 and 2/3"))
        if open_: looks(M, sn)
def practice(path):
    d, sn, f = load(path); t, g = spotless(d, sn, 1947, 1987, [1959, 1970, 1981]); names = {0: '1954', 1: '1964', 2: '1976', 3: '1986'}
    print('spotless days', len(t), 'with both readings', np.isfinite(centred(f)[t]).sum()); o = told(d, sn, f, t, g, 20., names)
    r = Fit(sn, centred(f, 17.), t, g); print(r.line('readings taken as made at 17 UT')); print('levels', o['MAIN'].coef[3:].round(1), 'remainder sd %.2f' % o['MAIN'].res.std()); looks(o['MAIN'], sn)
def final(path):
    d, sn, f = load(path, True); t, g = spotless(d, sn, 1988, 2026, [2002, 2014]); names = {0: '1996', 1: '2008', 2: '2019'}
    print('spotless days', len(t), 'with both readings', np.isfinite(centred(f)[t]).sum(), 'by minimum', np.bincount(g), 'first', d[t[0]], 'last', d[t[-1]], '| before 1 June 1991:', (d[t] < np.datetime64('1991-06-01')).sum())
    o = told(d, sn, f, t, g, 20., names); m = o['MAIN']; print('levels', m.coef[3:].round(1), 'remainder sd %.2f' % m.res.std(), '| days cut', np.isfinite(centred(f)[t]).sum() - m.n)
    print('time test: lean + turned lean = %.1e' % (m.lean + o['time turned round, weights too'].lean)); print('windows contradict:', [N for N in (3, 7) if contradict(m.word(), o['window %d days' % N].word())]); looks(m, sn)
if __name__ == '__main__':
    k = sys.argv[1]
    if k == 'test': test(sys.argv[2], sys.argv[3])
    if k == 'practice': practice(sys.argv[2])
    if k == 'final': final(sys.argv[2])
    if k == 'mg2': mg2(sys.argv[2], sys.argv[3])
