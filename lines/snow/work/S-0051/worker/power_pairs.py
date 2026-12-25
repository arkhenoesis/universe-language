"""S-0051 power estimate, INVENTED data only. No measured meteor is read here.

Question: do meteoroids break up in the last days before the Earth so often
that a big network sees "twins" (same direction, same speed, seconds apart,
seen by a shared station)?
Part 1: how many days back can such twins be seen? (geometry)
First design (all meteors, output in first_design.out) had no power: about 215
chance pairs, nearly all from the peak nights of two strong showers. The
second design (second_design.out) left out the two strong showers only: still
about 160 chance pairs, no power. The third (third_design.out) left out every
meteor near the centre of an active shower: 0.5 chance pairs, but only 13 percent
of the twins found. This is the fourth: same, with a wider cut in direction and a
milder rule against double entries (see passes()).
Part 2: invented catalogue with clouds, showers and double entries; planted
        twins; count in the true time order against shifted clocks; verdict.
"""
import numpy as np, sys
from math import erf
from scipy.stats import poisson
DAY = 86400.0
R_FREQ = 16/914778      # groups per meteor, 16 candidates (Ashimbekova+ 2025) / IAU MDC orbits
R_RARE = 1e-6           # upper value, Vaubaillon+ 2023
N_MET  = 1_900_000      # 2025: 966,063 in print; 2026 taken as equal
TMIN, TMAX, DMAX = 2.0, 15.0, 300.0     # seconds, seconds, km
ANG, DV = 1.2, 0.06     # degrees, relative speed

def share(d):           # chance that one station also sees the twin at d km (ASSUMED)
    return 0.7*np.exp(-(d/150.0)**2)

def passes(rng, dt, d):
    """guard against one meteor entered twice. A double entry has the same place, so
    2 s < |dt|: more than 20 km apart, or a station that saw both one after the other;
    |dt| < 2 s: such a station AND more than 5 km apart"""
    both = rng.random(len(d)) < share(d)
    return np.where(dt > TMIN, (d > 20) | both, both & (d > 5)) & (dt < TMAX) & (d < DMAX)

def unit(rng, n):
    x = rng.normal(size=(n, 3)); return x/np.linalg.norm(x, axis=1)[:, None]

def window(rng, n=400_000, tmax=40.0):
    """days of look-back: integral over age of the chance to see the twin"""
    t = rng.uniform(0, tmax, n)*DAY
    w = 10**rng.uniform(-1.5, 0, n)               # parting speed 0.03 to 1 m/s
    a = 10**rng.uniform(-6.5, -5.3, n)            # difference of light push, m/s^2
    sep = unit(rng, n)*(w*t)[:, None]
    sep[:, 0] += 0.5*a*t**2                       # away from the Sun = x
    v = rng.uniform(15e3, 65e3, n); u = unit(rng, n)
    along = (sep*u).sum(1); perp = np.linalg.norm(sep - along[:, None]*u, axis=1)
    dt = np.abs(along)/v; d = perp/1e3*1.3
    ok = share(d)*(d < DMAX)
    return tmax*np.mean(ok*(dt < TMAX)), tmax*np.mean(ok*(dt < TMAX)*(dt > TMIN))

