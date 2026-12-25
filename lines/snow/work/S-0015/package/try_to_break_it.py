"""Try to break it: does the van der Pauw value of an uneven sheet lie between its least and largest local conductance?

Needs numpy and scipy. Run:  python3 try_to_break_it.py          (about one minute or less)
The search uses a contrast (largest / least conductance) of at most 100; your own MAP may have more.
Change MAP, WIDTH, HEIGHT, CONTACTS below to test your own sheet. Set SEED to another number for another search.

The sheet is a rectangle cut into equal blocks, each with its own sheet conductance. MAP is written as you see it:
first row = top of the sheet. CONTACTS are four points (x, y) on the rim; x from 0 to WIDTH, y from 0 to HEIGHT.
R_a: current in at 1, out at 2, voltage 4 minus 3.  R_b: current in at 2, out at 3, voltage 1 minus 4.
v solves exp(-pi v R_a) + exp(-pi v R_b) = 1.
Method: resistor grid (box scheme) with grid lines through all block edges and contacts, on three grids, each twice
as fine. The stated error is a cautious guess, not a proven bound; part 1 tests it. It has two parts: the grid (from the
last two changes) and rounding (one resistance can be a tiny difference of large numbers; see part 1 d)."""
import sys, time, itertools
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla

MAP = [[1.0, 1.0, 0.2],
       [1.0, 5.0, 1.0],
       [0.3, 1.0, 2.0]]
WIDTH, HEIGHT = 1.0, 1.0
CONTACTS = [(0.1, 0.0), (1.0, 0.3), (0.6, 1.0), (0.0, 0.7)]
SEED, SHEETS, CLIMBS, STEPS = 1, 20, 3, 8          # random search: start number, how much (it stops by count, not by the clock)

def rim(p, w, h):
    """place along the rim, counterclockwise from the corner (0, 0)"""
    x, y = p; e = 1e-9*(w+h)
    if not (-e <= x <= w+e and -e <= y <= h+e): raise ValueError('contact %s is outside the sheet' % (p,))
    if abs(y) <= e: return x
    if abs(x-w) <= e: return w+y
    if abs(y-h) <= e: return w+h+(w-x)
    if abs(x) <= e: return 2*w+h+(h-y)
    raise ValueError('contact %s is not on the rim' % (p,))

def lines(breaks, near, d, n):
    """grid lines: through all break points, finer near the contacts (at places near, smallest distance d), n steps per piece"""
    top = max(breaks); b = list(breaks)+list(near); r = d
    while r < top: b += [c+t for c in near for t in (-r, r)]; r *= 2.5
    b = np.array(sorted(t for t in b if 0 <= t <= top)); fix = sorted(set(breaks)|set(near)); keep = [0.]
    for t in b:                                                           # drop helping lines that lie too close to others
        f = min(abs(t-u) for u in fix)
        if f < 1e-9*top or (f > .4*d and t-keep[-1] > .4*d):
            if t-keep[-1] > 1e-9*top: keep.append(t)
    return np.r_[np.concatenate([np.linspace(p, q, n, endpoint=False) for p, q in zip(keep[:-1], keep[1:])]), keep[-1]]

