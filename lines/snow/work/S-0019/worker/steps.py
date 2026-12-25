"""S-0019. Which steps leave all answers of a complete question alone, and what is left when they are done twice?
A step is any set of tables K_a with sum K_a^T K_a = 1 (all changes quantum theory allows). Nothing about their
form is put in. The search pushes for: answers untouched, and as far from nothing as possible after two times.
Second number: with an extra price for losing something (R1, undoable steps only).
Control: the same search in the complex world must find a step that is undoable and silent."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(19)

def kraus(p, n, e, cplx):
    m = p[:n*n*e].reshape(e*n, n).astype(complex)
    if cplx: m = m + 1j*p[n*n*e:].reshape(e*n, n)
    w, v = np.linalg.eigh(m.conj().T @ m)
    return (m @ (v/np.sqrt(w)) @ v.conj().T).reshape(e, n, n)      # sum K^+K = 1 exactly

def table(K):                                                       # step as a linear map on rho (row stacking)
    return sum(np.kron(k, k.conj()) for k in K)

def numbers(K, n):
    S = table(K); one = np.eye(n*n)
    d = [i*n+i for i in range(n)]
    answers = np.linalg.norm(S[d] - one[d])                         # change of the answers, all states
    twice = np.linalg.norm(S@S - one)/n                             # 0 = nothing
    C = np.einsum('aij,akl->jilk', K, K.conj()).reshape(n*n, n*n)
    lost = 1 - np.linalg.norm(C)**2/n**2                            # 0 = undoable
    return answers, twice, lost

def search(n, e, cplx, undoable, tries):
    best = None
    size = n*n*e*(2 if cplx else 1)
    for _ in range(tries):
        x = rng.normal(size=size)
        for w in (3, 300, 30000):
            def f(p):
                a, t, l = numbers(kraus(p, n, e, cplx), n)
                return -t + w*a*a + (w*l if undoable else 0)
            x = minimize(f, x, method='L-BFGS-B', options=dict(maxiter=400)).x
        K = kraus(x, n, e, cplx); a, t, l = numbers(K, n)
        if a < 1e-3 and (l < 1e-3 or not undoable) and (best is None or t > best[0]):
            best = (t, a, l, K)
    return best

def factors(K, n):                                                  # what "both i and j" is multiplied by after two times
    S = table(K); S2 = S@S
    return np.array([S2[i*n+j, i*n+j] for i in range(n) for j in range(n) if i < j])

if __name__ == "__main__":
    print("world    levels  steps allowed   far from nothing after two times | change of answers | lost | factors of 'both i and j' after two times")
    for n, e, tries in ((2, 2, 12), (3, 3, 6)):
        for cplx in (True, False):
            for und in (True, False):
                b = search(n, e, cplx, und, tries)
                name = f"{'complex' if cplx else 'real   '}  {n}       {'undoable only' if und else 'all          '}"
                if b is None: print(name, "  nothing found"); continue
                print(name, f"  {b[0]:.4f}  |  {b[1]:.1e}  |  {b[2]:.4f}  | ", np.round(factors(b[3], n), 3))
    print("\nExample by hand, real, two levels: look at the question and forget the result.")
    P = np.array([[[1., 0], [0, 0]], [[0, 0], [0, 1]]])
    print("  change of answers, twice, lost:", np.round(numbers(P, 2), 4))
    for g in (0.9, 0.5):
        K = np.array([np.sqrt((1+g)/2)*np.eye(2), np.sqrt((1-g)/2)*np.diag([1., -1])])
        print(f"  weak form, 'both' shrinks by {g}: change of answers, twice, lost:", np.round(numbers(K, 2), 4))
