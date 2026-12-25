"""Which two or three photon-only terms does the whole pass not see? Ranges from the Sun's radius to 10 au (and to 30 au).
For each choice: largest share of the light bending at 1 au, with every strength at most 1, that stays within two sigma."""
from model import *
from itertools import combinations, product
t = times(); P = partials(t)
day = np.c_[np.sin(2*np.pi*t), np.cos(2*np.pi*t), np.sin(2*np.pi*t)*t/15, np.cos(2*np.pi*t)*t/15, np.sin(nE*t), np.cos(nE*t)]
d = np.round(t); ps = np.stack([d == k for k in np.unique(d)], 1) * 1.
MOD = {"A white": (np.zeros((len(t), 0)), "white"), "C white": (P[:, :10], "white"), "E walk": (np.c_[P, day], "walk"), "F walk": (np.c_[P, day, ps], "walk")}
G = np.r_[np.geomspace(RS, 10, 21), np.geomspace(10, 30, 5)[1:]]
RAW = [signal(t, L) for L in G]; s1 = f(1 / G)
def best(F, s, cap=1., k=2.):           # max s.a with a'Fa <= k^2 and |a| <= cap: try every set of strengths at the cap
    n = len(s); top = (0, None)
    for fix in product((0, 1, -1), repeat=n):
        fix = np.array(fix, float) * cap; B = fix == 0; A = ~B; a = fix.copy(); room = k * k
        if B.any():
            FB = F[np.ix_(B, B)]; q = F[np.ix_(B, A)] @ fix[A]; m = -np.linalg.solve(FB, q); room -= fix[A] @ F[np.ix_(A, A)] @ fix[A] + q @ m
            v = np.linalg.solve(FB, s[B])
            if room < 0 or s[B] @ v <= 0: continue
            a[B] = m + v * np.sqrt(room / (s[B] @ v))
        elif fix @ F @ fix > room: continue
        if np.all(np.abs(a) <= cap * (1 + 1e-9)) and s @ a > top[0]: top = (s @ a, a)
    return top
def unl(F, s):                          # nan where the matrix is singular to rounding
    q = s @ np.linalg.solve(F, s); return 2 * np.sqrt(q) if q > 0 and np.linalg.cond(F) < 1e12 else -1.
if __name__ == "__main__":
    print("point rule of the founding record (one distance only, 3.3e-5) lets a pair through whatever its strength. Whole pass:")
    for name, (N, kind) in MOD.items():
        F = Fit(t, N, kind); Y = np.stack([F.col(x) for x in RAW], 1); A = Y.T @ Y
        for hi, lab in ((21, "to 10 au"), (25, "to 30 au")):
            for n in (1, 2, 3):
                if n == 3 and hi == 25: combos = [c for c in combinations(range(25), 3) if c[0] >= 8]
                else: combos = combinations(range(hi), n)
                R = []
                for c in combos:
                    c = list(c); M = A[np.ix_(c, c)]
                    try: R.append((*best(M, s1[c]), *best(M, s1[c], .1)[:1], unl(M, s1[c]), c))
                    except np.linalg.LinAlgError: pass
                top = max(R, key=lambda x: x[0]); u = max(R, key=lambda x: x[3])
                print(f"{name:8s} {lab}, {n} terms: |a|<=1: share at 1 au {top[0]:.2e}, ranges {np.round(G[top[4]],3)}, strengths {np.round(top[1],3)} | |a|<=0.1: {max(R,key=lambda x:x[2])[2]:.1e} | no cap (well-conditioned only): {u[3]:.1e} at {np.round(G[u[4]],2)}", flush=True)
    # the pair tuned to vanish at other distances
    print("\npair 0.11 and 10 au tuned to vanish at b*: one-sigma limit on alpha1, and what a fit of gamma alone would report for alpha1 = 1")
    for name, (N, kind) in MOD.items():
        F = Fit(t, N, kind); y1, y2 = F.col(signal(t, .11)), F.col(signal(t, 10.))
        for bs in (1.6, 2, 3, 5, 10, 20, 40):
            c = f(bs * RS / .11) / f(bs * RS / 10); p = y1 - c * y2; print(f"  {name}: b* = {bs:4.1f} | {err([p]):.1e} | {err([p, F.g]):.1e} | {p @ F.g / (F.g @ F.g):+.4f}")