def green(sig, w, h, pts, n, only=None):
    """G[k, i] = potential at contact k for current 1 in at contact i and out at contact 0 (potential 0 there).
    Returned three times: plain, refined once, refined twice. The refinement takes the currents from differences along
    each link, so that a large common potential drops out before it can round."""
    s = np.array(sig, float)[::-1].T; bx, by = s.shape                    # s[i, j]: i to the right, j upwards
    d = min(np.hypot(p[0]-q[0], p[1]-q[1]) for p, q in itertools.combinations(pts, 2))
    x = lines([w*i/bx for i in range(bx+1)], [p[0] for p in pts], d, n)
    y = lines([h*j/by for j in range(by+1)], [p[1] for p in pts], d, n)
    dx, dy = np.diff(x), np.diff(y)
    c = s[np.minimum(((x[:-1]+dx/2)/w*bx).astype(int), bx-1)][:, np.minimum(((y[:-1]+dy/2)/h*by).astype(int), by-1)]
    gx = np.zeros((len(dx), len(y))); gy = np.zeros((len(x), len(dy)))
    gx[:, :-1] += c*dy/2; gx[:, 1:] += c*dy/2; gx /= dx[:, None]          # links to the right
    gy[:-1] += c*dx[:, None]/2; gy[1:] += c*dx[:, None]/2; gy /= dy       # links upwards
    N = len(x)*len(y); id = np.arange(N).reshape(len(x), len(y))
    i = np.r_[id[:-1].ravel(), id[:, :-1].ravel()]; j = np.r_[id[1:].ravel(), id[:, 1:].ravel()]
    g = np.r_[gx.ravel(), gy.ravel()]
    L = sp.csc_matrix((np.r_[g, g, -g, -g], (np.r_[i, j, i, j], np.r_[i, j, j, i])), (N, N))
    at = np.array([id[abs(x-p[0]).argmin(), abs(y-p[1]).argmin()] for p in (pts if only is None else [pts[k] for k in only])])
    keep = np.delete(np.arange(N), at[0]); K = len(at); B = np.zeros((N, K)); B[at, range(K)] = 1; U = np.zeros((N, K)); G = []
    lu = sla.splu(L[keep][:, keep], permc_spec='MMD_AT_PLUS_A', diag_pivot_thresh=0., options=dict(SymmetricMode=True))
    one = np.ones(len(g)); D = sp.csr_matrix((np.r_[one, -one], (np.tile(np.arange(len(g)), 2), np.r_[i, j])), (len(g), N)); back = D.T.tocsr()
    for _ in range(3):
        rest = B-back@(g[:, None]*(D@U))
        U[keep] += lu.solve(rest[keep]); G.append(U[at])
    return G

def Rab(G, q):
    a, b, c, d = np.asarray(q).T                                          # contacts 1, 2, 3, 4
    return G[d, a]-G[d, b]-G[c, a]+G[c, b], G[a, b]-G[a, c]-G[d, b]+G[d, c]

def vdp(Ra, Rb):
    """the root v; bisection for ln v. No root (nan) if a resistance is not positive"""
    ok = (Ra > 0) & (Rb > 0); lo, hi = np.full(Ra.shape, -40.), np.full(Ra.shape, 40.)
    small, large = np.where(ok, np.minimum(Ra, Rb), 1), np.where(ok, np.maximum(Ra, Rb), 1)
    for _ in range(60):
        t = (lo+hi)/2; up = np.exp(-np.pi*np.exp(t)*large)+np.expm1(-np.pi*np.exp(t)*small) > 0
        lo, hi = np.where(up, t, lo), np.where(up, hi, t)
    return np.where(ok, np.exp((lo+hi)/2), np.nan)

def value(G, q):
    """v, its rounding error, R_a, its rounding error. Rounding: last refinement + the two reciprocal ways + last digits"""
    R = np.array(Rab(G[2], q)); e = abs(R-Rab(G[1], q))+abs(R-Rab(G[2].T, q))+1e-15*abs(G[2]).max()
    v = vdp(*R); x = np.exp(-np.pi*v*R)
    return v, v*(x*e).sum(0)/(x*R).sum(0), R[0], e[0]

def with_error(a, b, c):
    """three grids -> value on the finest, cautious error: the change before the last, or more if the changes shrink slowly"""
    d1, d2 = abs(b-a), abs(c-b)
    rate = np.clip(d1/np.maximum(d2, 1e-300), 1.2, 4)
    return c, np.maximum(d1, 2*d2/(rate-1))+1e-9*abs(c)

def measure(sig, w, h, pts, quartets=((0, 1, 2, 3),), n=6):
    """returns (v, error, rounding part of it) and (R_a, error), one entry for each quartet"""
    z = [value(green(sig, w, h, pts, n*2**k), quartets) for k in range(3)]
    (v, e), (R, eR) = with_error(*[x[0] for x in z]), with_error(*[x[2] for x in z]); r, rR = (np.max([x[k] for x in z], 0) for k in (1, 3))
    return (v, e+r, r), (R, eR+rR)

