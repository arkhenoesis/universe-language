"""Numerical attack on the single steps of the proof (critic, S-0040).
Self-written; uses nothing from the checked folder. numpy only."""
import numpy as np
rng = np.random.default_rng(40)

# ---------- symmetric cones, all as Hermitian matrices ----------
# quaternionic 3x3 is embedded in complex 6x6
SX = [np.eye(2, dtype=complex), np.array([[1j, 0], [0, -1j]]),
      np.array([[0, 1], [-1, 0]], dtype=complex), np.array([[0, 1j], [1j, 0]])]

class Mat:
    """n x n Hermitian over R, C, H; pure = rank one projector, |pure| = 1; u = 1."""
    def __init__(s, n, d): s.n, s.d, s.name = n, d, f"{n}x{n} {'R C _ H'.split()[d-1]}"
    def pure(s):
        v = rng.normal(size=(s.n, s.d))
        return s.proj(v)
    def proj(s, v):
        v = v / np.linalg.norm(v)
        if s.d < 4:
            w = v[:, 0] + (1j * v[:, 1] if s.d == 2 else 0)
            return np.outer(w, np.conj(w))
        W = np.vstack([sum(v[i, a] * SX[a] for a in range(4)) for i in range(s.n)])
        return W @ W.conj().T
    @property
    def w(s): return 2. if s.d == 4 else 1.      # embedding doubles the trace
    def ip(s, a, b): return float(np.real(np.trace(a @ b))) / s.w
    def unit(s): return np.eye(s.n * (2 if s.d == 4 else 1), dtype=complex)
    def comp(s, e, x):                            # P_{e'} x
        q = s.unit() - e
        return q @ x @ q
    def off(s, f, x):                             # P_{T_f} x
        return x - s.comp(f, x) - f @ x @ f
    def dimM(s): return s.d * (s.n - 1)

def steps_matrix(m, N=4000):
    out = {}
    nrm = lambda a: np.sqrt(max(m.ip(a, a), 0))
    r1 = r5 = 0; r5 = np.inf; pur = 0; perp = 0; two = 0
    for _ in range(N):
        f = m.pure()
        g = m.pure(); d = g - f
        r1 = max(r1, nrm(d - m.off(f, d)) / nrm(d) ** 2)
        h = m.ip(f, g)
        if 1e-6 < h < 1 - 1e-6:
            r5 = min(r5, nrm(m.off(g, f)) / np.sqrt(h * (1 - h)))
        # Step 7: filter to e' keeps purity
        y = m.comp(f, g); ev = np.sort(np.linalg.eigvalsh(y))[::-1]
        pur = max(pur, abs(ev[int(m.w)]))
        # Step 6: common opposite of f and g (n = 3): the kernel of f + g
        ev = np.linalg.eigvalsh(f + g)
        two = max(two, abs(ev[0]))
    out["step1 max |(1-P_T)(g-f)|/|g-f|^2"] = r1
    out["step5 min |grad h|/sqrt(h(1-h))"] = r5
    out["step7 max second eigenvalue of P_e' f"] = pur
    out["step6 smallest eigenvalue of e+f (0 = common opposite)"] = two
    return out

print("== symmetric cones: constants must be finite, zeros must be zero")
for m in (Mat(3, 1), Mat(3, 2), Mat(3, 4), Mat(4, 2)):
    print(m.name, "dim M =", m.dimM())
    for k, v in steps_matrix(m).items(): print("   %-58s %.3g" % (k, v))

print("== mod 2 Betti numbers: M = FP^2, M_e' = FP^1; needed: equal for i < dim M")
for d, n in ((1, "R"), (2, "C"), (4, "H"), (8, "O")):
    P2 = [1 if i % d == 0 else 0 for i in range(2 * d + 1)]
    P1 = [1 if i % d == 0 else 0 for i in range(d + 1)] + [0] * d
    print("  ", n, all(P2[i] == P1[i] for i in range(2 * d)), "dim M' =", d, "< dim M =", 2 * d)

# ---------- ball cones and weighted sums ----------
print("== ball + ball with weights: c on each piece; then one ball with a tilted unit against (2)")
def ballpure(n, r):          # cone |x| <= x0, inner product r * Euclid, unit length
    v = rng.normal(size=n); v /= np.linalg.norm(v)
    return np.r_[1, v] / np.sqrt(2 * r)
for (n1, r1), (n2, r2) in [((2, 1.), (5, 3.)), ((1, 1.), (3, .2))]:
    c1 = {round(float(r1) * float(ballpure(n1, r1)[0]), 9) for _ in range(50)}   # u = (1,0) in each piece
    c2 = {round(float(r2) * float(ballpure(n2, r2)[0]), 9) for _ in range(50)}
    print("   c on piece 1:", c1, " piece 2:", c2, " (may differ between pieces)")
