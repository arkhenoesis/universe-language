"""Critic 1, S-0009, Conjecture K attacked along directions. No grid. Fixed seed. Run: timeout 120 python3 attackK.py"""
import numpy as np, mpmath as mp, random
mp.mp.dps = 60; rnd = random.Random(9); rng = np.random.default_rng(9)
# 1. one round spot in the middle, radius r, m = (s-1)/(s+1): the first order in m r^2 is blind to wave 3. Hand: P_3 = -(m + 2 m^2) r^4
def rings_P(D, n, N=64):                                   # P = |1-z|^2 exp(2 sum D_k cos k t); coefficient of wave n
    f = lambda t: (2-2*mp.cos(t))*mp.exp(2*sum(d*mp.cos((k+1)*t) for k, d in enumerate(D)))
    return mp.fsum(f(2*mp.pi*j/N)*mp.cos(2*mp.pi*j*n/N) for j in range(N))/N
print("1. spot in the middle, r = 0.03, P_3/r^4 against -(m+2m^2):")
for m in (.1, .5, 1, -.2, -.5, -.8):
    r = mp.mpf('.03'); D = [2*m*r**(2*k)/k/(1+m*r**(2*k)) for k in range(1, 9)]; print("   m=%5.2f  %9.5f  %9.5f" % (m, rings_P(D, 3)/r**4, -(m+2*m*m)))
# 2. two small inner spots, eight contacts, weights a that both spots do not see at first order
print("2. two inner spots z1, z2, 8 contacts, p(z1) = p(z2) = 0: a.P.a / beta^2 against -sum Im(z)^2 |sum a/(x-z)^2|^2 w_j^2")
for t in range(4):
    x = sorted(mp.mpf(rnd.uniform(-3, 3)) for _ in range(8)); z = [mp.mpc(rnd.uniform(-2, 2), rnd.uniform(.3, 2)) for _ in "ab"]; w = [mp.mpf(rnd.uniform(.3, 1)) for _ in "ab"]
    a = [mp.re(mp.fprod((xi-zz)*(xi-mp.conj(zz)) for zz in z))/mp.fprod(xi-xj for xj in x if xj != xi) for xi in x]
    hand = -sum(wj**2*zz.imag**2*abs(mp.fsum(ai/(xi-zz)**2 for ai, xi in zip(a, x)))**2 for zz, wj in zip(z, w)); out = []
    for b in (mp.mpf('1e-6'), mp.mpf('1e-9')):
        K = lambda s, u: (s-u)**2*mp.exp(b*sum(wj*mp.re(1/((zz-s)*(mp.conj(zz)-u))) for zz, wj in zip(z, w)))
        out.append(mp.fsum(ai*aj*K(xi, xj) for ai, xi in zip(a, x) for aj, xj in zip(a, x))/b**2)
    print("   ", [mp.nstr(o, 10) for o in out], mp.nstr(hand, 10))
# 3. rim spots: half discs and half rings around a rim point, any radii and conductances. P = (t-s)^2 exp(sum E_k (ts)^k), t = 1/distance.
#    In powers of t this is a chain matrix; K <=> exactly one positive eigenvalue. Every cut-off of the chain is an exact test.
#    The chain splits into even and odd steps, so the signs of the pivots d_n = -2c_(n-1) - c_(n-2)^2/d_(n-2) decide (d_1 = -2, d_4 = -2c_3; the
#    block of steps 0 and 2 always has one positive and one negative). K for all contacts outside the spot <=> every pivot <= 0.
#    A first version in ordinary numbers "broke" K in 484 of 3000 cases: rounding only (q - 1 below 1e-16). So 250 digits here.
def margin(r, s, M=30):                                    # least -d_n/(2c_(n-1)); <= 0 breaks K. r: radii, s: conductances, core outwards; 1 outside
    E = []
    for k in range(1, M+1):
        q = s[0]
        for i in range(1, len(s)+1):
            o = s[i] if i < len(s) else mp.mpf(1); X = (r[i-1]/(r[i] if i < len(r) else 1))**(2*k); m = (o-q)/(o+q)*X; q = o*(1-m)/(1+m)
        E.append(2*(q-1)/(q+1)/k)
    c = [mp.mpf(1)]
    for n in range(1, M+1): c.append(mp.fsum((j+1)*E[j]*c[n-1-j] for j in range(n))/n)
    d = {1: mp.mpf(-2), 4: -2*c[3]}; low = mp.mpf(1) if c[3] > 0 else mp.mpf(-1)
    for n in [*range(3, M, 2), *range(6, M, 2)]:
        d[n] = -2*c[n-1]-c[n-2]**2/d[n-2]; low = min(low, -d[n]/abs(2*c[n-1]))
        if d[n] >= 0: break
    return low
