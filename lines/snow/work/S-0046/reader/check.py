"""Cold reader's check of note.md, written from the text (and the score in arXiv:2405.03013) alone. numpy only."""
import itertools, numpy as np
rng = np.random.default_rng(1)
S3 = list(itertools.permutations((1, 2, 3)))
sgn = lambda p: round(np.linalg.det(np.eye(3)[[k - 1 for k in p]]))
s = lambda b, i: (-1) ** ((i == b) + (b == 0))
r6 = 6 ** .5
T = np.transpose

def score(A, C, B):
    """state max. entangled on A,B; C = numbers; B[pi][b] matrix. Returns F_pi list."""
    d = len(A[1])
    return [sgn(p) * sum(s(b, i) * np.trace(A[p[i-1]] @ T(B[p][b])) / d * C[i]
            for b in range(4) for i in (1, 2, 3)) for p in S3]

print("== section 2")
O = np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]]) / 3**.5
D = {i: np.diag([1. if k in (0, i) else 0. for k in range(4)]) for i in (1, 2, 3)}
A = {i: r6/2 * (D[i] - O.T @ D[i] @ O) for i in D}
print("O orthogonal", np.allclose(O @ O.T, np.eye(4)), " A_i^2=1", all(np.allclose(a @ a, np.eye(4)) for a in A.values()))
C = {1: -1, 2: -1, 3: -1}
lab = lambda p, b: 0 if b == 0 else p[b-1]
for name, f in (("outcome b = vector b (as the text reads)", lambda p, b: b), ("outcome b = vector pi(b), pi(0)=0", lab)):
    B = {p: [np.outer(v, v) for v in ((np.eye(4) if sgn(p) > 0 else O.T)[:, f(p, b)] for b in range(4))] for p in S3}
    F = score(A, C, B)
    print(f"{name}: F = {sum(F):.6f}; per setting", dict(zip(S3, np.round(F, 4))))
print("6 sqrt6 =", 6 * r6)

print("== section 1: random real cases, each step")
def sym(d): m = rng.normal(size=(d, d)); return m + m.T
def refl(d): w, V = np.linalg.eigh(sym(d)); return V @ np.diag(rng.choice([-1., 1.], d)) @ V.T
def state(d, r): m = rng.normal(size=(d, r)); m = m @ m.T; return m / np.trace(m)
def fun(M, f): w, V = np.linalg.eigh(M); return V @ np.diag(f(w)) @ V.T
root = lambda M: fun(M, lambda w: np.sqrt(np.clip(w, 0, None)))
def side(x, rr, rho):
    a = {x_: root(2*np.eye(len(rho)) + x_ * (x[1] @ x[2] + x[2] @ x[1])) for x_ in (-1, 1)}
    u, v = (a[-1] - a[1]) / 2, (a[-1] + a[1]) / 2
    U, k = np.trace(rho @ u @ u), np.trace(rr @ x[0] @ rr @ u)
    # best B for four outcomes: seesaw-free lower bound by pretty good measurement; enough to test F_e <= bound
    K = [rr @ sum(s(b, i+1) * x[i] for i in range(3)) @ rr for b in range(4)]
    P = [fun(m, lambda w: np.clip(w, 0, None) ** 2) for m in K]
    h = fun(sum(P), lambda w: np.where(w > 1e-10, np.clip(w, 1e-10, None) ** -.5, 0))
    Fe = sum(np.trace(h @ p @ h @ m) for p, m in zip(P, K))
    return U, k, Fe, np.sqrt(max(0, 1 + U + 2*k)) + np.sqrt(max(0, 2 - U)), np.linalg.norm(u@u + v@v - 2*np.eye(len(rho)))