def show(name, v, e, lo, hi, r=0):
    say = 'inside' if lo-e <= v <= hi+e else 'OUTSIDE'
    if say == 'inside' and (v < lo+e or v > hi-e): say = 'undecided: %s, but closer to a bound than the error' % ('inside' if lo <= v <= hi else 'outside as computed')
    print('  %-52s %.6f +- %.6f   least %.4g, largest %.4g   %s' % (name, v, e, lo, hi, say))
    if r > e/2: print('    Rounding, not the grid, limits this result (rounding part %.1e). A finer grid will not help.' % r)
    return say

def random_points(rng, w, h, k):
    """k different points on the rim in order, on a lattice of 1/12 of each side"""
    P = [(w*i/12, 0.) for i in range(12)]+[(w, h*i/12) for i in range(12)]
    P += [(w*(12-i)/12, h) for i in range(12)]+[(0., h*(12-i)/12) for i in range(12)]
    return [P[i] for i in sorted(rng.choice(48, k, replace=False))]

def random_map(rng):
    bx, by = rng.integers(2, 6, 2); c = 10**rng.uniform(.3, 2); kind = rng.integers(4)
    r = rng.random((by, bx))
    if kind == 0: return c**r                                             # all values
    if kind == 1: return np.where(r < rng.random(), 1, c)                 # two values
    s = np.ones((by, bx)); s[rng.integers(by), rng.integers(bx)] = c if kind == 2 else 1/c
    return s                                                              # one better or one worse block

def trust():
    print('PART 1. Can the program be trusted?'); rng = np.random.default_rng(12345)
    print(' a) Even sheet, conductance 1. The exact value is 1.'); worst = 0; most = 0; q = list(itertools.combinations(range(8), 4))
    for k in range(6):
        w = [1, 1, 1.5, 2, .6, 1][k]; (v, e, _), _ = measure([[1.]], w, 1., random_points(rng, w, 1., 8), q, 3)
        worst = max(worst, np.max(abs(v-1)/e)); most = max(most, np.max(abs(v-1)))
        if k < 2: print('    v = %.6f +- %.6f' % (v[0], e[0]))
    print('    %d sets of contacts on 6 rectangles: largest true error %.1e; true error / stated error at most %.2f' % (6*len(q), most, worst))
    a = worst < 1
    print(' b) Uneven sheets: is the stated error honest? Compared with a grid three times finer.'); worst = 0; q = list(itertools.combinations(range(5), 4))
    for k in range(5):
        s = random_map(rng); p = random_points(rng, 1., 1., 5)
        (v, e, _), _ = measure(s, 1., 1., p, q, 2); f = value(green(s, 1., 1., p, 24), q)[0]
        worst = max(worst, np.max(abs(v-f)/e))
    print('    5 sheets, 25 sets of contacts: difference / stated error at most %.2f' % worst); b = worst < 1
    print(' c) Could a violation be seen? Things that are known to leave the bounds:')
    s = np.ones((3, 3)); s[1, 0] = .1; p = [(0., 0.), (1., 0.), (1., 1.), (0., 1.)]
    (v, e, _), (R, eR) = measure(s, 1., 1., p); _, (R1, e1) = measure([[1.]], 1., 1., p)
    x = R1/R; c1 = show('one single resistance (even sheet / this one)', x[0], (x*(eR/R+e1/R1))[0], .1, 1)
    c2 = show('v of the same sheet', v[0], e[0], .1, 1)
    s = np.ones((5, 5)); s[1:4, 1:4] = 1e-6; (v, e, _), _ = measure(s, 1., 1., [(.5, 0.), (1., .5), (.5, 1.), (0., .5)])
    c3 = show('v of a sheet with a hole, hole not counted', v[0], e[0], 1, 1)
    for name, big, small in (('v, hole in the middle, metal island near a corner', 1e-5, 1e5), ('v, the two in each other\'s place', 1e5, 1e-5)):
        s = np.ones((9, 9)); s[3:6, 3:6] = big; s[1, 1] = small             # neither bound is left, if hole and island are not counted
        (v, e, _), _ = measure(s, 1., 1., [(.5, 0.), (1., .5), (.5, 1.), (0., .5)], n=3); show(name, v[0], e[0], 1, 1)
    print(' d) Rounding. Two long strips, contacts far apart; one resistance is about 1e-10 and 1e-14 (last digits may differ between computers):'); p = [(7.7, 0.), (7.7, 1.), (.3, 1.), (.3, 0.)]
    (v, e, r), _ = measure([[1.]], 8., 1., p); d1 = show('v of an even strip, exact value 1', v[0], e[0], 1, 1, r[0]) != 'OUTSIDE'
    s = np.ones((3, 8)); s[:, 4] = 1e5; (v, e, r), _ = measure(s, 8., 1., p); d2 = show('v of a strip with contrast 100000', v[0], e[0], 1, 1e5, r[0]) != 'OUTSIDE'
    good = d1 and d2 and r[0] > e[0]/2 and a and b and c1 == c3 == 'OUTSIDE' and c2 != 'OUTSIDE'
    print(' ', 'All tests passed.' if good else 'A TEST FAILED. Do not trust the rest.'); return good

