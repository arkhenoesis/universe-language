"""How far can a REAL two-level world move after doing a step twice, if the step may lose something and spares its answer only to eps?
States: disk (x, z). Step: any affine map of the disk into itself (this contains every step of a real two-level world, also with hidden partners).
eps: largest change of z over all states, and, looser, over the two sharp answers only. Lead, S-0019; invented numbers, no data."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(3)
A = np.linspace(0, 2 * np.pi, 241)[:-1]; S = np.c_[np.cos(A), np.sin(A)]
def far(p):                                   # largest distance after two times
    M, c = p[:4].reshape(2, 2), p[4:]; T = lambda s: s @ M.T + c
    return np.linalg.norm(T(T(S)) - S, axis=1).max()
def slack(p, eps, poles):
    M, c = p[:4].reshape(2, 2), p[4:]; Y = S @ M.T + c
    dz = np.abs(Y[:, 1] - S[:, 1]); dz = dz[[60, 180]] if poles else dz
    return np.r_[1 - np.linalg.norm(Y, axis=1), eps - dz]
def best(eps, poles, n=60):
    top, arg = 0, None
    for k in range(n):
        s = rng.choice([-1, 0, 1]); p0 = np.r_[s * rng.uniform(.0, 1), rng.normal(0, .1), rng.normal(0, .05), 1 - rng.uniform(0, .05), rng.normal(0, .1), 0]
        r = minimize(lambda p: -far(p), p0, method="SLSQP", constraints={"type": "ineq", "fun": slack, "args": (eps, poles)}, options={"maxiter": 200, "ftol": 1e-9})
        if slack(r.x, eps, poles).min() > -1e-6 and -r.fun > top: top, arg = -r.fun, r.x
    return top, arg
if __name__ == "__main__":
    for poles in (False, True):
        for eps in (0, .001, .0155, .031, .1, .3):
            t, p = best(eps, poles); print("answer spared for", "the two sharp states only" if poles else "all states          ", f"eps {eps:6.4f}: farthest after two times {t:.3f}   map", np.round(p, 3))
