"""Stages 1-3: classes of states under Q, with S unknown and with S known. Own code from the statements."""
from fractions import Fraction as F
from itertools import product
import random
rng = random.Random(2)
def Q(v):
    S = sum(v); m = max(v)
    return (v.index(m), 2*m - S) if 2*m > S else None
def states(n, S):
    if n == 1: yield (S,); return
    for a in range(S+1):
        for r in states(n-1, S-a): yield (a,) + r
out = {}
# 1. R1 for ALL states, neutral or not, with random probe families containing 0
for _ in range(300):
    n = rng.randrange(2, 5)
    C = [(0,)*n] + [tuple(rng.randrange(6) for _ in range(n)) for _ in range(rng.randrange(1, 9))]
    beta = [max(2*u[i]-sum(u) for u in C) for i in range(n)]
    seen = {}; back = {}
    for v in product(range(4), repeat=n):
        t = tuple(Q(tuple(a+b for a, b in zip(v, u))) for u in C)
        k = tuple(min(sum(v)-2*v[i], beta[i]) for i in range(n))
        assert seen.setdefault(t, k) == k and back.setdefault(k, t) == t
out['R1 without the word neutral: random probe families'] = 300
# 2. R3 with S known. Transcript over all axis probes and random mixed probes of cost <= B
def transcript(v, n, B, mixed):
    r = [Q(tuple(a + (u if j == i else 0) for j, a in enumerate(v))) for i in range(n) for u in (0, F(B, 2), B)]
    return tuple(r + [Q(tuple(a+b for a, b in zip(v, u))) for u in mixed])
rows = []
for n, S, Bs in [(2, 12, range(0, 13, 4)), (3, 48, range(0, 53, 4)), (4, 16, range(0, 19, 2)), (5, 10, range(0, 11, 2))]:
    st = [v for v in states(n, S) if Q(v) is None]
    good = []
    for B in Bs:
        mixed = []
        for _ in range(12):
            w = [rng.randrange(10) for _ in range(n)]; s = sum(w) or 1
            mixed.append(tuple(F(B*x, s) for x in w))
        cl = {}
        for v in st: cl.setdefault(transcript(v, n, B, mixed), []).append(v)
        c = F(S-B, 2)
        for g in cl.values():                     # state-by-state rule
            for v in g:
                low = [a for a in v if a <= c]
                fixed = len(low) <= 1 or sum(low) == 0 or sum(low) == len(low)*c
                if fixed: assert len(g) == 1, (n, B, v, g)
                elif all(x == int(x) for x in [c]): assert len(g) > 1, (n, B, v, g)
        if all(len(g) == 1 for g in cl.values()): good.append(B)
    rows.append((n, S, 'all identified for B in', good))
out['R3 with S known'] = rows
# 3. C2 full classification: invisible iff max v <= c S, c = (1-2a)/(2(1-a)); every other state is identified
def readings(v, a):
    n = len(v); r = []
    for i in range(n):
        for f in product((F(0), a/8, a/2, a*F(15, 16), a), repeat=n-1):
            w = list(v); g = iter(f)
            for j in range(n):
                if j != i: m = next(g)*v[j]; w[j] -= m; w[i] += m
            r.append(Q(tuple(w)))
    return tuple(r)
def randT(n, a):
    T = []
    for j in range(n):
        w = [rng.randrange(8) for _ in range(n)]; w[j] = 0; s = sum(w) or 1; f = a*F(rng.randrange(17), 16)
        T.append([(1 - f if sum(w) else 1) if i == j else f*F(w[i], s) for i in range(n)])
    return T
rows = []
for n, Ss in [(2, (4, 8)), (3, (6, 12)), (4, (4, 8))]:
    crit = F(n-2, 2*(n-1))
    st = [v for S in Ss for v in states(n, S) if Q(v) is None]
    for a in sorted({F(0), crit/2, crit, crit + F(1, 50), F(3, 8), F(1, 2), F(4, 5), F(1)}):
        c = F(1-2*a, 1)/(2*(1-a)) if a < 1 else F(-1)
        cl = {}
        for v in st:
            t = readings(v, a); cl.setdefault(t, []).append(v)
            blind = max(v) <= c*sum(v)
            if blind:
                assert not any(t)
                for _ in range(20):
                    T = randT(n, a); assert Q(tuple(sum(T[j][i]*v[j] for j in range(n)) for i in range(n))) is None
            else: assert any(t)
        for t, g in cl.items(): assert any(t) is False or len(g) == 1, (n, a, g)
        unk = all(len(g) == 1 for g in cl.values())
        kn = all(len({v for v in g if sum(v) == S}) <= 1 for g in cl.values() for S in Ss)
        assert unk == (a > crit) and (kn == (a >= crit) or n == 2)
        rows.append(f'n={n} a={a} a*={crit}: S unknown {unk}, S known {kn}')
out['C2'] = rows
# 4. C3, C4 for all states incl. non-neutral, a near 1; count readings
for _ in range(3000):
    n = rng.randrange(2, 7); v = [F(rng.randrange(0, 9), rng.randrange(1, 5)) for _ in range(n)]; S = sum(v)
    for i in range(n):
        w = [x/2 for x in v]; w[i] = v[i] + (S - v[i])/2; q = Q(w)
        assert (q[1] if q else 0) == v[i] and (q is None or q[0] == i)
out['C4 also for non-neutral states'] = 3000
for k, w in out.items():
    print(k, ':', w if not isinstance(w, list) else '')
    if isinstance(w, list): [print('   ', x) for x in w]
