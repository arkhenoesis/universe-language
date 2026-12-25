"""S-0022, lead: can Cassini's whole pass behind the Sun see two photon-only terms that cancel at its closest distance? No data, only geometry.
Two-way Doppler shift goes like f(b) (db/dt)/b; a Yukawa term of range L adds f = (b/L) K1(b/L). Terms tuned to cancel at b0.
Noise: even, one free size, set so that a fit of gamma alone gives the published accuracy 2.3e-5 (Bertotti and others 2003, from memory).
Geometry (from memory, June to July 2002): b0 = 1.6 Sun radii, spacecraft at 7.43 au, 0.95 degrees a day, 15 days each side. The true pass had gaps."""
import numpy as np
from scipy.special import k1
R = 215.03; b0 = 1.6; rate = np.radians(.953) * 7.43 / 8.43 * R; g = lambda b, L: (b / (L * R)) * k1(b / (L * R))
def limits(days, drift, gap=0., l1=.11, l2=10.):
    t = np.arange(-days, days, 1 / 48); t = t[np.abs(t) >= gap]; b = np.hypot(b0, rate * t); s = rate ** 2 * t / b ** 2          # (db/dt)/b
    P = np.polynomial.legendre.legvander(t / days, drift - 1) if drift else np.empty((len(t), 0))
    def sig(cols, k=0): M = np.c_[tuple(cols) + (P,)]; n = np.linalg.norm(M, axis=0); return np.sqrt(np.linalg.inv((M / n).T @ (M / n))[k, k]) / n[k]
    noise = 2.3e-5 / sig([s]); c = g(b0, l1) / g(b0, l2); tuned = s * (g(b, l1) - c * g(b, l2))
    return noise * sig([tuned]), noise * sig([tuned, s]), noise * sig([s * g(b, l1), s * g(b, l2)])
print("one-sigma limit on the strength alpha1 of the tuned pair (0.11 au and 10 au):")
print("days each side, free drift terms | pair alone | gamma free too | both strengths free, not tuned")
for days, drift, gap in ((15, 0, 0), (15, 3, 0), (15, 8, 0), (5, 3, 0), (1, 1, 0), (15, 3, 1), (15, 8, 1)):
    print(f"{days:3d} {drift} {'middle day left out' if gap else ' ' * 19} | " + " | ".join(f"{x:.1e}" for x in limits(days, drift, gap)))
b = np.array([1.6, 5, 10, 20, 47]); c = g(b0, .11) / g(b0, 10); print("what is left of the pair, in units of alpha1, at b =", b, ":", np.round(g(b, .11) - c * g(b, 10), 3), "| deflection far out, near 1 au:", np.round(-c * g(.9 * R, 10.) + g(.9 * R, .11), 2))
