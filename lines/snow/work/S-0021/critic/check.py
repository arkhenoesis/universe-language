"""S-0021 critic: own code, nothing taken from the worker's program. Needs numpy.
Share = largest restorable part of the starting coherence, found in two ways:
 (1) formula: trace norm of the block left on the held part;
 (2) random general steps with a helper, which must never pass (1)."""
import numpy as np
r = np.random.default_rng(5)
def mat(E, n, miss):
    h = [k for k in range(n) if k not in miss]
    return E.reshape([2]*n).transpose(h+list(miss)).reshape(2**len(h), -1)
def share(E0, E1, n, miss):
    return np.linalg.svd(mat(E0, n, miss) @ mat(E1, n, miss).conj().T, compute_uv=False).sum()
def red(E, n, k): m = mat(E, n, [k]); return m.T @ m.conj()
def sq(a): w, v = np.linalg.eigh(a); return (v*np.sqrt(w.clip(0))) @ v.conj().T
def fid(a, b): return np.linalg.svd(sq(a) @ sq(b), compute_uv=False).sum()
def rule(E0, E1, n, miss): return np.prod([fid(red(E0, n, k), red(E1, n, k)) for k in miss])
def ket(n, **kw):
    v = np.zeros(2**n, complex)
    for s, x in kw.items(): v[int(s[1:], 2)] = x
    return v
def rand(d): v = r.normal(size=d)+1j*r.normal(size=d); return v/np.linalg.norm(v)
def random_steps(E0, E1, n, miss, tries=3000, helper=3):
    """random steps that depend on the fact, with a helper that is thrown away: none may pass the formula"""
    X = mat(E0, n, miss) @ mat(E1, n, miss).conj().T; d = len(X); best = 0
    for _ in range(tries):
        V = [np.linalg.qr(r.normal(size=(d*helper, d))+1j*r.normal(size=(d*helper, d)))[0] for _ in 'ab']
        best = max(best, abs(np.trace(V[0] @ X @ V[1].conj().T)))
    return best
c, s = .9**.5, .1**.5
print("poor note passed on, 10 notes:")
E0 = ket(10, **{'b'+'0'*10: c, 'b'+'1'*10: s}); E1 = ket(10, **{'b'+'0'*10: s, 'b'+'1'*10: c})
for m in (1, 2, 5, 10):
    M = mat(E0, 10, list(range(m))); rho = M.T @ M.conj()
    off = abs(rho-np.diag(np.diag(rho))).max()
    print(f"  missing {m:2d}: rule {rule(E0,E1,10,range(m)):.4f} true {share(E0,E1,10,list(range(m))):.4f}  largest off-diagonal of the missing part {off:.2f}")
print("sign only, 2 notes: what one note tells (0 = nothing):", round(abs(red(ket(2,b00=2**-.5,b11=2**-.5),2,0)-red(ket(2,b00=2**-.5,b11=-2**-.5),2,0)).max(), 6))
print("each note right in 90%, linked pair:")
E0, E1 = ket(2, b00=c, b11=s), ket(2, b00=s, b11=-c)
for miss in ([0], [0, 1]): print("  missing", len(miss), "rule", round(rule(E0, E1, 2, miss), 4), "true", round(share(E0, E1, 2, miss), 4))
print("random linked states: how often the rule is off, by number missing")
for m in range(5):
    bad = 0
    for _ in range(300):
        a, b = rand(32), rand(32); bad += abs(share(a, b, 5, list(range(m)))-rule(a, b, 5, range(m))) > 1e-6
    print("  missing", m, "off in", bad, "of 300")
print("general steps with a helper, 3 copies, 2 missing:")
for _ in range(3):
    a, b = rand(8), rand(8); print("  formula", round(share(a, b, 3, [0, 1]), 4), "best random step", round(random_steps(a, b, 3, [0, 1]), 4))
print("one perfect missing copy inside a linked rest:")
worst = 0
for _ in range(300):
    a, b = np.kron([1, 0], rand(16)), np.kron([0, 1], rand(16))
    worst = max(worst, share(a, b, 5, [0]), share(a, b, 5, [0, 1]))
print("  largest share:", worst)