# a tilted unit inside one ball: (2) must fail
def margin(u, n, N=4000):    # min over f, of  lowest value of u - c(f) f  in the cone (>= 0 means inside)
    worst = np.inf
    for _ in range(N):
        f = ballpure(n, 1.); y = u - (u @ f) * f
        worst = min(worst, y[0] - np.linalg.norm(y[1:]))
    return worst
for t in (0, .01, .1, .3):
    u = np.zeros(4); u[0] = 1; u[1] = t
    print("   tilt %.2f: min margin of (2) = %.4f" % (t, margin(u, 3)))

# ---------- near misses ----------
print("== pentagon (self-dual, not perfect)")
k = np.arange(5) * 2 * np.pi / 5; s = np.sqrt(np.cos(np.pi / 5))
V = np.c_[s * 0 + np.ones(5) * s, np.cos(k), np.sin(k)]     # <v0, v2> = s^2 + cos(144 deg) = 0
V /= np.linalg.norm(V[0]); G = V @ V.T
print("   products >= 0:", G.min() > -1e-12, " zeros per corner:", int((abs(G[0]) < 1e-12).sum()))
u = np.array([1., 0, 0])
def P(B): Q, _ = np.linalg.qr(np.atleast_2d(B).T); return Q @ Q.T
incone = lambda x: (V @ x).min()                              # K = K*, so this decides
print("   (2) corners %.3g, edges %.3g" % (min(incone(u - P(v) @ u) for v in V),
      min(incone(u - P(V[[i, (i + 1) % 5]]) @ u) for i in range(5))))
print("   (1) corners %.3g, edges %.3g (negative = fails)" % (min(incone(P(v) @ w) for v in V for w in V),
      min(incone(P(V[[i, (i + 1) % 5]]) @ w) for i in range(5) for w in V)))
opp = [int(np.where(abs(G[0]) < 1e-12)[0][j]) for j in range(2)]
e, f = V[1], V[0]; y = P(V[opp]) @ e
print("   step 5 at f != e: <e,f> = %.3f, P_f' e in K? margin %.3f  (all points of X are isolated,"
      " five 'components', not orthogonal)" % (e @ f, incone(y)))

print("== smooth self-dual cone in dim 3, not round (all proper faces are rays)")
def oddwave(eps, N=1440):
    """Self-dual cone {(1, r(a))}: section curve and its polar turned by pi agree.
    log-radius g on a half turn is free, the other half is fixed by polarity."""
    a = np.linspace(0, 2 * np.pi, N, endpoint=False)
    r = np.exp(eps * np.sin(3 * a))
    for _ in range(400):                      # fixed point: r = sqrt(r * polar)
        pts = np.c_[r * np.cos(a), r * np.sin(a)]
        dirs = np.c_[np.cos(a), np.sin(a)]
        h = (-(dirs @ pts.T)).max(axis=1)     # K*: 1 + <y, x> >= 0
        r = np.sqrt(r * (1 / h))
    return a, r
for eps in (0., .02, .1):
    a, r = oddwave(eps)
    E = np.c_[np.ones_like(a), r * np.cos(a), r * np.sin(a)]; E /= np.linalg.norm(E, axis=1)[:, None]
    sd = (E @ E.T).min(); z = (E @ E.T).min(axis=1).max()
    best = (-np.inf, None)
    for x in np.linspace(-.15, .15, 31):
        for y in np.linspace(-.15, .15, 31):
            u = np.array([1, x, y]); c = E @ u
            m2 = ((u[None] - c[:, None] * E) @ E.T).min()
            if m2 > best[0]: best = (m2, (round(float(x), 3), round(float(y), 3)))
    u = np.array([1, *best[1]]); c = E @ u
    print("   eps %.2f: self-dual error %.1e / %.1e, best margin of (2) %.5f at %s, c ranges %.4f..%.4f"
          % (eps, sd, z, best[0], best[1], c.min(), c.max()))

print("== is the inner product tied to u? 3x3 complex, product tr(A x A y) with a positive matrix A")
def herm(): x = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); return x @ x.conj().T
for t in (0., .1, .5):
    A = np.diag([1 + t, 1, 1 - t]).astype(complex)
    # self-dual again; pure e = a a*, unit u = 1: u - (<u,e>/<e,e>) e must lie in K
    worst = np.inf
    for _ in range(4000):
        a = rng.normal(size=3) + 1j * rng.normal(size=3); e = np.outer(a, a.conj())
        ip = lambda x, y: np.trace(A @ x @ A @ y).real
        worst = min(worst, np.linalg.eigvalsh(np.eye(3) - ip(np.eye(3), e) / ip(e, e) * e)[0])
    print("   A = diag(1+t,1,1-t), t = %.1f: min margin of (2) = %.4f" % (t, worst))
