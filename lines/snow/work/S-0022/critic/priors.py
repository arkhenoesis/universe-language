"""The hiding is done by the orbit fit. How large must the false orbit be, and what if the orbit is known beforehand?
Knowledge of the orbit beforehand is INVENTED: position, speed, push. White noise of the size of model C."""
import model; model.RTOL = 1e-13
from model import *
from search import best, t
AU = 1.495978707e8                        # km
def rng(s):
    y = orbit(s); d = y[:, :3] - earth(s); n = d / np.linalg.norm(d, axis=1)[:, None]
    return np.stack([np.sum(n * y[:, 6 + 6 * i: 9 + 6 * i], 1) for i in range(NP)], 1)
P = 2 * rate(t, rng)[:, :10] * AU / DAY / 299792.458                  # two-way shift per unit (au, au/day, au/day^2)
unit = np.r_[[1 / AU] * 3, [DAY / AU / 1e3] * 3, [DAY ** 2 / AU / 1e3 * 1e-9] * 4]   # km, m/s, 1e-9 m/s^2
P = P * unit; sig = Fit(t, P).sig; g = 1 / 30.
def fisher(cols, prior):
    M = np.c_[P, np.stack(cols, 1)] / sig; A = M.T @ M; A[:10, :10] += np.diag(1 / prior ** 2)
    return A[10:, 10:] - A[10:, :10] @ np.linalg.solve(A[:10, :10], A[:10, 10:])
pr = lambda x, v, a: np.r_[[x] * 3, [v] * 3, [a] * 4]
print("known beforehand (one sigma)            | gamma error | alpha1, claim's pair, gamma free | largest share at 1 au within 2 sigma, |a| <= 1: 2.155+4.642 au, 2.155+10 au, 0.216+0.465+1.001 au")
one = lambda F, k=0: np.sqrt(np.linalg.inv(F)[k, k])
for nm, p in (("nothing", pr(1e9, 1e9, 1e9)), ("1000 km, 1 m/s, 1e-9 m/s2", pr(1e3, 1, 1)), ("100 km, 0.1 m/s, 1e-10 m/s2", pr(100, .1, .1)), ("10 km, 0.01 m/s, 1e-11 m/s2", pr(10, .01, .01)), ("all exact", pr(1e-6, 1e-9, 1e-9))):
    S = {L: signal(t, L) for L in (.11, 10., 2.155, 4.642, .216, .465, 1.001)}; c = f(1.6*RS/.11) / f(1.6*RS/10); S0 = signal(t, np.inf)
    sh = [best(fisher([S[L] for L in Ls], p), f(1 / np.array(Ls)))[0] for Ls in ((2.155, 4.642), (2.155, 10.), (.216, .465, 1.001))]
    print(f"{nm:39s} | {2*one(fisher([S0], p)):.1e}     | {one(fisher([S[.11] - c * S[10.], S0], p)):.1e}                          | " + ", ".join(f"{x:.1e}" for x in sh))
