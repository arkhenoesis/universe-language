"""Runs the package program once, unchanged, and logs every value of its random search.
Counts what the words 'undecided' cover: point values outside [m, M] that lie within the stated error."""
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'package'))
import try_to_break_it as t
log = []; orig = t.measure
def rec(s, w, h, p, q=((0,1,2,3),), n=6):
    r = orig(s, w, h, p, q, n); s = np.asarray(s)
    if s.max() > s.min(): log.append((s.min(), s.max(), n, r[0][0], r[0][1]))
    return r
if not t.trust(): sys.exit(1)
t.yours(); t.measure = rec; t.search()
low = high = und = tot = 0; rel = []; out = []
for m, M, n, v, e in log:
    if n != 2: continue
    tot += len(v); und += np.sum((v-e < m) | (v+e > M)); low += np.sum(v < m); high += np.sum(v > M)
    rel += list(e/v); out += list(np.maximum((m-v)/m, (v-M)/M)[(v < m) | (v > M)])
rel = np.array(rel)
print('\nLOG of the search: values', tot, ' undecided', und, ' point value below m:', low, ' above M:', high)
print('stated error / v: median %.1e, 90%% %.1e, largest %.1e' % (np.median(rel), np.quantile(rel, .9), rel.max()))
if out: print('largest distance outside, relative: %.1e' % max(out))
