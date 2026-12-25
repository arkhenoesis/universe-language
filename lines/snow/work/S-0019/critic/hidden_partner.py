"""S-0019 critic. Real numbers only. Is the word "undoable" enough? Three hand examples and one check of the proof.
A look-and-forget. B weak form: its table can be turned back on paper, but the way back is no step of the world.
C step on thing + partner, undoable on both together. D positive steps, not only completely positive: diagonal answers force x_ij -> g_ij x_ij."""
import numpy as np
from scipy.optimize import linprog
Z = np.diag([1., -1]); I = np.eye(2); plus = np.ones((2, 2))/2
g = 0.9; shrink = lambda x, g: np.array([[x[0, 0], g*x[0, 1]], [g*x[1, 0], x[1, 1]]])
print("A  look and forget on 'both', once and twice, place 12:", shrink(plus, 0)[0, 1], shrink(shrink(plus, 0), 0)[0, 1])
back = shrink(plus, 1/g)
print("B  factor 0.9: way back on paper turns 'both' into a table with smallest chance %.4f (below 0: no state)" % np.linalg.eigvalsh(back).min())
R = np.array([[0, -1.], [1, 0]]); P0, P1 = np.diag([1., 0]), np.diag([0, 1.])
U = np.kron(P0, I) + np.kron(P1, R)                                     # real, turns the partner by 90 degrees behind answer 2
print("C  real and undoable on both together:", np.allclose(U @ U.T, np.eye(4)))
for k, P in enumerate((P0, P1)): print("   answer", k+1, "of the thing moves by", abs(U.T @ np.kron(P, I) @ U - np.kron(P, I)).max())
part = lambda r: np.einsum('ikjk->ij', r.reshape(2, 2, 2, 2))
for name, s in (("partner sharp", P0), ("partner unknown", I/2)):
    r0 = np.kron(plus, s); r1 = U @ r0 @ U.T; r2 = U @ r1 @ U.T
    print("  ", name, ": place 12 of the thing before, once, twice:", [round(float(part(r)[0, 1]), 3) for r in (r0, r1, r2)],
          "| pair is back after two times:", np.allclose(r2, r0))
print("D  n levels, positive steps, answers spared. Largest size any other place can get in the image of 'i and j' (bound by positivity):")
rng = np.random.default_rng(1)
for n in (2, 3, 4):                                                     # start from random linear maps, impose u -> positive for many u, answers spared; maximise a forbidden place
    idx = [(a, b) for a in range(n) for b in range(a, n)]; N = len(idx); cols = N*N
    def row(u, v):                                                      # v^T T(uu^T) v as linear form in T
        x = np.array([u[a]*u[b] for a, b in idx]); y = np.array([(1 if a == b else 2)*v[a]*v[b] for a, b in idx]); return np.outer(y, x).ravel()
    Aub = []
    for i in range(n):
        for j in range(n):
            if i == j: continue
            for t in (1e-2, .1, 1, 10, 100, -1e-2, -.1, -1, -10, -100, 0):
                u = np.eye(n)[i] + t*np.eye(n)[j]
                for a in range(n):
                    for b in range(n):
                        if a == b: continue
                        for s in (0, 1e-3, .1, .5, 1, 2, 10, 1e3, -1e-3, -.1, -.5, -1, -2, -10, -1e3): Aub.append(-row(u, np.eye(n)[a] + s*np.eye(n)[b]))
    Aeq, beq = [], []
    for a in range(n):
        for q in range(N):
            e = np.zeros((N, N)); e[idx.index((a, a)), q] = 1; Aeq.append(e.ravel()); beq.append(float(idx[q] == (a, a)))
    worst = own = 0
    for q, (i, j) in enumerate(idx):
        if i == j: continue
        for p, (a, b) in enumerate(idx):
            if a == b: continue
            for sg in (1, -1):
                c = np.zeros((N, N)); c[p, q] = -sg
                res = linprog(c.ravel(), A_ub=np.array(Aub), b_ub=np.zeros(len(Aub)), A_eq=np.array(Aeq), b_eq=beq, bounds=(-50, 50), method='highs')
                if p == q: own = max(own, -res.fun)
                else: worst = max(worst, -res.fun)
    print(f"   {n} levels: own place at most {own:.3f}, any other place at most {worst:.3f} (grid of test states, so an upper bound)")
