"""Two kinds a, b that both cancel against c at equal sizes; a with b need not cancel. Can cancelling be kept to equal sizes?"""
import smallest_open_sum as S
from smallest_open_sum import *
src = open(S.__file__).read().replace("if x[1] == y[1]: cl.append([lit(x, y, O)])", "if x[1] == y[1] and 2 in (x[0], y[0]): cl.append([lit(x, y, O)])").split("if __name__")[0]; ns = {}; exec(src, ns); sol = ns['solve']
for nm, f in (('0 only for equal sizes', lambda x, y, w: w == O and x[1] != y[1]), ('0 only for equal sizes, and never in a + b', lambda x, y, w: w == O and (x[1] != y[1] or 2 not in (x[0], y[0]))), ('0 only if sizes differ by <= 1', lambda x, y, w: w == O and abs(x[1]-y[1]) > 1), ('0 only if sizes differ by <= 2', lambda x, y, w: w == O and abs(x[1]-y[1]) > 2), ('0 never in a + b', lambda x, y, w: w == O and 2 not in (x[0], y[0]))):
    print(nm+':', ', '.join('totals <= %d %s' % (N, 'yes' if sol(N, f, False)[0] else 'no') for N in (3, 4, 5, 6)), flush=True)
for N in (4, 5):
    ok, m, lit, vals, done = sol(N, sym=False, least=20); print('fewest answers, totals <=', N, '(proved least)' if done else '(best found)')
    for k, l in ((0, 1), (0, 2), (1, 2)):
        for r in range(1, N):
            for s in range(1, N-r+1): print('   %s%d + %s%d = {%s}' % ('abc'[k], r, 'abc'[l], s, ', '.join(name(w) for w in vals(r+s) if lit((k, r), (l, s), w) in m)))
