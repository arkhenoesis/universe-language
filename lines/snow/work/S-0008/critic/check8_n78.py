"""Critic 1, S-0008: tries to break N8, near-hits, and the question 'are larger products >= 0 by themselves?'.
Weights come from the residues by hand formulas and are compared with exact fractions. Fixed seed. Run: OPENBLAS_NUM_THREADS=1 timeout 110 python3 check8_n78.py"""
import numpy as np, sympy as sp, time
from scipy.optimize import minimize
from fractions import Fraction as F
x = sp.symbols('x')
def exact(fs, pts=None):                                   # fs = A, B, C as functions of x; weights of AB, AC, BC on 1,A,B,C,AA,BB,CC, exact
    A, B, C = fs; bas = [sp.Integer(1), A, B, C, A*A, B*B, C*C]; P = [sp.Rational(k, 7) for k in (2, 3, 5, 9, 11, 16, 25)]
    M = sp.Matrix([[sp.nsimplify(sp.sympify(b).subs(x, p)) for b in bas] for p in P]); return [list(M.LUsolve(sp.Matrix([sp.nsimplify((u*v).subs(x, p)) for p in P]))) for u, v in ((A, B), (A, C), (B, C))]
# 1. near-hits in a case that N8 forbids: e = 0, q = 1 - d, C = d x^2/(x-q), B = 1/2 + (1/2)/x
print("1. A = x, B = 1/2 + 1/(2x), C = d x^2/(x-1+d): exact weights on 1, A, B, C, AA, BB, CC")
for d in (sp.Rational(1, 10), sp.Rational(1, 10**6)):
    w = exact((x, sp.Rational(1, 2)+1/(2*x), d*x**2/(x-1+d))); print("   d =", d, [[str(v) for v in r] for r in w])
# 2. N8 under a climb: A = x, B and C with poles at infinity, e, q. Largest g with g <= two weights of 0 (AB and one more), all weights >= -tol
def W(p, cx):
    e, q = (complex(p[0], p[1]), complex(p[0], -p[1])) if cx else (p[0], p[1]); b, c = p[2:4], p[4:6]
    rb, rc = ((complex(p[6], p[7]), complex(p[6], -p[7])), (complex(p[8], p[9]), complex(p[8], -p[9]))) if cx else (p[6:8], p[8:10])
    T = np.array([.31, -.57, 1.9, -1.3, 3.7, -4.1, .55]); f = lambda c, r: (c[0]+c[1]*T+r[0]/(T-e)+r[1]/(T-q)).real
    B, C = f(b, rb), f(c, rc); M = np.stack([1+0*T, T, B, C, T*T, B*B, C*C], 1); s = 1/np.abs(M).max(1); M = M*s[:, None]
    try: return np.linalg.solve(M, np.stack([T*B, T*C, B*C], 1)*s[:, None]).T, np.linalg.cond(M)
    except np.linalg.LinAlgError: return np.full((3, 7), -9.), 1e99
one = lambda p, cx: np.array([(p[k]+p[k+1]+((2*(complex(*p[m:m+2])/(1-complex(p[0], p[1]))).real) if cx else p[m]/(1-p[0])+p[m+1]/(1-p[1])))-1 for k, m in ((2, 6), (4, 8))])
def climb(cx, tol, n, sec, second):
    rng = np.random.default_rng(8); best = (-9, None, 0); t0 = time.time(); done = 0
    for _ in range(n):
        if time.time()-t0 > sec: break
        p0 = rng.normal(0, 1.2, 10); done += 1
        con = [dict(type='eq', fun=lambda y: one(y, cx)), dict(type='ineq', fun=lambda y: np.r_[W(y, cx)[0].ravel()+tol, [W(y, cx)[0][i, 0]-y[10] for i in (0, second)]])]
        try: o = minimize(lambda y: -y[10], np.r_[p0, -1], method='SLSQP', constraints=con, bounds=[(-20, 20)]*10+[(-5, 1)], options=dict(maxiter=120, ftol=1e-10))
        except Exception: continue
        w, c = W(o.x, cx)
        if w.min() > -tol-1e-7 and abs(one(o.x, cx)).max() < 1e-7 and c < 1e9 and min(w[0, 0], w[second, 0]) > best[0]: best = (min(w[0, 0], w[second, 0]), o.x, c)
    return best, done
print("2. A with one pole. Largest common weight of 0 in two products when negative weights down to -tol are allowed")
for cx in (False, True):
    for tol in (1e-1, 1e-2, 1e-3, 1e-5):
        for second in (1, 2):
            b, n = climb(cx, tol, 40, 5.5, second); print("   places", "complex pair" if cx else "real        ", "tol %.0e" % tol, "0 in AB and", "AC" if second == 1 else "BC", "| best %.2e cond %.0e (%d starts)" % (b[0], b[2], n), flush=True)
# 3. larger products: random nonnegative weights for AB, AC, BC with every weight of 0 >= g. Rewriting step on mixed monomials of size n loses at least g each time
rng = np.random.default_rng(3); worst = 0
for _ in range(200):
    w = rng.dirichlet(np.ones(7)*.3, 3); w[:, 0] = np.maximum(w[:, 0], .01); w /= w.sum(1, keepdims=True); n = 6
    S = [(i, j, n-i-j) for i in range(n+1) for j in range(n+1-i) if (i > 0)+(j > 0)+(n-i-j > 0) > 1]; ix = {s: k for k, s in enumerate(S)}; P = np.zeros((len(S),)*2)
    for s in S:
        a, b = [(0, 1), (0, 2), (1, 2)][(r := 0 if s[0] and s[1] else 1 if s[0] and s[2] else 2)]
        for k in range(3):
            t = list(s); t[a] -= 1; t[b] -= 1; t[k] += 2
            if tuple(t) in ix: P[ix[s], ix[tuple(t)]] += w[r, 4+k]
    worst = max(worst, abs(np.linalg.eigvals(P)).max())
print("3. spectral radius of the rewriting step, 200 random weight lists, size 6: at most %.4f (< 1 means: inverse = sum of powers >= 0)" % worst)