mp.mp.dps = 250; bad = 0; top = mp.inf; best = None
def spot(l, g): return [mp.mpf(1)-mp.mpf(10)**(-abs(v)) for v in np.cumsum(np.abs(l))], [1+mp.mpf(10)**v for v in g]
for t in range(400):
    n = int(rng.integers(1, 5)); p = (rng.uniform(.01, 2, n), rng.uniform(-6, 5, n)); v = margin(*spot(*p)); bad += v <= 0
    if v < top: top, best = v, p
start = top
for t in range(500):                                       # climb down from the worst case
    p = (np.abs(best[0]+rng.normal(0, .15, len(best[0]))), np.clip(best[1]+rng.normal(0, .8, len(best[1])), -9, 9)); v = margin(*spot(*p)); bad += v <= 0
    if v < top: top, best = v, p
print("3. rim spots of 1 to 4 half rings, 400 random cases and 500 steps of a climb: broken", bad, "| least margin %.4f, after the climb %.4f" % (start, top))
print("   full contrast %.4f (hand: (n+1)/(2n) at step n)" % margin([mp.mpf(1)-mp.mpf('1e-40')], [mp.mpf(10)**60]), "| poorer half disc 0.8: %.2f" % margin([mp.mpf('.9')], [mp.mpf('.8')])); mp.mp.dps = 60
# 4. border from rim to rim: 1 on the left, s on the right, contacts crowded at the jump down to 1e-12, exact formula, 60 digits
def G(x, y, s):
    if x*y < 0: return -2/(1+s)*mp.log(abs(x-y))
    c, k = (s, (s-1)/(s+1)) if x > 0 else (mp.mpf(1), (1-s)/(s+1)); return -(mp.log(abs(x-y))+k*mp.log(abs(x+y)))/c
bad = 0; tot = 0; least = mp.inf
for t in range(1500):
    n = 4+t % 5; s = 1+mp.mpf(10)**rnd.uniform(-8, 6); mode = t % 3; x = []
    for _ in range(n):
        e = rnd.uniform(-12, 0) if mode == 0 else rnd.uniform(-1, 1); x.append(rnd.choice((-1, 1))*mp.mpf(10)**e)
    if mode == 2: x = [v if i > 2 else x[0]*(1+mp.mpf(10)**-rnd.uniform(3, 9)*(i+1)) for i, v in enumerate(x)]
    P = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            if i != j: P[i, j] = mp.exp(-2*G(x[i], x[j], s))
    d = mp.det(P)*(-1)**(n-1); tot += 1; bad += d <= 0
print("4. border at the rim, contacts next to the jump:", tot, "cases, wrong sign of the determinant:", bad)
# 5. algebra of the flow, pointwise: curve X(z) in 5 dimensions, weights with sum a = 0 and sum a X = 0
f = lambda z: np.array([np.cos(z), np.sin(z), .4*np.cos(2*z), .4*np.sin(2*z), .2*np.cos(3*z+1)]); err = 0
for _ in range(200):
    x = rng.uniform(0, 6.28, 8); z = rng.uniform(0, 6.28); X = np.array([f(v) for v in x]); a = np.linalg.svd(np.c_[np.ones(8), X].T)[2][6:].T@rng.normal(size=2)
    h = 1e-5; r = X-f(z); pz = (r**2).sum(1); q = (((X-f(z+h))**2).sum(1)-((X-f(z-h))**2).sum(1))/(2*h)/pz; P = ((X[:, None]-X[None])**2).sum(2)
    L = (a*q)@P@(a*q); R = -2*(((a*q)[:, None]*r).sum(0)**2).sum(); err = max(err, abs(L-R)/(abs(R)+1e-9))
print("5. sum a a P q q = -2 |sum a q r|^2 at null weights, largest relative error %.0e" % err)
