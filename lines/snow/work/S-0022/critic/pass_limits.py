"""Limits on alpha1 of the claim's pair (0.11 and 10 au, tuned at 1.6 solar radii) in milder and harsher models."""
from model import *
t = times(); b, l1, l2 = path(t); i = np.argmin(b)
print(f"closest: {b.min()/RS:.2f} Rsun, at 15 days {b[-1]/RS:.1f}; ends of path {l1[i]:.2f}, {l2[i]:.2f} au; peak shift {np.abs(signal(t,np.inf)).max():.2e}; points {len(t)}")
bc = 1.6 * RS; c = f(bc / .11) / f(bc / 10); print(f"alpha2/alpha1 = {-c:.4f}; share at 1 au = {f(1/.11)-c*f(.1):.3f} alpha1")
print("1. finite ends: ratio of Yukawa to plain shift, true path against x K1(x)")
tt = np.array([-14.9, -10, -5, -2, -1, -.5, .5, 1, 2, 5, 10, 14.9]); bb = path(tt)[0]
for L in (.11, 10.): print(f"  range {L:5.2f}: path ", np.round(signal(tt, L) / signal(tt, np.inf), 4), "\n               xK1  ", np.round(f(bb / L), 4))
def pair(t): return signal(t, .11) - c * signal(t, 10.)
def poly(t, n): return np.polynomial.legendre.legvander(t / 15, n - 1)
def day(t): return np.c_[np.sin(2*np.pi*t), np.cos(2*np.pi*t), np.sin(2*np.pi*t)*t/15, np.cos(2*np.pi*t)*t/15]
def year(t): return np.c_[np.sin(nE*t), np.cos(nE*t)]
def passes(t, n): d = np.round(t); return np.concatenate([np.stack([(d == k) * (t - k) ** j for k in np.unique(d)], 1) for j in range(n)], 1)
print("\n2. one-sigma limits. noise scaled so that gamma alone gives 2.3e-5 in the SAME model, but for the last column")
print("last column: white noise held at the size of the state-vector model; bias: shift of the fitted share when alpha1 = 1")
print(f"{'model':46s} noise   | pair alone | +gamma  | all three free | bias of share | left over rms (alpha1=1) | noise rms | fixed noise, all free")
base = None; T0 = t
def row(name, t, N, kind="white"):
    global base
    F = Fit(t, N, kind); p, g, y1, y2 = F.col(pair(t)), F.g, F.col(signal(t, .11)), F.col(signal(t, 10.))
    if base is None and name.startswith("B"): base = F.sig
    left = pair(t); M = np.c_[N, F.S0] if N is not None else F.S0[:, None]; M = M / np.linalg.norm(M, axis=0); left = left - M @ np.linalg.lstsq(M, left, rcond=1e-13)[0]
    fx = ""
    if base and kind == "white": H = Fit(t, N, kind, scale=base); fx = f"{err([H.col(signal(t,.11)), H.col(signal(t,10.)), H.g]):.1e} (gamma {2*H.share:.1e})"
    print(f"{name:46s} {kind:7s} | {err([p]):.1e}    | {err([p, g]):.1e} | {err([y1, y2, g]):.1e}        | {p @ g / (g @ g):+.3f}        | {left.std():.1e}                 | {F.sig*np.sqrt(np.diag(noise(t,kind)).mean()):.1e}   | {fx}", flush=True)
full = lambda t: partials(t)
row("A  nothing free", t, None)
row("B  state vector (6)", t, full(t)[:, :6])
row("C  state, three pushes, sun push", t, full(t)[:, :10])
row("D  C, growing pushes", t, full(t))
row("E  D, 4 daily, 2 yearly terms", t, np.c_[full(t), day(t), year(t)])
for k in ("flicker", "walk"): row("C", t, full(t)[:, :10], k); row("E", t, np.c_[full(t), day(t), year(t)], k)
row("F  E, free constant in each daily pass", t, np.c_[full(t), day(t), year(t), passes(t, 1)])
row("F", t, np.c_[full(t), day(t), year(t), passes(t, 1)], "walk")
row("G  E, free constant and slope in each pass", t, np.c_[full(t), day(t), year(t), passes(t, 2)])
row("H  E, constant, slope, curve in each pass", t, np.c_[full(t), day(t), year(t), passes(t, 3)])
for nm, kw in (("E  every second day", dict(every=2)), ("E  middle day left out", dict(skip=.6)), ("E  middle five days left out", dict(skip=2.6)), ("E  only 5 days each side", dict(days=5.5)), ("E  only 2 days each side", dict(days=2.5))):
    s = times(**kw); row(nm, s, np.c_[full(s), day(s), year(s)])
s = times(every=2); row("F  every second day", s, np.c_[full(s), day(s), year(s), passes(s, 1)], "walk")
print("\nfree smooth curve instead of an orbit (polynomial with n terms): 'all three free'")
for n in (3, 8, 12, 16, 20, 24, 28): row(f"P  n = {n}", t, poly(t, n))
