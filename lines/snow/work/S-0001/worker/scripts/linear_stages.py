"""Stages 4-7, own checks from the statements, by other routes than the archive's programs."""
from fractions import Fraction as F
from itertools import combinations, product, permutations
from math import gcd, pi, sin, sqrt, cos
from functools import reduce
import random
rng = random.Random(3); out = {}
P = 2**61 - 1    # larger than every resultant that can occur for n<=13, so the rank is exact there
def pgcd(a, b):
    def trim(x):
        while x and x[-1] % P == 0: x.pop()
        return x
    a, b = trim([x % P for x in a]), trim([x % P for x in b])
    while b:
        inv = pow(b[-1], -1, P)
        while len(a) >= len(b):
            f = a[-1]*inv % P; d = len(a)-len(b)
            for k, y in enumerate(b): a[k+d] = (a[k+d] - f*y) % P
            trim(a)
            if not a: break
        a, b = b, a
    return a
def nullity(n, polys): return len(reduce(pgcd, polys, [-1] + [0]*(n-1) + [1])) - 1
res = {}
for n in range(2, 14):
    s = 0
    for m in range(1, 2**n - 1): s += nullity(n, [[m >> i & 1 for i in range(n)]]) > 0
    res[n] = (2**n - 2, s)
out['S4 R2 masks, singular masks per n'] = res
for n in range(2, 13):
    for h in range(2, n):
        if n % h == 0: assert nullity(n, [[int(i % (n//h) == 0) for i in range(n)]]) == n - n//h
cnt = 0
for n in list(range(2, 25)) + [60, 360]:
    Ks = [c for r in (1, 2) for c in combinations(range(1, n+1), r)] if n < 25 else [(2, 3), (40, 45, 60), (40, 45), (n,), (7, n)]
    for K in Ks:
        assert nullity(n, [[1]*k + [0]*(n-k) for k in K]) == reduce(gcd, (n,)+K) - 1; cnt += 1
for K, z in [((40,), 39), ((45,), 44), ((72,), 71), ((40, 45), 4), ((40, 72), 7), ((45, 72), 8), ((40, 45, 72), 0)]:
    assert nullity(360, [[1]*k + [0]*(360-k) for k in K]) == z
out['S5 R1 window rank cases'] = cnt
def cond(K, n=360):
    g = [sum((sin(pi*j*k/n)/sin(pi*j/n))**2 for k in K) for j in range(1, n)]
    return tuple(round(x, 6) for x in (sqrt(min(g)), sqrt(max(g)), sqrt(max(g)/min(g)), min(g), max(g)))
out['S5 R5 (min gain, max gain, cond, min gain^2, max gain^2)'] = {K: cond(K) for K in [(40, 45, 72), (2, 3)]}
# difference sets
def lam(D, n): return {sum((x+h) % n in D for x in D) for h in range(1, n)}
qr = lambda p: {x*x % p for x in range(1, p)}
sets = [(7, {0,1,3}, 1), (11, {1,3,4,5,9}, 2), (13, {0,1,3,9}, 1), (19, qr(19), 4), (21, {0,1,4,14,16}, 1), (31, {0,1,3,8,12,18}, 1), (31, {0,2,5,6,16,24}, 1), (31, qr(31), 7)]
for n, D, l in sets: assert lam(D, n) == {l} and len(D)*(len(D)-1) == l*(n-1)
assert qr(11) == {1,3,4,5,9} and qr(17) == {1,2,4,8,9,13,15,16} and qr(19) == {1,4,5,6,7,9,11,16,17}
for p in [3, 5, 7, 11, 13, 17, 19, 23, 101]:
    R = qr(p); N = set(range(1, p)) - R
    assert {sum((x+h) % p in M for M in (R, N) for x in M) for h in range(1, p)} == {(p-3)//2}
out['S4 R4, S5 R2-R3, S6 difference sets'] = 'all as stated'
# phase separation bound S4 R3
w = 9
for p in (3, 5, 7):
    for _ in range(20000):
        d = [rng.randrange(-2, 3) for _ in range(p)]; L = sum(map(abs, d))
        if len(set(d)) == 1: continue
        z = abs(sum(x*complex(cos(2*pi*j/p), sin(2*pi*j/p)) for j, x in enumerate(d)))
        r = z * L**((p-3)/2); w = min(w, r); assert r >= 1 - 1e-9
out['S4 R3 smallest |Z| * L^((p-3)/2) seen (must be >= 1)'] = round(w, 4)
# stage 6
def deck(X, n, T): return sum(all((x+t) % n in X for t in T) for x in range(n))
def same3(X, Y, n):
    def d3(Z): 
        r = {}
        for x in Z:
            for a in Z:
                for b in Z: k = ((a-x) % n, (b-x) % n); r[k] = r.get(k, 0) + 1
        return r
    return d3(X) == d3(Y)
tab = []
for d in (2, 5, 30, 3, 4, 7):
    n = 12*d; A = {(l*n//3+k*d) % n for l in range(3) for k in range(2)}; B = {(l*n//2+k*d) % n for l in range(2) for k in range(2)}
    X = A | {(b+1) % n for b in B}; Y = A | {(b+d+1) % n for b in B}
    tr = any({(x+t) % n for x in X} == Y for t in range(n)); rf = any({(t-x) % n for x in X} == Y for t in range(n))
    T = (0, 1, d, d+1) if d > 2 else (0, 1, 2, 7)
    tab.append((n, len(X), len(Y), 'triple decks equal', same3(X, Y, n), 'translate', tr, 'reflected', rf, 'witness', T, deck(X, n, T), deck(Y, n, T)))
    if d in (2, 5, 30):
        for S in (X, Y):
            for x in range(0, n, max(1, n//60)):
                v = [1 + (j == x) for j in range(n)]; t0 = max(S)
                wv = [F(0) if j in S else F(v[j], 2) for j in range(n)]; wv[t0] = sum(v) - sum(wv)
                assert max(0, 2*max(wv) - sum(wv)) == 10 + (x in S)
out['S6 section 3 table (24, 60, 360 and three more)'] = tab
D = {0,1,3,8,12,18}; E = {2*x % 31 for x in D}
assert (deck(D, 31, (0,1,3)), deck(E, 31, (0,1,3))) == (1, 0)
good = [c for c in combinations(range(1, 31), 5) if len({(a-b) % 31 for a, b in permutations((0,)+c, 2)}) == 30]
cls = {min(tuple(sorted((x-t) % 31 for x in (0,)+c)) for t in (0,)+c) for c in good}
mult = {min(tuple(sorted((m*x-t) % 31 for x in D)) for t in [m*y % 31 for y in D]) for m in range(1, 31)}
out['S6 (31,6,1): sets with 0, classes, all multiples of one set'] = (len(good), len(cls), mult == cls)
for m, even in ((4, 0), (5, 1)):
    G = [g for g in permutations(range(m)) if not even or sum(g[i] > g[j] for i in range(m) for j in range(i+1, m)) % 2 == 0]
    out[f'S6 section 5 commuting pairs, order {len(G)}'] = sum(all(a[b[i]] == b[a[i]] for i in range(m)) for a in G for b in G)
# stage 7
mv = lambda A, x: [sum(a*b for a, b in zip(r, x)) for r in A]
sh = lambda x, t: [x[(i-t) % len(x)] for i in range(len(x))]
def q(x, l): z = list(x); z[0] += l*x[1]; z[1] -= l*x[1]; return z
for _ in range(400):
    n = rng.randrange(2, 8); m = rng.randrange(1, 4); l = F(rng.randrange(1, 9), 8)
    A = [[F(rng.randrange(-3, 4), rng.randrange(1, 4)) for _ in range(n)] for _ in range(m)]
    x = [F(rng.randrange(0, 4)) for _ in range(n)]; M = sum(x)
    col = [tuple(r[j] for r in A) for j in range(n)]
    if M == 0 or len(set(col)) == 1: continue
    y = [mv(A, sh(x, t)) for t in range(n)]
    D = [[[a-b for a, b in zip(mv(A, sh(q(sh(x, t), l), s)), y[(s+t) % n])] for t in range(n)] for s in range(n)]
    Bs = [[sum(D[s][t][i] for t in range(n))/l for i in range(m)] for s in range(n)]
    s, i = next((s, i) for s in range(n) for i in range(m) if Bs[s][i])
    p = [D[s][(1-j) % n][i]/(l*Bs[s][i]) for j in range(n)]
    H0 = [sum(y[t][i] for t in range(n)) for i in range(m)]; c = [[F(0)]*m]
    for s2 in range(n-1): c.append([a-b for a, b in zip(c[-1], Bs[s2])])
    off = [(H0[i] - sum(r[i] for r in c))/n for i in range(m)]
    assert p == [a/M for a in x] and all(c[j][i]+off[i] == M*A[i][j] for i in range(m) for j in range(n))
    # cheaper rival with free transfers: gather all in j (n readings), then all in j but source k in l (n-1)
    H = [mv(A, [M if a == j else 0 for a in range(n)]) for j in range(n)]
    j, k = next((j, k) for j in range(n) for k in range(n) if H[j] != H[k]); e = next(e for e in range(m) if H[j][e] != H[k][e])
    pp = [(mv(A, [(M - x[r] if a == j else 0) + (x[r] if a == k else 0) for a in range(n)])[e] - H[j][e])/(H[k][e]-H[j][e]) for r in range(n-1)]
    assert pp + [1-sum(pp)] == p
    # gauge with random doubly stochastic control
    a = F(rng.choice([-3, -1, 1, 2, 5]), 4); W = [F(rng.randrange(1, 5)) for _ in range(3)]; per = [rng.sample(range(n), n) for _ in W]
    C = lambda z: [sum(u*z[g[i]] for u, g in zip(W, per))/sum(W) for i in range(n)]
    A2 = [[sum(r)/n + (b - sum(r)/n)/a for b in r] for r in A]; x2 = [M/n + a*(b - M/n) for b in x]
    assert mv(A, C(x)) == mv(A2, C(x2)) and sum(x2) == M
out['S7 sections 3-4, n>=2, one output allowed, any lambda; 2n-1 rival'] = 'exact in 400 random draws'
for _ in range(500):
    n = rng.randrange(2, 9); w = [F(rng.randrange(0, 5), 4) for _ in range(n)]; t = rng.randrange(n); w[t] = F(1)
    x = [F(rng.randrange(0, 9), 3) for _ in range(n)]; z = [(1-a)/2*b for a, b in zip(w, x)]; z[t] = sum(x) - sum(z[j] for j in range(n) if j != t)
    assert max(0, 2*max(z)-sum(z)) == sum(a*b for a, b in zip(w, x))
out['S4 R1 / S7 section 6, any state'] = 500
for k, v in out.items():
    print(k, ':', v if not isinstance(v, list) else '')
    if isinstance(v, list): [print('   ', *x) for x in v]
