# After the verdict: are the odd things faults of the program? Nothing here changes the rule or a result. use: python3 -I check_odd.py FILE MGFILE
import sys, site, os; sys.path.append(site.getusersitepackages()); H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, '..', 'critic')]
import numpy as np, run, worlds as w
d, sn, f = run.load(sys.argv[1], True); mg, src = run.read_mg(sys.argv[2], d); Y = d.astype('M8[Y]').astype(int) + 1970; F = run.centred(f)
print('1. Mg II: is the date right, and how noisy is it? Changes from day to day (all days), likeness with changes of the radio flux, Mg II moved by -2..2 days')
dm, df = np.r_[np.nan, np.diff(mg)], np.r_[np.nan, np.diff(F)]
for nm, k in (('source 1, 1978-1987', (src == 1) & (Y <= 1987)), ('source 1, 1988 on', (src == 1) & (Y > 1987)), ('source 11', src == 11), ('source 12', src == 12), ('source 15', src == 15), ('source 18', src == 18)):
    out = []
    for lag in range(-2, 3):
        x = np.roll(dm, -lag); q = np.isfinite(x) & np.isfinite(df) & k & np.roll(k, 1) & (np.arange(len(d)) > 5); out.append(np.corrcoef(x[q], df[q])[0, 1])
    quiet = k & np.roll(k, 1) & np.isfinite(dm) & (sn == 0); print('  %-20s' % nm, np.round(out, 2), '| spread of the change from day to day on spotless days %.2f (n %d)' % (dm[quiet].std() if quiet.any() else np.nan, quiet.sum()))
print('2. The hour: lean when the count is moved by -0.5, 0, +0.5 day. Real radio: practice +0.58 +0.39 +0.21, test +0.73 +0.48 +0.19')
for nm in ('mirror', 'mix 0.45', 'mix 0.30', 'memory 10 d', 'memory'):
    rng = np.random.default_rng(91); R = []
    for _ in range(12):
        s, g = w.sun(rng, **{**w.W[nm], 'amp': 1.9 * w.AMP[nm]}); t = np.arange(200, w.ND - 200); t = t[s[t] == 0]; gr = (t + w.CY // 2) // w.CY
        R.append([run.Fit(s, run.centred(g, 20., h), t, gr, nb=2).lean for h in (-.5, 0, .5)])
    print('  invented, %-12s' % nm, np.round(np.mean(R, 0), 2), flush=True)
print('3. Test years, spells of any length: main fit without the first day after and the last day before a spotted day, and with only the day itself read (20 UT, no line between readings)')
t, g = run.spotless(d, sn, 1988, 2026, [2002, 2014]); k = (sn[t - 1] == 0) & (sn[t + 1] == 0)
print(run.Fit(sn, F, t[k], g[k]).line('without days next to a spotted day')); print(run.Fit(sn, F, t[sn[t - 1] == 0], g[sn[t - 1] == 0]).line('day before spotless too')); print(run.Fit(sn, f, t, g).line('reading of the same day, 20 UT'))
print('4. Practice years, Mg II: a+b came out below 0. Sum, its error, and the same with a straight drift taken out')
t, g = run.spotless(d, sn, 1978, 1987, [1981]); r = run.Fit(sn, F, t, g); T, G = r.t, r.group; q = np.isfinite(mg[T]) & (src[T] == 1); T, G = T[q], G[q]
m = run.Fit(sn, mg, T, G, cut=None, blocks=r.blocks); print('  sum %+.4f +- %.4f (test years: %+.4f)' % (m.sum, m.S.std(), .0199 + .0057))
p, b, s_ = run.rows(sn, T, 5); X = np.column_stack([p, b, s_, np.ones(len(T)), (T - T.mean()) / 365]); c = np.linalg.lstsq(X, mg[T], rcond=None)[0]; print('  with drift: a %+.4f b %+.4f drift %+.3f a year' % (c[0], c[1], c[4]))
print('5. Test years, radio: how far may the hour of the count be off before the word changes?')
t, g = run.spotless(d, sn, 1988, 2026, [2002, 2014])
for h in (-6, -4, -3, -2, 2, 3, 4, 6): r = run.Fit(sn, run.centred(f, 20., h / 24), t, g); print('  count at %02d UT: lean %+.2f t(.10) %+.1f t(1/3) %+.1f t(.50) %+.1f %s' % (12 + h, r.lean, r.t_(.1), r.t_(1/3), r.t_(.5), r.word()))
