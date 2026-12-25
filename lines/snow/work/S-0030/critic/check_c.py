"""S-0030 critic, statement C. Part 1: printed residuals of the founding record's own output. Part 2: invented stars and ruler."""
import numpy as np
from math import erfc, sqrt
k = 5/np.log(10); L = lambda z: 5*np.log10(1+np.asarray(z, float))
def fit(z, D, s):
    A = np.c_[np.ones(len(z)), L(z)]; W = np.diag(np.asarray(s, float)**-2); V = np.linalg.inv(A.T@W@A)
    return (V@A.T@W@D)[1], V[1, 1]**.5
print("1. Pantheon+, printed differences lamps minus ruler, errors of stars and ruler added in squares")
z = [.295, .510, .706, .934]; D = np.array([.021, -.065, -.014, .058]); s = np.hypot([.008, .016, .025, .109], [.021, .027, .023, .016])
print("   four points: e = %+.3f +- %.3f (printed -0.061 +- 0.060)" % fit(z, D, s))
print("   without 0.295: e = %+.3f +- %.3f;  without 0.510: e = %+.3f +- %.3f" % (*fit(z[1:], D[1:], s[1:]), *fit([z[0], *z[2:]], D[[0, 2, 3]], s[[0, 2, 3]])))
print("   printed there: with a fifth point at 1.321 e = +0.010 +- 0.047; Union3 +0.022 +- 0.044")
rng = np.random.default_rng(30); N = 20000
RZ = np.array([.295, .510, .706, .934, 1.321, 1.484]); RS = k*np.array([.0094, .0123, .0102, .0070, .0115, .0249])
def world(edges, num, sig, nodes=None):
    """returns ours (windows +-0.06 or straight line between nodes, four points) and theirs (smooth curve from 0.41, five points)"""
    if nodes is None:
        x = np.concatenate([a+(b-a)*(np.arange(n)+.5)/n for (a, b), n in zip(edges, num)]); s = np.full(len(x), sig)
        P = np.array([(abs(x-c) < .06)/max(1, (abs(x-c) < .06).sum()) for c in RZ[:4]])
    else:
        x = nodes; s = np.full(len(x), sig); P = np.zeros((4, len(x)))
        for i, c in enumerate(RZ[:4]): j = np.searchsorted(x, c); t = (c-x[j-1])/(x[j]-x[j-1]); P[i, j-1], P[i, j] = 1-t, t
    far = (x >= .41) & (x <= 1.58); Q = np.zeros((5, len(x)))
    B = np.c_[np.ones(far.sum()), x[far], x[far]**2]; Q[:, far] = np.c_[np.ones(5), RZ[1:], RZ[1:]**2]@np.linalg.pinv(B)
    def weights(M, idx):                       # linear estimator of e with full errors and a free constant
        Cv = M@np.diag(s**2)@M.T+np.diag(RS[idx]**2); A = np.c_[np.ones(len(idx)), L(RZ[idx])]; W = np.linalg.inv(Cv)
        return (np.linalg.inv(A.T@W@A)@A.T@W)[1]
    io, it = np.arange(4), np.arange(1, 6); wo, wt = weights(P, io), weights(Q, it)
    star = rng.normal(size=(N, len(x)))*s; rul = rng.normal(size=(N, 6))*RS
    return star@P.T@wo-rul[:, io]@wo, star@Q.T@wt-rul[:, it]@wt
print("\n2. Invented tables, no tilt in truth; the ruler points and stars in common are shared")
E = [(.235, .355), (.41, .45), (.45, .57), (.57, .646), (.646, .766), (.766, .874), (.874, .994), (.994, 1.17), (1.17, 1.47), (1.47, 1.58)]
pp = world(E, [291, 35, 95, 45, 55, 25, 2, 8, 12, 4], .155)
u = np.r_[np.arange(.05, .801, .05), .9, 1.0, 1.1, 1.25, 1.4, 1.55]
for name, (a, b), gaps in (("like Pantheon+", pp, (.131, .151)), ("like Union3, node error 0.030", world(None, None, .030, u), (.064, .084)), ("like Union3, node error 0.045", world(None, None, .045, u), (.064, .084))):
    d = b-a; print(f"   {name:30s} our error {a.std():.3f}, theirs {b.std():.3f}, correlation {np.corrcoef(a, b)[0, 1]:+.2f}, error of the difference {d.std():.3f};",
                   "; ".join(f"gap {g:.3f} or more: {100*np.mean(abs(d) >= g):.0f} %" for g in gaps))
print("\n3. The same by hand, if the correlation r is not known (Pantheon+, errors 0.060 and 0.065)")
for r in (0, .3, .5, .7):
    q = sqrt(.06**2+.065**2-2*r*.06*.065); print(f"   r = {r}: error {q:.3f}; 0.131: {100*erfc(.131/q/sqrt(2)):.0f} %, 0.151: {100*erfc(.151/q/sqrt(2)):.0f} %")
print("\n4. The fifth point worked back from the printed fits (value and error chosen so that e and its error come out as printed), then 0.295 left out")
from scipy.optimize import brentq
z5 = z+[1.321]
s5 = brentq(lambda q: fit(z5, np.r_[D, 0], np.r_[s, q])[1]-.047, .02, .5)
d5 = brentq(lambda d: fit(z5, np.r_[D, d], np.r_[s, s5])[0]-.010, -1, 1)
A = np.c_[np.ones(5), L(z5)]; y = np.r_[D, d5]; t = np.r_[s, s5]; m = (y/t**2).sum()/(t**-2.).sum()
print(f"   Pantheon+: difference at 1.321 {d5:+.3f} +- {s5:.3f}; chi-square of the five {(((y-m)/t)**2).sum():.1f} (printed 8.05)")
print("   0.510 to 1.321: e = %+.3f +- %.3f (Das and others, 0.510 to 1.484: +0.07 +- 0.06 or +0.09 +- 0.07)" % fit(z5[1:], y[1:], t[1:]))
