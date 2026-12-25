"""S-0020, lead: is the constant 1/2 always right in "hiding costs irreversibility", without detailed balance? Invented cases only.
I = D(w || w#), w: two-time table (now, before), w#: the same read backwards. J: how much the hidden start moves the visible end."""
import numpy as np
rng = np.random.default_rng(5); kl = lambda p, q: float((p * np.log(p / q)).sum())
# classical: 3 visible, 2 or 3 hidden states; tables w[x',h',x,h]; hiding: the sum over h is PV(x'|x) piV(x) s(h')
worst8 = worst2 = 9e9; gap = 0; kept = 0; N = 1500
for _ in range(N):
    nx, nh = 3, rng.integers(2, 4); s = rng.dirichlet(np.ones(nh)); PV = rng.dirichlet(np.ones(nx) * rng.choice([.3, 1]), nx).T + 1e-3; PV /= PV.sum(0)
    ev = np.linalg.matrix_power(PV, 4000)[:, 0]; ev /= ev.sum(); w = np.empty((nx, nh, nx, nh))
    for x in range(nx):
        M = np.exp(rng.normal(0, rng.choice([.3, 1.5]), (nx * nh, nh))); r = np.outer(PV[:, x], s).ravel()
        for _ in range(150): M *= (r / M.sum(1))[:, None]; M *= s / M.sum(0)
        w[:, :, x, :] = ev[x] * M.reshape(nx, nh, nh)
    if abs(w.sum(3) - np.einsum("ax,x,h->ahx", PV, ev, s)).max() > 1e-9: continue
    kept += 1; I = kl(w, w.transpose(2, 3, 0, 1)); v = w.sum(1); J = v - v.sum(2, keepdims=True) * s; j = np.abs(J).sum()
    if j > 1e-4: worst2 = min(worst2, I / (j * j / 2))
    vv = PV * ev; exact = kl(v, v.sum(2, keepdims=True) * s) + kl(vv, vv.T); low = kl(w.sum(1), (w.transpose(2, 3, 0, 1)).sum(1)); gap = max(gap, abs(exact - low))
print(f"classical, {kept} of {N} random hiding tables without detailed balance: smallest I / (J^2/2) = {worst2:.3f}; the split into two parts is exact to {gap:.1e}")
# quantum: two-level visible and hidden; w on (V',H',V,H)
def lg(a): e, u = np.linalg.eigh(a); return (u * np.log(e)) @ u.conj().T
D = lambda a, b: np.trace(a @ (lg(a) - lg(b))).real; H = lambda n: (lambda x: x + x.conj().T)(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
T = lambda a: a.reshape([2] * 8)
def swapT(a): return T(a).transpose(2, 3, 0, 1, 6, 7, 4, 5).reshape(16, 16).T      # backwards in time (Petz dual), basis in which pi is diagonal
worst = 9e9; g2 = 0; n = 0; ch = 0
while n < 1000:
    p, q = rng.uniform(.15, .85, 2); pv, s = np.diag([p, 1 - p]).astype(complex), np.diag([q, 1 - q]).astype(complex)
    A = H(4).reshape(2, 2, 2, 2); I2 = np.eye(2) / 2                                # change of the visible two-time table with both ends kept
    A = A - np.einsum("ab,cd->acbd", I2, np.einsum("acad->cd", A)); A = A - np.einsum("cd,ab->acbd", I2, np.einsum("acbc->ab", A)); A = A.reshape(4, 4)
    RVV = np.kron(pv, pv) + rng.uniform(0, .12) * A / np.linalg.norm(A, 2)
    K = H(4).reshape(2, 2, 2, 2); K = K - np.einsum("ab,cd->acbd", I2, np.einsum("acad->cd", K)); K = K.reshape(4, 4)
    B = H(2); B -= np.trace(B) * np.eye(2) / 2; X = np.einsum("aAcC,bB,dD->abcdABCD", K.reshape(2, 2, 2, 2).transpose(0, 2, 1, 3), s, B).reshape(16, 16)
    w = np.einsum("aAcC,bB,dD->abcdABCD", RVV.reshape(2, 2, 2, 2).transpose(0, 2, 1, 3), s, s).reshape(16, 16) + rng.uniform(.005, .05) * X / np.linalg.norm(X, 2)
    if np.linalg.eigvalsh(w)[0] < 1e-6: continue
    n += 1; r = np.einsum("abcdAbCD->acdACD", T(w)).reshape(8, 8); rA = np.einsum("adAd->aA", r.reshape(4, 2, 4, 2)); t = np.einsum("abcdAbCD->acdACD", T(swapT(w))).reshape(8, 8)
    tA = np.einsum("adAd->aA", t.reshape(4, 2, 4, 2)); ch = max(ch, abs(t - np.kron(tA, s)).max()); base = np.kron(rA, s); j = np.abs(np.linalg.eigvalsh(r - base)).sum()
    I = D(w, swapT(w)); worst = min(worst, I / (j * j / 2)); g2 = max(g2, abs(D(r, t) - D(r, base) - D(rA, tA)))
print(f"quantum, {n} invented two-time states: smallest I / (J^2/2) = {worst:.3f}; hidden start is free of the rest when read backwards, to {ch:.1e}; split exact to {g2:.1e}")
