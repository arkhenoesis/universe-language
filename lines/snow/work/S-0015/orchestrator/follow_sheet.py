"""Follow-up of the one sheet that the critic saw outside by 2e-5 when the strip was cut short (lead, S-0015).
The same 25 sheets "worse spot" and 25 "thin bridge" (the critic's solver and start number) for several lengths H of the strip and several grids.
Slack below 0 = outside. If the cut ends make it, the slack must turn positive when H grows; if the grid makes it, when n grows."""
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../critic'))
import strip_fem as f
K = f.K
def setup(H): f.H = H; f.even.clear(); f.rng = np.random.default_rng(3)
def sheets():
    out = {}
    for kind in ('mixed', 'two values', 'better spot', 'worse spot', 'thin bridge'):
        for i in range(25):
            c = 10**f.rng.uniform(.5, 5); s = f.sheet(kind, c); x2, x4 = (f.rng.integers(-2*K, 2*K+1)/K for _ in range(2)); out[kind, i] = (s, x2, x4)
    return out
def slack(z, n): r = f.ratio(*z, n); return min(np.log(r/z[0].min()), np.log(z[0].max()/r))
setup(3); S3 = {k: slack(z, 3) for k, z in sheets().items() if k[0] in ('worse spot', 'thin bridge')}
bad = [k for k, v in S3.items() if v < 1e-6]; print('sheets below or at a bound for H = 3, coarse grid:', bad)
for k in bad:
    for H in (2.5, 3, 4, 6, 8):
        if H == 2.5: continue
        setup(H); z = sheets()[k]; print(k, 'H =', H, ' x2, x4 = %.2f %.2f' % z[1:], ' grids 3, 8, 16:', *('%+.2e' % slack(z, n) for n in (3, 8, 16)), flush=True)
