"""Own check, written before seeing the worker's answer.
Statement A (unit items, any order and any grouping, only the rest is kept): let v_i be the number of
unit items with sign i, S the sum, m the largest of the others for a given i, U = S - v_i.
Sign i can be left with size r exactly if r has the parity of S, r >= 1 and
   max(1, 2 v_i - S) <= r <= v_i - max(0, 2 m - U)      (upper end lowered by 1 if parity asks).
Zero can be left exactly if S is even and no v_i exceeds S/2.
Statement B: a walk of fair random unit items over n signs. For n = 2 the size grows like sqrt(t);
for n >= 3 it stays bounded with a geometric law of ratio 1/(n-1).
"""
from itertools import product
from functools import lru_cache
import random

@lru_cache(None)
def ends(v):
    """all end results of all groupings of unit items (binary trees), as a set of (sign,size); 0 = (None,0)"""
    if sum(v) == 1: return frozenset([(v.index(1), 1)])
    out = set()
    for w in product(*[range(a + 1) for a in v]):
        s = sum(w)
        if s == 0 or s == sum(v) or s * 2 > sum(v): continue
        rest = tuple(a - b for a, b in zip(v, w))
        for a in ends(w):
            for b in ends(rest): out.add(add(a, b))
    return frozenset(out)

def add(a, b):
    if a[1] == 0: return b
    if b[1] == 0: return a
    if a[0] == b[0]: return (a[0], a[1] + b[1])
    if a[1] == b[1]: return (None, 0)
    return (a[0], a[1] - b[1]) if a[1] > b[1] else (b[0], b[1] - a[1])

def predicted(v):
    S = sum(v); out = set()
    if S % 2 == 0 and 2 * max(v) <= S: out.add((None, 0))
    for i, a in enumerate(v):
        if a == 0: continue
        m = max(v[:i] + v[i + 1:]); U = S - a
        for r in range(max(1, 2 * a - S), a - max(0, 2 * m - U) + 1):
            if (r - S) % 2 == 0: out.add((i, r))
    return out

if __name__ == "__main__":
    n_ok = bad = 0
    for n, top, cap in ((2, 5, 9), (3, 4, 9), (4, 3, 8)):
        for v in product(range(top + 1), repeat=n):
            if 0 < sum(v) <= cap:
                if set(ends(v)) == predicted(v): n_ok += 1
                else:
                    bad += 1
                    if bad < 6: print("differs", v, sorted(set(ends(v)) ^ predicted(v), key=str))
    print("statement A: agree", n_ok, "differ", bad)
    rng = random.Random(1)
    for n in (2, 3, 4, 6):
        line = []
        for t in (100, 400, 1600):
            tot = 0
            for _ in range(1500):
                s, r = None, 0
                for _ in range(t):
                    k = rng.randrange(n)
                    if r == 0: s, r = k, 1
                    elif k == s: r += 1
                    else: r -= 1
                tot += r
            line.append(round(tot / 1500, 2))
        print("statement B: signs", n, "mean size after 100, 400, 1600 items", line)