worst = dict(U=0, k=0, step=-9, pair=-9, uv=0, F=-9)
for _ in range(1500):
    dA, dC = rng.integers(2, 5, 2)
    ra, rc = state(dA, rng.integers(1, dA+1)), state(dC, rng.integers(1, dC+1))
    a, c = [refl(dA) for _ in range(3)], [refl(dC) for _ in range(3)]
    rho = np.kron(ra, rc); rr = np.kron(root(ra), root(rc))
    e = side([np.kron(a[i], c[i]) for i in range(3)], rr, rho)
    o = side([-np.kron(a[j], c[i]) for i, j in enumerate((0, 2, 1))], rr, rho)
    worst["U"] = max(worst["U"], abs(e[0] - o[0])); worst["k"] = max(worst["k"], abs(e[1] + o[1]))
    worst["uv"] = max(worst["uv"], e[4]); worst["step"] = max(worst["step"], e[2] - e[3], o[2] - o[3])
    worst["pair"] = max(worst["pair"], e[3] + o[3] - 2*r6); worst["F"] = max(worst["F"], e[2] + o[2])
print("max |U-U'|, |k+k'|, |u^2+v^2-2| :", worst["U"], worst["k"], worst["uv"])
print("max F_e - bound (<=0):", worst["step"], "; max step-5 sum - 2 sqrt6 (<=0):", worst["pair"], "; best F_e+F_o seen", worst["F"])

print("== reduction: renaming for the nine pairs")
def fits(p, q, renC):
    # wanted: common product has index 1, swapped ones 2,3
    for g in (S3 if renC else [(1, 2, 3)]):          # C'_i = C_{g(i)}, A'_i = A_{p(g(i))}, outcome likewise
        if [q[g[i]-1] for i in range(3)] == [p[g[j]-1] for j in (0, 2, 1)]: return True
    return False
pairs = [(p, q) for p in S3 for q in S3 if sgn(p) > 0 > sgn(q)]
print("pairs brought to the text's form: renaming A,B only", sum(fits(*x, False) for x in pairs), "/9; also C", sum(fits(*x, True) for x in pairs), "/9")

print("== section 3")
L = {i: np.kron(refl(3), refl(3)) for i in (1, 2, 3)}; I = np.eye(9); S = sum(L.values())
q = lambda X: X.T @ X
lhs = q(3*I - S) + .5 * sum(q(I + L[j] - L[i] - L[j] @ L[k]) for i, j, k in ((1,2,3),(2,3,1),(3,1,2)))
rhs = 18*I - 7*S + .5 * sum(L[i] @ L[j] @ L[k] for i, j, k in S3)
print("identity error", np.abs(lhs - rhs).max())
a = {i: refl(3) for i in (1, 2, 3)}; c = {i: refl(3) for i in (1, 2, 3)}; ra, rc = state(3, 3), state(3, 3)
print("cancellation, real product state:", max(abs(sum(sgn(p) * np.trace(ra @ a[p[i-1]] @ a[p[j-1]] @ a[p[k-1]]) *
      np.trace(rc @ c[i] @ c[j] @ c[k]) for p in S3)) for i, j, k in S3))
print("word sign -1 for all b:", all(s(b,1)*s(b,2)*s(b,3) == -1 for b in range(4)))
one = {i: np.eye(1) for i in (1, 2, 3)}
def cl(good, cval): return score(one, {i: cval for i in (1,2,3)}, {p: [np.eye(1) * (b == 0 and sgn(p) == good) for b in range(4)] for p in S3})
m1, m2 = np.array(cl(-1, 1)), np.array(cl(1, -1))
print("P=1/2 model: F =", m1.sum(), m1, "; even twin (C=-1):", m2.sum(), m2, "; even mix per setting", (m1 + m2) / 2)
x = max(np.roots([7, -5, -1])); y = max(np.roots([18, -(12*r6 - 18), -(18 - 6*r6)]))
print("four photons, each arrives with chance eta, loss at A,C counted 0: F=18 eta^4, P=eta^2: eta from hand bound %.4f, from exact line %.4f" % (x**.5, y**.5))
X = max(np.roots([1, 1, -5, -9]).real); print("paper's first family: best x %.4f, t^2 %.4f, bound %.4f; at x=3,t^2=1/2 bound %.4f" % (X, (15+9*X)/(2*X**3+10*X**2+6*X-6), 6*X, 108/7))
P = .73; print("open conjecture summed gives result 3:", np.isclose((9*(6-2*r6) + 18*P*(2*r6-3))/3, 6*r6*P + (18-6*r6)*(1-P)))
