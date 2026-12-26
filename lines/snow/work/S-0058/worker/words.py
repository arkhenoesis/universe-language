"""S-0058, choice only: how often would each word come, if the true ratio Tue-Thu / Sat-Mon were f? Noise: thunder of the 23 unused summers under false weeks of 6 and 8 days
(free start in each summer); the real day of the week is not used. usage: python3 -I words.py MATERIAL OUTFOLDER"""
import sys, runpy, io, contextlib
import site; sys.path.append(site.getusersitepackages()); import numpy as np
M, OUT = sys.argv[1:3]; sys.argv = ["week.py", "none", M, OUT]; g = runpy.run_path(OUT + "/week.py"); a = g["ratio"](g["S"][g["I"](g["TE"])]); rng = np.random.default_rng(61); d = np.arange(92)[None]; n = 4000
def world(P, f, sd=0., half=0.):
    """f on the three middle days, 1 on the three opposite; sd: f differs by summer; half: share of a day's thunder that is written on the next day"""
    v = []
    for _ in range(n):
        l = (d + rng.integers(0, P, (len(a), 1))) % P; h = np.exp(np.log(f) + sd * rng.standard_normal((len(a), 1))); w = np.where(l < 3, h, np.where((l >= P // 2) & (l < P // 2 + 3), 1., np.sqrt(h)))
        if half: w = (1 - half) * w + half * np.roll(w, 1, 1)
        x = a * w; v.append(np.log(x[l < 3].mean() / x[(l >= P // 2) & (l < P // 2 + 3)].mean()))
    return np.array(v)
z = {P: world(P, 1.) for P in (6, 8)}; b = max(np.quantile(z[P], .95) for P in z); print("border that 95 of 100 worlds without a cycle stay under: R %.3f" % np.exp(b)); hi, lo = max(b, np.log(1.06)), np.log(1.03)
print("SEEN AGAIN: R at least %.3f | NOT SEEN AGAIN: R under 1.03 | else CANNOT TELL\ntrue ratio | false week 6: seen, cannot tell, not seen | false week 8: the same" % np.exp(hi))
for t, k in [("%.2f" % f, dict(f=f)) for f in (1., 1.03, 1.06, 1.09, 1.13, 1.16)] + [("1.13, differs by summer (sd 0.15)", dict(f=1.13, sd=.15)), ("1.13, half of it a day later", dict(f=1.13, half=.5)), ("1.13, all of it a day later", dict(f=1.13, half=1.)), ("1.09, half of it a day later", dict(f=1.09, half=.5))]:
    print("%-34s" % t, *["| %.2f %.2f %.2f" % ((v >= hi).mean(), ((v < hi) & (v >= lo)).mean(), (v < lo).mean()) for v in (world(P, **k) for P in (6, 8))])
w = np.array([.972, 1.026, 1.022, 1.096, 1.076, .928, .880])  # printed years, from printed.txt, Monday first
R = lambda s: np.roll(w, -s)[1:4].mean() / np.roll(w, -s)[[5, 6, 0]].mean(); print("printed years, clock moved: thunder written a day too late %.3f, half a day %.3f; as it is %.3f; half a day too early %.3f, a day %.3f" % (R(1), (R(1) * R(0)) ** .5, R(0), (R(0) * R(-1)) ** .5, R(-1)))
