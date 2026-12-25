"""Own check of: v_i <= sum of the other v_j + g for a pure state of any parts, where v = 1 - largest eigenvalue
and g is that of the whole of the watched parts. Hill climbing tries to BREAK it (random states rarely come near)."""
import numpy as np
rng = np.random.default_rng(20261225)
def top(psi, dims, keep):
    d = int(np.prod([dims[k] for k in keep])); o = [k for k in range(len(dims)) if k not in keep]
    m = np.transpose(psi.reshape(dims), list(keep) + o).reshape(d, -1)
    return np.linalg.svd(m, compute_uv=False)[0] ** 2
def margin(psi, dims):          # last part is the unseen partner
    n = len(dims); psi = psi / np.linalg.norm(psi)
    v = [1 - top(psi, dims, [k]) for k in range(n)]   # v of partner equals g (pure whole)
    return min(sum(v) - 2 * x for x in v[:-1]), v
for dims in ((2,2,2),(2,2,2,2),(3,2,4),(3,3,3),(4,2,2,3),(5,3,2)):
    worst = 9
    for start in range(12):
        size = int(np.prod(dims)); p = rng.normal(size=size) + 1j * rng.normal(size=size); p /= np.linalg.norm(p)
        best, v = margin(p, dims); step = .5
        for _ in range(1500):
            q = p + step * (rng.normal(size=size) + 1j * rng.normal(size=size)) / size ** .5
            m, w = margin(q, dims)
            # climb towards violation while staying away from the trivial product state
            if m - .02 * max(w) < best - .02 * max(v): best, p, v = m, q / np.linalg.norm(q), w
            else: step = max(step * .995, 1e-3)
        worst = min(worst, best)
    print("levels", dims, "smallest margin reached", f"{worst:.2e}", "at v =", np.round(v, 3))
