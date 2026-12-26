"""Closed test: Grand Canyon gauges, October 2007 to 2026, miles 87, 166, 226 below Lees Ferry (dam at -15, salt springs at 61).
One number: the mile x0 where the straight line 'gap against mile' reaches zero.
Errors of one gauge: from canyon.txt (0.09 d with 68 blocks, 0.39 d with 16), scaled to the blocks of 2007-2026 and to today's weaker
weekly wave (0.044 against 0.064). The dam's own small mark (0.0012 against 0.005) moves all gaps by the same unknown step, up to 0.27 d."""
import numpy as np
r = np.random.default_rng(3); T = 20000; m = np.array([87., 166., 226.])
k = .064 / .044; se = np.array([.09 * (68/230)**.5, .39 * (16/170)**.5, .39 * (16/230)**.5]) * k
print("errors of the gaps (days):", se.round(2)); W = 1 / se**2
def fit(g):
    xm = (W*m).sum()/W.sum(); gm = (g*W).sum(1)/W.sum(); b = (W*(m-xm)*(g-gm[:, None])).sum(1)/(W*(m-xm)**2).sum()
    return xm - gm/b, b, (1/(W*(m-xm)**2).sum())**.5
for name, x, s in (("salt springs, mile 61", 61, 1), ("dam, mile -15", -15, 1), ("thins on the spot, no gap", 0, 0)):
    for step in (0, 1):
        sl = s * r.uniform(.009, .017, (T, 1)); d = step * np.arctan(.24*np.sin(p := r.uniform(0, 6.283, (T, 1))) / (1 + .24*np.cos(p))) * 7/6.283
        x0, b, sb = fit(sl * (m - x) + d + r.normal(0, 1, (T, 3)) * se); up = b > 3 * sb
        print(f"{name:27s} step {step}: slope seen {up.mean():.2f}; then 'springs' (x0 30..90) {(up&(x0>30)&(x0<90)).mean():.3f}, 'dam' (x0 -50..15) {(up&(x0>-50)&(x0<15)).mean():.3f}; middle x0 {np.median(x0[up]) if up.mean()>.01 else np.nan:.0f}, half width {np.subtract(*np.quantile(x0[up],[.84,.16]))/2 if up.mean()>.01 else np.nan:.0f} miles")