def yours():
    print('PART 2. Your sheet'); s = np.array(MAP, float)
    if s.min() <= 0: sys.exit('  every conductance must be above 0')
    p = [tuple(map(float, c)) for c in CONTACTS]; t = [rim(c, WIDTH, HEIGHT) for c in p]; o = np.argsort(t)
    if len(p) != 4 or min(np.diff(np.sort(t))) < 1e-6 or 2*(WIDTH+HEIGHT)-max(t)+min(t) < 1e-6: sys.exit('  four different contacts are needed')
    k = list(o).index(0); turn = [int(o[(k+i) % 4]) for i in range(4)]
    if turn not in ([0, 1, 2, 3], [0, 3, 2, 1]): print('  Note: contacts put into their order along the rim:', [i+1 for i in turn]); p = [p[i] for i in turn]
    (v, e, r), _ = measure(s, WIDTH, HEIGHT, p, n=10)
    if not np.isfinite(v[0]+e[0]): print('  No value v: R_a or R_b is so close to 0 that rounding hides its sign. This is a limit of the program, not a violation.'); return
    show('v', v[0], e[0], s.min(), s.max(), r[0])

def out(v, m, M):
    """how far v lies outside the bounds, as a share of the bound; negative: inside"""
    return np.maximum(m/v, v/M)-1

