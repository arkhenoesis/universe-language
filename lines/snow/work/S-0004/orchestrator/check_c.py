"""Part C, own check: rank of the grid spanned by the powers of w in Z[x]/Phi_n, and that 1..w^(n-1) sum to 0."""
from math import gcd
def pdiv(a, b):
    a = a[:]; q = [0]*(len(a)-len(b)+1)
    for i in range(len(q)-1, -1, -1):
        q[i] = a[i+len(b)-1]//b[-1]
        for j, c in enumerate(b): a[i+j] -= q[i]*c
    assert not any(a); return q
def phi_poly(n, memo={}):
    if n not in memo:
        p = [-1]+[0]*(n-1)+[1]
        for d in range(1, n):
            if n % d == 0: p = pdiv(p, phi_poly(d))
        memo[n] = p
    return memo[n]
for n in range(2, 13):
    f = phi_poly(n); d = len(f)-1; v = [1]+[0]*(d-1); seen = []; tot = [0]*d
    for _ in range(n):
        seen.append(tuple(v)); tot = [a+b for a, b in zip(tot, v)]
        c = v[-1]; v = [0]+v[:-1]; v = [a-c*b for a, b in zip(v, f)]
    pair = [k for k in range(1, n) if all(a+b == 0 for a, b in zip(seen[0], seen[k]))]
    print(n, "numbers", d, "phi", sum(gcd(k, n) == 1 for k in range(1, n+1)), "distinct signs", len(set(seen)),
          "sum of all", "0" if not any(tot) else tot, "sign that cancels 1 in a pair:", pair or "none")
