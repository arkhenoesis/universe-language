# Table of the invented Suns: share of each word, old rule and proposed rule. use: python3 table.py FILES
import sys, json, numpy as np
R = {}
for f in sys.argv[1:]:
    for l in open(f): d = json.loads(l); R.setdefault(d['w'], []).append(d)
def old(v, e):
    e = np.hypot(e, .05); a, m = v - 2 * e > .1, v + 2 * e < .6
    return 'FOR' if v + 2 * e < -.1 else 'PAST+' if a and m else 'REM' if a else 'MIR' if m else '?'
def new(d):      # proposed rule on straight lines; the error at any border h follows from the stored ones (a curve of second degree in h)
    H = np.array([-.1, 0, .1, .5, .6]); num = d['dif'] - H * d['sum']; z = np.array([d['z%+.2f' % h] for h in H]); ok = abs(z) > .3
    if d['sum'] <= 0: return '?'
    c = (np.sum([((n / k)**2 - d['edif']**2 - h * h * d['esum']**2) * h for n, k, h in zip(num[ok], z[ok], H[ok])]) / np.sum(H[ok]**2)) if ok.any() else 0.
    t = lambda h: (d['dif'] - h * d['sum']) / np.sqrt(max(d['edif']**2 + h * h * d['esum']**2 + h * c, 1e-9) + (.05 * d['sum'])**2)
    return 'FOR' if t(-.1) < -2 else 'REM' if t(1/3) > 2 else 'PAST+' if t(.1) > 2 else 'ALIKE' if t(-1/3) > 2 and t(1/3) < -2 else 'COMING' if t(.5) < -2 else '?'
sh = lambda w, K: ' '.join('%s %3d' % (k, round(100 * w.count(k) / len(w))) for k in K)
for w, D in R.items():
    g = lambda k: np.array([d[k] for d in D]); v, e = g('v'), g('e'); z = g('sum') / g('esum')
    print('%-27s n %d days %4d spells %3d sum/2 %.3f sd %.1f | lean median %+.2f scatter %.2f own error %.2f | off by >2 own errors %3d%% | sum<3 err %2d%% | all days %+.2f | OLD %s | NEW %s' % (w, len(D), g('n').mean(), g('spells').mean(), g('sum').mean(), g('sd').mean(),
        np.median(v), v.std(), np.median(e), round(100 * np.mean(abs(v - np.median(v)) > 2 * e)), round(100 * np.mean(z < 3)), g('vall').mean(), sh([old(a, b) for a, b in zip(v, e)], ('REM', 'PAST+', 'MIR', 'FOR', '?')), sh([new(d) for d in D], ('REM', 'PAST+', 'ALIKE', 'COMING', 'FOR', '?'))))