CENTRES = []; WEAK = np.zeros((25, 3))
def catalogue(rng, n, nights=700):
    """one row per meteor: t[s], x,y[km], direction (unit vector), speed"""
    reg = rng.choice(3, n, p=[.6, .28, .12])
    act = 1+.4*np.sin(np.arange(nights)/365*2*np.pi)
    for c in (222, 587): act[c-3:c+4] *= [1.5, 2, 3, 4, 3, 2, 1.5]     # a strong summer shower
    for c in (347, 697): act[max(c-2, 0):c+3] *= [2, 4, 7, 5, 2]       # a strong winter shower
    night = rng.choice(nights, n, p=act/act.sum())
    # clouds: every 250 km cell opens and shuts by the hour (makes clumps in time)
    t = np.empty(n); x = np.empty(n); y = np.empty(n); todo = np.arange(n)
    sky = rng.random((nights, 3, 7, 7, 10)); base = rng.random((nights, 3, 7, 7))
    openp = (0.5*sky + 0.5*base[..., None])
    while len(todo):
        m = len(todo); h = rng.uniform(0, 10, m); xx = rng.uniform(0, 1750, m); yy = rng.uniform(0, 1750, m)
        ok = openp[night[todo], reg[todo], (xx//250).astype(int), (yy//250).astype(int), h.astype(int)] > .55
        g = todo[ok]; t[g] = h[ok]*3600; x[g] = xx[ok]; y[g] = yy[ok]; todo = todo[~ok]
    t += night*DAY + reg*DAY/3.0                  # regions never overlap in time here
    # directions: six wide sporadic sources, 25 weak showers, two strong ones
    src = unit(rng, 6); k = rng.choice(6, n); dirn = src[k] + rng.normal(0, .25, (n, 3))
    speed = np.clip(rng.normal(np.array([28, 28, 60, 60, 35, 20])[k], 6), 12, 72)
    act_sh = rng.random(n) < .22
    centre = unit(rng, 25); vs = rng.uniform(18, 68, 25); j = night % 365//15 % 25
    dirn[act_sh] = centre[j[act_sh]] + rng.normal(0, .02, (act_sh.sum(), 3)); speed[act_sh] = vs[j[act_sh]]*(1+rng.normal(0, .015, act_sh.sum()))
    WEAK[:] = centre; CENTRES[:] = [(222, centre[0]), (347, centre[1])]
    for c, uu, vv in ((222, centre[0], 59.), (347, centre[1], 34.)):
        s = (np.abs(night % 365-c) <= 3) & (rng.random(n) < .6)
        dirn[s] = uu + rng.normal(0, .015, (s.sum(), 3)); speed[s] = vv*(1+rng.normal(0, .01, s.sum()))
    dirn /= np.linalg.norm(dirn, axis=1)[:, None]
    return [t, x, y, dirn, speed]

def noise(rng, dirn, speed):
    n = len(speed); s = np.radians(np.where(rng.random(n) < .8, .3, 1.0))   # error with a wide tail
    d = dirn + rng.normal(size=(n, 3))*s[:, None]; d /= np.linalg.norm(d, axis=1)[:, None]
    return d, speed*(1+rng.normal(0, np.where(rng.random(n) < .8, .008, .03)))

def plant(rng, cat, m):
    """m twins that a network could have seen: |dt| and distance drawn from the geometry"""
    if m == 0: return cat, 0
    t, x, y, d, v = cat; i = rng.choice(len(t), m, replace=False)
    dt = rng.exponential(3.5, m)*rng.choice([-1, 1], m)           # 90 percent below 8 s, as printed
    r = np.abs(rng.normal(0, 90, m)); ph = rng.uniform(0, 2*np.pi, m)
    return [np.r_[t, t[i]+dt], np.r_[x, x[i]+r*np.cos(ph)], np.r_[y, y[i]+r*np.sin(ph)],
            np.r_[d, d[i]], np.r_[v, v[i]]], m

def quiet(t, d):
    """drop showers: within 5 degrees of a centre while it is active"""
    n = (t//DAY).astype(int) % 365; keep = np.ones(len(t), bool)
    keep &= ~((d*WEAK[n//15 % 25]).sum(1) > np.cos(np.radians(5)))
    for c, u in CENTRES: keep &= ~((np.abs(n-c) <= 4) & (d@u > np.cos(np.radians(5))))
    return keep

def count(rng, t, x, y, d, v, shift):
    """pairs with | |dt| - shift | inside the window; far nights cannot pair"""
    o = np.argsort(t); t, x, y, d, v = t[o], x[o], y[o], d[o], v[o]; tot = 0
    if shift: lo = np.searchsorted(t, t+shift-TMAX); hi = np.searchsorted(t, t+shift+TMAX)
    else: lo = np.arange(len(t))+1; hi = np.maximum(lo, np.searchsorted(t, t+TMAX))
    for k in range(int((hi-lo).max())):
        i = np.nonzero(lo+k < hi)[0]; j = lo[i]+k
        r = np.hypot(x[i]-x[j], y[i]-y[j]); q = r < DMAX; i, j, r = i[q], j[q], r[q]
        q = (d[i]*d[j]).sum(1) > np.cos(np.radians(ANG)); i, j, r = i[q], j[q], r[q]
        q = np.abs(v[i]-v[j]) < DV*(v[i]+v[j])/2; i, j, r = i[q], j[q], r[q]
        tot += passes(rng, np.abs(t[j]-t[i]-shift), r).sum()
    return tot/(2 if shift else 1)     # a shifted clock looks to both sides

def upper(n, b):
    s = np.linspace(0, 200, 4001); return s[np.argmax(poisson.cdf(n, b+s) < .05)]
def lower(n, b):
    if n == 0: return 0.
    s = np.linspace(0, 200, 4001); p = poisson.sf(n-1, b+s); return s[np.argmax(p > .05)]

def verdict(n, b, eff, N):
    lo, up = lower(n, b)/eff/N, upper(n, b)/eff/N
    if lo > 2*R_RARE and up >= R_FREQ/2: return "frequent"
    if up < R_FREQ/2: return "not frequent"
    return "cannot tell"

if __name__ == "__main__":
    rng = np.random.default_rng(51)
    full, cut = window(rng)
    print("PART 1 look-back in days, all |dt|<15 s: %.2f ; with 2 s<|dt|<15 s: %.2f" % (full, cut))
    print("twins expected per million meteors if every loss leaves a visible twin in 1 of 3 cases:")
    for tau in (1500, 14000, 21700, 300000):
        print("   lifetime %7d years: %.3f" % (tau, 1e6*full/365.25/tau/3))
    shifts = [30, 60, 90, 120, 150, 180, 240, 300]
    eff_list, bgs, zero = [], [], []
    print("PART 2 %d meteors, %.1f / %.1f planted groups expected" % (N_MET, R_FREQ*N_MET, R_RARE*N_MET))
    print("run; nothing planted in 'true order'")
    for r in range(6):
        cat = catalogue(rng, N_MET); d, v = noise(rng, cat[3], cat[4]); k = quiet(cat[0], d)
        c0 = [a[k] for a in cat[:3]]+[d[k], v[k]]
        n0 = count(rng, *c0, 0); b = np.mean([count(rng, *c0, s) for s in shifts])
        # share found: plant 20000 twins, look only at the planted pairs themselves
        c2, m = plant(rng, cat, 20000); d, v = noise(rng, c2[3], c2[4]); n = len(cat[0])
        T = c2[0]
        # partner of twin q is the meteor with the same true direction row
        idx = {tuple(row): q for q, row in enumerate(c2[3][n:])}
        par = np.full(20000, -1)
        for q0, row in enumerate(map(tuple, c2[3][:n])):
            if row in idx: par[idx[row]] = q0
        q = np.arange(n, n+20000); ok = quiet(T[q], d[q]) & quiet(T[par], d[par])
        dt = np.abs(T[q]-T[par]); rr = np.hypot(c2[1][q]-c2[1][par], c2[2][q]-c2[2][par])
        ok &= passes(rng, dt, rr) & ((d[q]*d[par]).sum(1) > np.cos(np.radians(ANG)))
        ok &= (np.abs(v[q]-v[par]) < DV*(v[q]+v[par])/2)
        eff_list.append(ok.mean()); bgs.append(b); zero.append(n0)
        print("%3d  kept %.2f  background %6.1f  true order %4d  share of twins found %.3f" % (r, k.mean(), b, n0, ok.mean()), flush=True)
    b = np.mean(bgs); eff = np.mean(eff_list)
    print("background %.1f, true order without twins %.1f, share of planted twins found %.2f" % (b, np.mean(zero), eff))
    for e2, name in ((eff, "as simulated"), (eff/2, "network loses half of close twins, and we know it")):
        print("--", name)
        for rate, lab in ((R_FREQ, "frequent 17.5/million"), (R_FREQ/3, "a third of it"), (R_RARE, "rare 1/million"), (0, "none")):
            k = rng.poisson(b + rate*N_MET*e2, 20000); out = {}
            vals, cnt = np.unique(k, return_counts=True)
            for q, c in zip(vals, cnt): z = verdict(q, b, e2, N_MET); out[z] = out.get(z, 0)+c/20000
            print("  truth %-24s" % lab, {a: round(float(c), 3) for a, c in out.items()})
