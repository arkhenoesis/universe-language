"""Lead's own check of the decisive step of S-0018, by other routes than the worker's. Invented numbers only.
Four sectors; coherence between sectors i and j is multiplied by G[i,j] = <v_j|v_i>, v = 0, 1, +, +i of a hidden qubit."""
import itertools, numpy as np
s = 2 ** -.5
V = np.array([[1, 0], [0, 1], [s, s], [s, 1j * s]], complex)      # rows: hidden states
G = V @ V.conj().T
print("diagonal", np.round(np.diag(G).real, 12), " eigenvalues", np.round(np.linalg.eigvalsh(G), 6))
# route 1: extreme point. G with rank r is an extreme table iff the projectors |v_i><v_i| span all r*r hermitian matrices.
P = np.array([np.outer(v, v.conj()).ravel() for v in V]); print("route 1: span of the four projectors", np.linalg.matrix_rank(P), "of 4 -> extreme, rank 2, so no mixture of phase tables (rank 1)")
# route 2: a witness. W with Re tr(W G) above the best value of any phase table z z^dagger.
K = np.linalg.eigh(G); N = K[1][:, 2:] @ K[1][:, 2:].conj().T     # projector on the range of G (first version took the null space by mistake)
val = np.trace(N @ G).real
t = np.linspace(0, 2 * np.pi, 181)[:-1]; a, b, c = np.meshgrid(t, t, t, indexing="ij")
Z = np.stack([np.ones_like(a), np.exp(1j * a), np.exp(1j * b), np.exp(1j * c)], -1).reshape(-1, 4)
q = np.einsum("ni,ij,nj->n", Z.conj(), N, Z).real; best = q.max()
L = 4 * np.sqrt(3) * (t[1] / 2)     # slope in the three angles is at most 2|z||Nz| = at most 2*2*2/2 = 4 (|2 Im conj(z_a)(Nz)_a|, summed in squares, <= 2|Nz| <= 4)
print(f"route 2: tr(N G) = {val:.4f}; best phase table on a grid of 2 degrees {best:.4f}, at most {best + L:.4f} between grid points")
# the bound above is too coarse; refine only the cells that could still reach 3.98
f = lambda A: np.einsum("ni,ij,nj->n", (Y := np.c_[np.ones(len(A)), np.exp(1j * A)]).conj(), N, Y).real
h = np.pi / 12; g = np.arange(24) * 2 * h; C = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3); steps = 0; seen = 0
while len(C):
    v = f(C); seen += len(C); C = C[v + 4 * np.sqrt(3) * h >= 3.98]; steps += 1; h /= 2
    C = np.concatenate([C + h * np.array(e) for e in itertools.product((-1, 1), repeat=3)]) if len(C) else C
    assert steps < 14
print(f"route 2 closed: after {steps} rounds and {seen} cells no phase table can reach 3.98, G has 4")
# invisible? channel built from a hidden qubit, sectors of size 1,2,1,2
d = [1, 2, 1, 2]; lab = np.repeat(range(4), d); n = len(lab)
Kr = [np.diag(V[lab, k]) for k in range(2)]
rng = np.random.default_rng(1); X = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); rho = X @ X.conj().T; rho /= np.trace(rho)
out = sum(k @ rho @ k.conj().T for k in Kr); same = lab[:, None] == lab[None]
print("trace kept", np.allclose(sum(k.conj().T @ k for k in Kr), np.eye(n)), "| all blocks inside sectors unchanged", np.allclose(out[same], rho[same]), "| coherences changed", not np.allclose(out, rho), "| equals G times rho", np.allclose(out, G[lab][:, lab] * rho))
# up to three sectors: no extreme table of rank 2 (three projectors cannot span four dimensions)
print("three sectors: at most", 3, "projectors for", 4, "dimensions -> every extreme table has rank 1")
