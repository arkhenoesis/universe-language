"""Does the result move when the integrator and the step of the time derivative change?"""
import model; from model import *
t = times(); d = np.round(t); c = f(1.6 * RS / .11) / f(1.6 * RS / 10)
ps = lambda n: np.concatenate([np.stack([(d == k) * (t - k) ** j for k in np.unique(d)], 1) for j in range(n)], 1)
r0_ = model.rate
for tol, h in ((1e-11, 2e-3), (1e-13, 2e-3), (1e-13, 5e-3)):
    model.RTOL = tol; model.CACHE.clear(); model.rate = lambda a, g, h=h: r0_(a, g, h)
    N = model.partials(t); y1, y2 = model.signal(t, .11), model.signal(t, 10.)
    for nm, M in (("C", N[:, :10]), ("F-like", np.c_[N, ps(1)]), ("G-like", np.c_[N, ps(2)]), ("H-like", np.c_[N, ps(3)])):
        F = Fit(t, M); print(tol, h, nm, f"{err([F.col(y1), F.col(y2), F.g]):.2e}", flush=True)
