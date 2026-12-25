"""Pairs and threes that the whole pass does not see: map over the shorter range, and a second look with finer numerics."""
import model; model.RTOL = 1e-13
from model import *
from search import MOD, best, t
sg = {}
def S(L): return sg.setdefault(L, signal(t, L))
print("two terms, longer range 10 au: largest share at 1 au within two sigma, every strength at most 1 (strengths)")
fits = {k: Fit(t, *v) for k, v in MOD.items()}
print("shorter range, au | " + " | ".join(fits))
for L in (.0047, .11, .22, .5, 1., 1.5, 2., 3., 5., 7.):
    out = []
    for F in fits.values():
        Y = np.stack([F.col(S(L)), F.col(S(10.))], 1); v, a = best(Y.T @ Y, f(1 / np.array([L, 10.]))); out.append(f"{v:.1e} ({a[0]:+.3f}, {a[1]:+.3f})")
    print(f"{L:7.4f} | " + " | ".join(out))
print("\nnamed combinations: share at 1 au; misfit in sigma (all data points together) for each model; rms left of the shift after the fit")
for Ls, a in (((.11, 10.), (1, -f(1.6*RS/.11)/f(1.6*RS/10))), ((2.155, 4.642), (-.421, .421)), ((2.155, 10.), (-1, 1)), ((.216, .465, 1.001), (.1132, -.6191, .5059)), ((.1, .465, 10.), (.048, -1, .952))):
    a = np.array(a, float); x = sum(q * S(L) for q, L in zip(a, Ls)); sh = a @ f(1 / np.array(Ls)); r = []
    for F in fits.values(): r.append(f"{np.linalg.norm(F.col(x)):.3g}")
    N = MOD["C white"][0]; M = N / np.linalg.norm(N, axis=0); left = x - M @ np.linalg.lstsq(M, x, rcond=1e-13)[0]
    print(Ls, np.round(a, 4), f"share {sh:+.3f} | " + " | ".join(r) + f" | raw {x.std():.1e} left {left.std():.1e}, noise {fits['C white'].sig:.1e}")
b = np.array([1.6, 5, 10, 20, 47]) * RS
print("\nwhat is left of -0.421/+0.421 at 2.155/4.642 au, at 1.6, 5, 10, 20, 47 Rsun:", np.round(.421 * (f(b / 4.642) - f(b / 2.155)), 6))