def search():
    print('PART 3. Random search for a violation (start number %d; contrast of a sheet at most 100)' % SEED)
    rng = np.random.default_rng(SEED); q = np.array(list(itertools.combinations(range(8), 4)))
    count = dict.fromkeys(('all', 'nov', 'near', 'sure', 'raw', 'cor', 'single'), 0); seen = []; tiny = 1e-10
    def test(s, w, p, ref):
        """tests 70 values, counts everything, returns the largest excess after division by the even sheet (above 0: outside)"""
        (v, e, _), (R, eR) = measure(s, w, 1., p, q, 2); (v1, _, _), (R1, e1) = ref; m, M = s.min(), s.max()
        ok = np.isfinite(v+e+v1); v, e, v1 = np.where(ok, v, (m*M)**.5), np.where(ok, e, 0), np.where(ok, v1, 1)
        raw, cor = out(v, m, M), out(v/v1, m, M); x = R1/R; ex = abs(x)*(eR/abs(R)+e1/R1)
        for k, c in (('all', ok), ('nov', ~ok), ('near', ((v-e < m) & (v+e >= m)) | ((v+e > M) & (v-e <= M))), ('sure', (v+e < m) | (v-e > M)),
                     ('raw', raw > tiny), ('cor', cor > tiny), ('single', (x+ex < m) | (x-ex > M))): count[k] += int(np.sum(c))
        seen.append((raw.max(), cor.max(), int(raw.argmax()), int(cor.argmax()), s, w, p)); return cor.max()
    start = []
    while len(start) < SHEETS:
        s = random_map(rng)
        if s.max()/s.min() < 1.01: continue
        w = float(rng.choice([.5, 1, 1, 2])); p = random_points(rng, w, 1., 8); ref = measure(np.ones(s.shape), w, 1., p, q, 2)
        start.append((test(s, w, p, ref), s, w, p, ref))
    print('  %d random sheets, 70 sets of contacts each' % SHEETS)
    print('  control, the same test on one single resistance instead of v: outside in %d of %d' % (count['single'], 70*SHEETS))
    start.sort(key=lambda b: -b[0])
    for d, s, w, p, ref in start[:CLIMBS]:
        for _ in range(STEPS):
            t = s.copy(); m, M = s.min(), s.max(); t[tuple(rng.integers(s.shape))] = m*(M/m)**rng.random()
            if t.max()/t.min() < 1.5: continue
            d2 = test(t, w, p, ref)
            if d2 > d: d, s = d2, t
    print('  %d climbs of up to %d steps from the sheets nearest to a bound (one block changed, kept if v goes further out)' % (min(CLIMBS, SHEETS), STEPS))
    print('  values v tested: %d   no v: %d' % (count['all'], count['nov']))
    print('  outside the bounds by more than the stated error: %d' % count['sure'])
    print('  undecided, closer to a bound than the stated error (on either side): %d' % count['near'])
    print('  outside as computed, with no error allowed for: %d, farthest %.4f %% of the bound' % (count['raw'], 100*max(0, max(b[0] for b in seen))))
    print('  outside after division by v of the even sheet on the same grid: %d, farthest %.4f %%' % (count['cor'], 100*max(0, max(b[1] for b in seen))))
    print('  Farthest outside, followed to finer grids. Outside by (% of the bound; negative = inside) on grid x1, x2, x3:')
    todo = [('A', b[2], b) for b in sorted(seen, key=lambda b: -b[0])[:2]]+[('B', b[3], b) for b in sorted(seen, key=lambda b: -b[1])[:2]]; stay = 0
    for name, i, b in todo:
        s, w, p = b[4:]; m, M = s.min(), s.max(); z = []
        for n in (8, 16, 24):                                             # 8 is the finest grid of the search
            (v, r, _, _), (v1, r1, _, _) = (value(green(c, w, 1., p, n, q[i]), [(0, 1, 2, 3)]) for c in (s, np.ones(s.shape)))
            z.append((out(v[0], m, M), out(v[0]/v1[0], m, M), r[0]/v[0]+r1[0]))
        x, y, r = 100*np.array(z).T; bad = any(k[2] > 100*tiny+r[2] and k[2] > .75*k[1] for k in (x, y)); stay += bad
        print('   %s  as computed %9.5f %9.5f %9.5f   divided %9.5f %9.5f %9.5f  %s' % (name, *x, *y,
              'STAYS OUTSIDE' if bad else 'ends inside' if x[2] <= 0 else 'shrinks; inside after division' if y[2] <= 0 else 'shrinks, not yet inside'))
        if bad: print('      width', w, 'contacts', [p[j] for j in q[i]]); print(repr(s))
    print('   (A: farthest as computed. B: farthest after division. A smooth grid error shrinks to 1/4, then 1/9;\n    a true violation would stay. One that is smaller than the last numbers here could not be seen.)')
    print('  RESULT:', 'no violation found. This is not a proof.' if not stay and not count['sure'] else 'LOOK AT THE NUMBERS ABOVE.')

if __name__ == '__main__':
    t = time.time()
    if not trust(): sys.exit(1)
    yours(); search(); print('time %.0f s' % (time.time()-t), file=sys.stderr)
