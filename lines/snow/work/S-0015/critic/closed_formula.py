"""Half plane, conductance a for x < 0 and b for x > 0 (jump at 0). Contacts on the rim line, also exactly on the jump.
Exact potentials by one image source. No grid. Test: S(m) >= 1 >= S(M), S(t) = exp(-pi t R_a) + exp(-pi t R_b)."""
import numpy as np
rng = np.random.default_rng(7); N = 2_000_000
def green(x, y, a, b):
    """potential at x for current 1 in at y (up to a constant)"""
    s = np.where(y > 0, b, a); k = (2*s-a-b)/(a+b)
    with np.errstate(divide='ignore', invalid='ignore'):
        same = -(np.log(abs(x-y))+k*np.log(abs(x+y)))/(np.pi*s)
    return np.where(x*y > 0, same, -2*np.log(abs(x-y))/(np.pi*(a+b)))
def test(name, x, a, b):
    x = np.sort(x, axis=0); sh = rng.integers(4, size=x.shape[1]); x = x[(np.arange(4)[:, None]+sh) % 4, np.arange(x.shape[1])]
    G = lambda i, j: green(x[i-1], x[j-1], a, b)
    Ra = G(4,1)-G(4,2)-G(3,1)+G(3,2); Rb = G(1,2)-G(1,3)-G(4,2)+G(4,3)
    m, M = np.minimum(a, b), np.maximum(a, b)
    S = lambda t: np.exp(-np.pi*t*Ra)+np.exp(-np.pi*t*Rb)
    print('%-46s R > 0: %s   least S(m)-1: %+.1e   largest S(M)-1: %+.1e' % (name, bool((Ra > 0).all() and (Rb > 0).all()), (S(m)-1).min(), (S(M)-1).max()))
c = lambda d: (10**rng.uniform(-d, d, N), 10**rng.uniform(-d, d, N))
g = lambda d: rng.choice([-1, 1], (4, N))*10**rng.uniform(-d, d, (4, N))
test('contrast up to 1e2', g(1), *c(1)); test('contrast up to 1e8', g(2), *c(4))
x = g(1); x[0] = 0; test('one contact on the jump, contrast up to 1e2', x, *c(1))
x = g(2); x[0] = 0; test('one contact on the jump, contrast up to 1e8', x, *c(4))
x = g(1); x[1] = x[0]*(1+10**rng.uniform(-6, -1, N)); test('two contacts nearly touching', x, *c(3))
x = g(1); x[0] = 0; x[1] = 10**rng.uniform(-6, -1, N); test('nearly touching, one of them on the jump', x, *c(3))
