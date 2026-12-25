"""Does the bound  defect >= 1/(2(L(1+s)+1))  hold for concrete rules on a star with three legs?
Values (kind, size). Star distance. L is measured on the ball |y| < 1/L around 0, x of size 1. s = |-x| / |x|."""
import random
random.seed(20261225)
def dist(a, b): return abs(a[1]-b[1]) if a[0] == b[0] else a[1]+b[1]
def mirror(opp):                        # smooth rule: x of size r and y of size s < r in another leg
    def add(c):
        def f(a, b):
            (k, r), (l, s) = a, b
            if r == 0: return b
            if s == 0: return a
            if k == l: return (k, r+s)
            e = 1 if (opp is None or opp[k] == l) else c   # opposite kinds cancel fully, others lose the share c
            if r == s and e == 1: return (0, 0.)
            return (k, r-e*s) if r >= s else (l, s-e*r)
        return f
    return add
def defect(f, tries=60000):
    w = 0.
    for _ in range(tries):
        t = [(random.randrange(3), random.expovariate(1)*random.choice((.1, 1, 1, 3))) for _ in range(3)]
        w = max(w, dist(f(f(t[0], t[1]), t[2]), f(t[0], f(t[1], t[2])))/sum(v[1] for v in t))
    return w
def lipschitz(f, tries=60000):
    w = 0.
    for _ in range(tries):
        x = (random.randrange(3), 1.); a, b = [(random.randrange(3), random.random()*.99) for _ in range(2)]
        if dist(a, b) > 1e-6: w = max(w, dist(f(x, a), f(x, b))/dist(a, b))
    return w
print('pleccative rule (every other kind cancels):')
f = mirror(None)(1); L = lipschitz(f); print('  L %.3f  bound %.3f  found defect %.3f' % (L, 1/(4*L+2), defect(f)))
print('kinds 0 and 1 both cancel against 2; 0 with 1 loses the share c:')
class O(dict): pass
for c in (0., .25, .5, .75, 1., -.5, -1.):
    def f(a, b, c=c):
        (k, r), (l, s) = a, b
        if r == 0: return b
        if s == 0: return a
        if k == l: return (k, r+s)
        e = 1 if 2 in (k, l) else c
        if r == s and e == 1: return (0, 0.)
        return (k, r-e*s) if r >= s else (l, s-e*r)
    L = lipschitz(f); print('  c %5.2f  L %.3f  bound %.3f  found defect %.3f' % (c, L, 1/(4*L+2), defect(f)))
