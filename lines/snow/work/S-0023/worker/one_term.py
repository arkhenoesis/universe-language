"""S-0023, main worker. Candidates b and c: Cassini read as one distance (clm-5mchabqp, clm-pcztkm8w) against the whole pass. No data.
Passes, noise and orbit terms as in S-0022/orchestrator/real_passes.py. Question: a fit of gamma alone gives A * response(range); one distance says response = x K1(x) at 1.6 Sun radii."""
import numpy as np
from scipy.special import k1
R, day = 215.03, 86400.; GM = 4.925491e-6; c = 299792458.; g = lambda b, L: (b / (L * R)) * k1(b / (L * R)); rate = np.radians(.953) * 7.43 / 8.43 * R
free = [d for d in range(-15, 17) if d not in (-3, -2, -1)]; Ls = [1 / R, .01, .02, .05, .1, .3, 1, 3, 10, 30]
res = {0: [], 1: []}; left = {0: [], 1: []}
for seed in range(40):
    rng = np.random.default_rng(seed); days = np.sort(rng.choice(free, 18, replace=False)); t = np.concatenate([d + rng.uniform(0, .05) + np.arange(0, 28800, 300) / day for d in days])
    b = np.hypot(1.6, rate * t); s = 4 * GM * c * rate**2 * t / b**2 / day; u, w = t / 16, 2 * np.pi * t
    P = [u**0, u, u**2, u**3, np.sin(w), np.cos(w)]; P2 = P + [u * np.sin(w), u * np.cos(w), np.sin(2 * w), np.cos(2 * w), u**4, u**5]
    for m, p in enumerate((P, P2)):
        Q, _ = np.linalg.qr(np.c_[tuple(p)]); pr = lambda x: x - Q @ (Q.T @ x); z = pr(s); res[m].append([z @ pr(s * g(b, L)) / (z @ z) for L in Ls])
        # two terms, any strengths: largest share at 1 au within two sigma, and with a Hipparcos-like cap of 0.6 percent
        out = []
        for i in range(3, 10):
            for j in range(i + 1, 10):
                M = np.c_[pr(s * g(b, Ls[i])), pr(s * g(b, Ls[j]))] / 2.2e-6; C = np.linalg.inv(M.T @ M); v = np.array([g(R, Ls[i]), g(R, Ls[j])]); out.append((2 * np.sqrt(v @ C @ v), Ls[i], Ls[j]))
        left[m].append(max(out))
print("range (au) | one distance says | whole pass, 6 orbit terms: min..max over 40 ways | 12 terms | share at 1 au of a term of strength 1")
for k, L in enumerate(Ls):
    a, q = np.array(res[0])[:, k], np.array(res[1])[:, k]; print(f"{L:.4f} | {g(1.6, L):.3f} | {a.min():.3f}..{a.max():.3f} | {q.min():.3f}..{q.max():.3f} | {g(R, L):.2e}")
for m in (0, 1): x = np.array([l[0] for l in left[m]]); print(("6", "12")[m], "orbit terms: two terms of any strength, largest share at 1 au within two sigma:", f"{x.min():.3f}..{x.max():.3f}", "ranges", left[m][0][1:])
