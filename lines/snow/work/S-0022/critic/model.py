"""S-0022, critic: own model of the Cassini pass. No data, invented noise only. Geometry from memory (June to July 2002).
Light delay, one way: (GM/c^3)(1+gamma) * INT dl/r [1 + alpha exp(-r/L)], from station to spacecraft, finite ends.
With l = b sinh(u) the integral is INT exp(-b cosh(u)/L) du; the Doppler shift is its time derivative.
Orbit partials: 3-D two-body motion, variational equations, station turning with the Earth."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import k1
RS = 6.957e8 / 1.495978707e11; GM = 0.01720209895 ** 2; TSUN = 4.925490947e-6; DAY = 86400.
SHARE = 2.3e-5 / 2                      # one sigma: gamma - 1 = 2 x share of the whole light effect
f = lambda x: x * k1(x)
KM = DAY / 1.495978707e8
nE = 0.01720209895
r0, vr, w = 7.43, 5.5 * KM, np.radians(0.9856 - 0.953)
def earth(t):                           # Sun at 0, conjunction at t = 0; station at latitude 35 degrees, axis tilted
    a = np.pi + nE * t; E = np.c_[np.cos(a), np.sin(a), 0 * t]
    h = 2 * np.pi * 1.0027379 * t; ce, se = np.cos(.4091), np.sin(.4091); Re = 6378.1 / 1.495978707e8
    q = np.c_[np.cos(.61) * np.cos(h), np.cos(.61) * np.sin(h), 0 * t + np.sin(.61)] * Re
    return E + np.c_[q[:, 0], q[:, 1] * ce + q[:, 2] * se, -q[:, 1] * se + q[:, 2] * ce]
z0 = 1.6 * RS * (1 + r0)                # height of the spacecraft that gives 1.6 solar radii at closest approach
def rhs(t, y):
    r = y[:3]; d = np.linalg.norm(r); out = [y[3:6], -GM * r / d ** 3]; G = -GM * (np.eye(3) / d ** 3 - 3 * np.outer(r, r) / d ** 5)
    e = r / d; k = np.array([0, 0, 1.]); tr = np.cross(k, e)
    push = [None] * 6 + [e, tr, k, e * (r0 / d) ** 2 * 1.0, e * t / 15, e * (t / 15) ** 2]
    for i, p in enumerate(push):
        x = y[6 + 6 * i: 12 + 6 * i]; out += [x[3:], G @ x[:3] + (p if p is not None else 0)]
    return np.concatenate(out)
NP = 12; RTOL = 1e-11
CACHE = {}
def orbit(t):
    key = t.tobytes()
    if key not in CACHE: CACHE[key] = orbit_(t)
    return CACHE[key]
def orbit_(t):
    y0 = np.zeros(6 + 6 * NP); y0[:6] = [r0, 0, z0, vr, w * r0, 0]
    for i in range(6): y0[6 + 6 * i + i] = 1
    out = np.empty((len(t), len(y0)))
    for s in (1, -1):
        m = t * s >= 0; o = np.argsort(s * t[m]); idx = np.where(m)[0][o]
        out[idx] = solve_ivp(rhs, (0, s * 16), y0, method="DOP853", t_eval=t[idx], rtol=RTOL, atol=RTOL / 1e3).y.T
    return out
def rate(t, fun, h=2e-3):               # five-point time derivative
    return (8 * (fun(t + h) - fun(t - h)) - (fun(t + 2 * h) - fun(t - 2 * h))) / (12 * h)
def path(t):
    r = orbit(t)[:, :3]; e = earth(t); d = r - e; D = np.linalg.norm(d, axis=1); n = d / D[:, None]
    l1 = np.sum(e * n, 1); l2 = l1 + D; b = np.linalg.norm(e - l1[:, None] * n, axis=1); return b, l1, l2
gx, gw = np.polynomial.legendre.leggauss(120)
def delay(t, L):
    b, l1, l2 = path(t); u1, u2 = np.arcsinh(l1 / b), np.arcsinh(l2 / b)
    if np.isinf(L): return u2 - u1
    u = (u1 + u2)[:, None] / 2 + (u2 - u1)[:, None] / 2 * gx
    return (u2 - u1) / 2 * (np.exp(-b[:, None] * np.cosh(u) / L) @ gw)
def signal(t, L): return 4 * TSUN / DAY * rate(t, lambda s: delay(s, L))     # two-way shift dnu/nu for share or alpha = 1
def partials(t):
    def rng(s):
        y = orbit(s); d = y[:, :3] - earth(s); n = d / np.linalg.norm(d, axis=1)[:, None]
        return np.stack([np.sum(n * y[:, 6 + 6 * i: 9 + 6 * i], 1) for i in range(NP)], 1)
    P = rate(t, rng); return P / np.linalg.norm(P, axis=0)
def times(step=1 / 96, hours=8., days=15, skip=0, every=1):
    t = np.arange(-days, days, step) + step / 2; d = np.round(t); ok = (np.abs(t - d) < hours / 48) & (np.abs(t) >= skip) & (d % every == 0)
    return t[ok]
def noise(t, kind):
    T = np.abs(t[:, None] - t[None])
    I = np.eye(len(t))
    if kind == "white": return I
    if kind == "flicker": return .1 * I + sum(np.exp(-T / tau) for tau in np.geomspace(.03, 30, 10)) / 10
    if kind == "walk": return .1 * I + .5 * (np.abs(t)[:, None] + np.abs(t)[None] - T)
class Fit:
    """whiten, take the free nuisance columns out, scale the noise so that gamma alone comes out as published"""
    def __init__(s, t, N, kind="white", scale=None):
        s.t = t; s.W = np.linalg.inv(np.linalg.cholesky(noise(t, kind)))
        s.S0 = signal(t, np.inf)
        if N is not None and N.shape[1]:
            M = s.W @ (N / np.linalg.norm(N, axis=0)); U, sv, _ = np.linalg.svd(M / np.linalg.norm(M, axis=0), full_matrices=False); s.Q = U[:, sv > 1e-11 * sv[0]]
        else: s.Q = np.zeros((len(t), 0))
        g = s.pre(s.S0); s.sig = SHARE * np.linalg.norm(g) if scale is None else scale; s.g = g / s.sig
        s.share = 1 / np.linalg.norm(s.g)
    def pre(s, x): y = s.W @ x; y = y - s.Q @ (s.Q.T @ y); return y - s.Q @ (s.Q.T @ y)
    def col(s, x): return s.pre(x) / s.sig
def err(cols, k=0):
    M = np.c_[tuple(cols)]; n = np.linalg.norm(M, axis=0); C = np.linalg.pinv((M / n).T @ (M / n), rcond=1e-14); return np.sqrt(C[k, k]) / n[k]
