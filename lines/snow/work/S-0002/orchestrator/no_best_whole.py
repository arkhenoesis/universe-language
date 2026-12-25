"""Own check, by another road than the worker's. Parts: one two-state and one three-state thing, both fully mixed.
X: top state = fully entangled pair on levels 0,1 with weight 2/3, plus level 2 with an unknown two-state, weight 1/6 each.
Y: what is left of the three-dimensional symmetric space of two two-states (B = that space, unseen partner = second two-state).
Hand proof that (2/3,1/3) cannot occur: with a two-state partner P the pair A,P has state (1 - |f><f|)/3, because B is fully
mixed with three levels; then part A is (2 - f_A)/3 = 1/2 forces f_A = 1/2, so f_P = 1/2, so P is fully mixed: only (1/2,1/2)."""
import numpy as np
def parts(r):
    t = r.reshape(2, 3, 2, 3); return np.einsum('ajbj->ab', t), np.einsum('iaib->ab', t)
e = np.eye(6); k = lambda a, b: e[3*a+b]
top = (k(0, 0)+k(1, 1))/2**.5
X = 2/3*np.outer(top, top) + (np.outer(k(0, 2), k(0, 2))+np.outer(k(1, 2), k(1, 2)))/6
s = 2**-.5
# |psi> = sum_m |m>_B |sym_m>_AP / sqrt3 ; rows: sym basis in A,P
sym = np.array([[[1, 0], [0, 0]], [[0, s], [s, 0]], [[0, 0], [0, 1]]])           # sym[m][a][p]
psi = np.transpose(sym, (1, 0, 2))/3**.5                                          # a, b, p
Y = np.einsum('abp,cdp->abcd', psi, psi).reshape(6, 6)
H = lambda r: -sum(x*np.log2(x) for x in np.linalg.eigvalsh(r) if x > 1e-12)
for n, r in (("X", X), ("Y", Y)):
    A, B = parts(r); assert np.allclose(A, np.eye(2)/2) and np.allclose(B, np.eye(3)/3)
    w = np.sort(np.linalg.eigvalsh(r))[::-1].round(6); print(n, "spectrum", w, "impurity 1-max", round(1-w[0], 6), "entropy", round(H(r), 4), "purity", round(float((r@r).trace()), 4))
# random search: two-state partner, both watched parts fully mixed -> partner always fully mixed?
rng = np.random.default_rng(3); worst = 0
for _ in range(300):
    f = rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2)); u, _, v = np.linalg.svd(f); f = u@v/2**.5     # f_A = 1/2
    AP = (np.eye(4)-np.outer(f.ravel(), f.ravel().conj()))/3; P = np.einsum('apaq->pq', AP.reshape(2, 2, 2, 2))
    A = np.einsum('apbp->ab', AP.reshape(2, 2, 2, 2)); assert np.allclose(A, np.eye(2)/2); worst = max(worst, abs(P-np.eye(2)/2).max())
print("two-state partner: largest departure of P from fully mixed", f"{worst:.1e}")
