"""How small can the sums be? Exact search (SAT) for set-valued sums of THREE kinds with whole sizes.
Always demanded: 0 neutral, order free, equal kinds add to ONE value, every sum non-empty, no part of a sum larger than the total,
free grouping as equality of sets for all triples with total size <= N, and any two DIFFERENT kinds of EQUAL size can cancel (0 is among the answers).
sym=1: the three kinds are interchangeable. 'no' is a proof for all such rules (every rule restricts to totals <= N). 'yes' only says: possible up to N."""
import sys, time
from itertools import product, permutations
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
O = (3, 0)
def build(N, forbid=lambda x, y, w: False, sym=True):
    P = IDPool(); cl = []; vals = lambda n: [O]+[(k, t) for k in range(3) for t in range(1, n+1)]; vs = set()
    def canon(x, y, w):
        c = []
        for p in (permutations(range(3)) if sym else [(0, 1, 2)]):
            q = p+(3,); a, b, u = [(q[v[0]], v[1]) for v in (x, y, w)]; c += [(a, b, u), (b, a, u)]
        return min(c)
    def lit(x, y, w):                       # True / False / variable
        if x == O: return w == y
        if y == O: return w == x
        if x[0] == y[0]: return w == (x[0], x[1]+y[1])
        if w[1] > x[1]+y[1]: return False
        v = P.id(('p',)+canon(x, y, w)); vs.add(v); return v
    V = [(k, t) for k in range(3) for t in range(1, N)]
    for x, y in product(V, V):
        n = x[1]+y[1]
        if x[0] == y[0] or n > N: continue
        cl.append([lit(x, y, w) for w in vals(n)])
        for w in vals(n):
            if forbid(x, y, w): cl.append([-lit(x, y, w)])
        if x[1] == y[1]: cl.append([lit(x, y, O)])
    def conj(a, b):
        if a is False or b is False: return False
        if a is True: return b
        if b is True: return a
        if a == b: return a
        k = ('c', min(a, b), max(a, b)); new = k not in P.obj2id; c = P.id(k)
        if new: cl.extend([[-c, a], [-c, b], [c, -a, -b]])
        return c
    for x, y, z in product(V, repeat=3):
        n = x[1]+y[1]+z[1]
        if n > N or (x, y, z) > (z, y, x): continue
        for w in vals(n):
            L = [conj(lit(x, y, u), lit(u, z, w)) for u in vals(x[1]+y[1])]; R = [conj(lit(y, z, u), lit(x, u, w)) for u in vals(y[1]+z[1])]
            for A, B in ((L, R), (R, L)):
                if any(b is True for b in B): continue
                b = [q for q in B if q is not False]
                for a in A:
                    if a is True: cl.append(b)
                    elif a is not False: cl.append([-a]+b)
    return P, cl, vs, lit, vals
def solve(N, forbid=lambda x, y, w: False, sym=True, least=False):
    P, cl, vs, lit, vals = build(N, forbid, sym); t = time.time()
    with Cadical153(bootstrap_with=cl) as s:
        ok = s.solve(); m = set(v for v in s.get_model() if v > 0) if ok else None
    if ok and least:
        while time.time()-t < least:
            c = CardEnc.atmost(sorted(vs), len(m & vs)-1, vpool=P, encoding=EncType.seqcounter)
            with Cadical153(bootstrap_with=cl+c.clauses) as s:
                if not s.solve(): return ok, m, lit, vals, True
                m = set(v for v in s.get_model() if v > 0)
    return ok, m, lit, vals, False
name = lambda w: '0' if w == O else 'abc'[w[0]]+str(w[1])
if __name__ == '__main__':
    zero = lambda f: (lambda x, y, w: w == O and not f(x[1], y[1]))
    for sym in (True, False):
        print('kinds interchangeable' if sym else 'kinds may differ')
        for N in ((3, 4, 5, 6, 7) if sym else (3, 4, 5)):
            out = []
            for nm, f in (('only equal sizes cancel', lambda r, s: r == s), ('cancel only if sizes differ by <= 1', lambda r, s: abs(r-s) <= 1), ('<= 2', lambda r, s: abs(r-s) <= 2), ('ratio <= 2', lambda r, s: max(r, s) <= 2*min(r, s)), ('ratio <= 3', lambda r, s: max(r, s) <= 3*min(r, s))):
                out.append(nm+': '+('yes' if solve(N, zero(f), sym)[0] else 'no'))
            out.append('no answer smaller than the difference of sizes: '+('yes' if solve(N, lambda x, y, w: w[1] < abs(x[1]-y[1]), sym)[0] else 'no'))
            print('  totals <=', N, ' | '.join(out), flush=True)
    for N in (4, 5, 6):
        ok, m, lit, vals, done = solve(N, least=25); print('fewest answers in all, totals <=', N, '(proved least)' if done else '(best found)')
        for r in range(1, N):
            for s in range(1, r+1):
                if r+s <= N: print('   a%d + b%d = {%s}' % (r, s, ', '.join(name(w) for w in vals(r+s) if lit((0, r), (1, s), w) in m)))
