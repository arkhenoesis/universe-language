"""S-0056, the locked test (critic/plan_attack.md, section 7). Own reading of the lists, own pairing.
Stages, in this order: check, practice, ten, second, look. Old and new groups of the SAME minimum are paired only
from the stage "practice" on; practice and ten refuse to run twice. Prints counts and shares, no line of the list.
  SUNDATA=folder python3 run.py STAGE"""
import os, sys, glob, datetime as D, collections
import numpy as np
DATA = os.environ["SUNDATA"]; HERE = os.path.dirname(os.path.abspath(__file__))
CR = 27.2753                                   # days, one turn of the Carrington frame seen from the Earth
SILSO = [(1878,12),(1890,3),(1902,1),(1913,7),(1923,8),(1933,9),(1944,2),(1954,4),(1964,10),(1976,3),(1986,9),(1996,8),(2008,12)]
M = [D.date(y, m, 15).toordinal() for y, m in SILSO]
TEN, PRACTICE = list(range(10)), [10, 11, 12]
LO, HI = .152, .167
MAIN = dict(lag=136.4, H=25, half=0, rate=0.)
def wrap(x): return (x + 180) % 360 - 180
def word(x): return "LINK AS PRINTED" if x >= HI else "WEAKER LINK" if x >= LO else "NO LINK AS PRINTED"

def read():
    """one row for each group: first time seen, latitude, longitude in the turning frame"""
    rows = collections.defaultdict(set)
    files = sorted(glob.glob(DATA + "/z/g*.txt")) + [DATA + "/g%d.txt" % y for y in (2014, 2015, 2016)]
    for f in files:
        for l in open(f, errors="replace"):
            try:
                day = D.date(int(l[0:4]), int(l[4:6]), int(l[6:8])).toordinal()
                t = day + float(l[8:12] or .5)
                lat, dist, area, printed = float(l[63:68]), float(l[69:74]), float(l[40:44]), float(l[57:62])
            except ValueError: continue
            name = l[12:20].strip()
            if name in ("", "0"): continue
            rows[name].add((t, lat, dist, area, printed))
    out = []
    for name, r in rows.items():
        last = None
        for a in sorted(r):
            if last is None or a[0] - last > 15: out.append((a[0], a[1], (a[2] - 360 * ((a[0] % CR) / CR)) % 360))
            last = a[0]                        # a number used again after more than 15 days is another group
    return np.array(sorted(out))

def families(G, border=15.):
    F = []
    for m in M:
        y = (G[:, 0] - m) / 365.25; k = np.abs(y) <= 1.5
        g, y = G[k], y[k]; new = np.abs(g[:, 1]) > border - 5 * y
        F.append((g[~new], g[new]))
    return F

SAME_ALLOWED = False
def diffs(o, n, lag=136.4, half=0, rate=0., lagmin=0., H=None):
    """longitude new minus old for all pairs in the window; half 1 same, -1 opposite, 0 both"""
    dt = n[:, 0][None] - o[:, 0][:, None]
    ok = (np.abs(dt) <= lag) & (np.abs(dt) >= lagmin) & (np.abs(np.abs(o[:, 1])[:, None] - np.abs(n[:, 1])[None]) >= 10)
    if half: ok &= (o[:, 1][:, None] * n[:, 1][None] > 0) == (half > 0)
    a, b = np.where(ok)
    return wrap(n[b, 2] - o[a, 2] - rate * dt[a, b])
def scene(F, i, j, s):
    """old family of minimum j, moved by whole rotations to minimum i; new family of i"""
    if i == j: assert SAME_ALLOWED and s == 0; return F[i]
    o = F[j][0].copy(); o[:, 0] += (round((M[i] - M[j]) / CR) + s) * CR
    return o, F[i][1]
def draws(rng, use, n): return [[(i, int(rng.choice([q for q in range(13) if q != i])), int(rng.integers(-4, 5))) for i in use] for _ in range(n)]
def count(F, d, k, pick=None):
    k = dict(k); H = k.pop("H"); r = []
    for i, j, s in d:
        o, n = scene(F, i, j, s)
        if pick: n = n[n[:, 1] * pick > 0]
        x = diffs(o, n, **k); r.append(((np.abs(x) <= H).sum(), len(x)))
    return np.array(r)
def share(c): return c[:, 0].sum() / max(c[:, 1].sum(), 1)
def true(use): return [(i, i, 0) for i in use]
def tell(name, F, use, k, dr, pick=None):
    x = count(F, true(use), k, pick); z = np.array([share(count(F, d, k, pick)) for d in dr]); s = share(x)
    print("%-34s pairs %6d  near %5d  share %.4f | no link %.4f +- %.4f, 95 %% %.4f, 97.5 %% %.4f | distance %+.1f errors, chance %.3f"
          % (name, x[:, 1].sum(), x[:, 0].sum(), s, z.mean(), z.std(), *np.quantile(z, [.95, .975]), (s - z.mean()) / z.std(), (1 + (z >= s).sum()) / (1 + len(z))), flush=True)
    return s, x, z
def each(F, use, dr, k=MAIN):
    x = count(F, true(use), k); z = np.array([count(F, d, k) for d in dr])
    print("minimum | old groups | new groups | pairs | near | share | false pairs: middle, spread | chance")
    for a, i in enumerate(use):
        q = z[:, a, 0] / np.maximum(z[:, a, 1], 1); q = q[z[:, a, 1] > 0]; s = x[a, 0] / max(x[a, 1], 1)
        print("%d | %d | %d | %d | %d | %.3f | %.3f, %.3f | %.2f" % (SILSO[i][0], len(F[i][0]), len(F[i][1]), x[a, 1], x[a, 0], s, q.mean(), q.std(), (1 + (q >= s).sum()) / (1 + len(q))))
def plant(o, n, p, rng):
    """moves the share p of the new groups to the place of an old one (window of the rule), 15 degrees of scatter, only to places in view"""
    n = n.copy(); middle = (-360 * ((n[:, 0] % CR) / CR)) % 360
    for b in np.where(rng.random(len(n)) < p)[0]:
        c = np.where((np.abs(n[b, 0] - o[:, 0]) <= 136.4) & (np.abs(np.abs(o[:, 1]) - abs(n[b, 1])) >= 10))[0]
        for a in rng.permutation(c)[:12]:
            x = o[a, 2] + rng.normal(0, 15)
            if abs(wrap(x - middle[b])) <= 80: n[b, 2] = x % 360; break
    return n

def check(F):
    sys.path.insert(0, os.path.join(HERE, "..", "critic")); import own
    C = own.families(own.groups()); print("groups: mine %d, critic %d; families equal: %s" % (len(G), len(own.groups()),
        all(np.array_equal(f[q][:, :2], c[q][:, :2]) for f, c in zip(F, C) for q in (0, 1))))
    rng = np.random.default_rng(1); bad = n = 0
    for k, c in ((MAIN, dict(lag=136.4, H=25, hem=0)), (dict(lag=14, H=20, half=1, rate=0.), dict(lag=14, H=20, hem=1))):
        for d in draws(rng, range(13), 150):
            m = count(F, d, k); t = np.array([[q.sum() for q in own.pair(i, j, C, s, **c)] for i, j, s in d]); bad += (m != t).any(1).sum(); n += len(d)
    print("same false draws, my program against the critic's: %d scenes, %d differ" % (n, bad))
    dr = draws(np.random.default_rng(56), TEN, 1000); z = np.array([share(count(F, d, MAIN)) for d in dr])
    print("no link, 1000 false draws, ten minima: %.4f +- %.4f, 95 %% %.4f, 97.5 %% %.4f (must be 0.141 +- 0.005)" % (z.mean(), z.std(), *np.quantile(z, [.95, .975])))
    print("   words: as printed %.1f  weaker %.1f  no link %.1f percent" % (100*np.mean(z >= HI), 100*np.mean((z >= LO) & (z < HI)), 100*np.mean(z < LO)))
    for p in (.2, .5):
        q = []
        for d in dr[:150]:
            h = t = 0
            for i, j, s in d:
                o, n = scene(F, i, j, s); x = diffs(o, plant(o, n, p, rng)); h += (np.abs(x) <= 25).sum(); t += len(x)
            q.append(h / t)
        q = np.array(q); print("planted %.1f: %.4f +- %.4f; as printed %.0f  weaker %.0f  no link %.0f percent" % (p, q.mean(), q.std(), 100*np.mean(q >= HI), 100*np.mean((q >= LO) & (q < HI)), 100*np.mean(q < LO)))

if __name__ == "__main__":
    stage = sys.argv[1]; out = os.path.join(HERE, "run_%s.txt" % stage)
    before = dict(practice="check", ten="practice", second="ten", look="ten").get(stage)
    if before: assert os.path.getsize(os.path.join(HERE, "run_%s.txt" % before)), "wrong order"
    if stage in ("practice", "ten"): assert not os.path.exists(out), "this stage runs once"
    G = read(); F = families(G); SAME_ALLOWED = stage != "check"
    sys.stdout = open(out, "w")
    if stage == "check": check(F)
    if stage in ("practice", "ten"):
        use = PRACTICE if stage == "practice" else TEN
        dr = draws(np.random.default_rng(1000 + len(use)), use, 1000)
        s, x, z = tell("main number, %d minima" % len(use), F, use, MAIN, dr)
        print("word:", word(s) if stage == "ten" else word(s) + " (borders were made for ten minima; practice only)"); each(F, use, dr)
    if stage == "second":
        dr = draws(np.random.default_rng(2001), TEN, 1000)
        tell("main number, other draws", F, TEN, MAIN, dr)
        tell("14 days, 20 degrees, same half", F, TEN, dict(lag=14, H=20, half=1, rate=0.), dr); print("   line fixed before: 0.146")
        tell("same half", F, TEN, dict(MAIN, half=1), dr); tell("opposite halves", F, TEN, dict(MAIN, half=-1), dr)
        tell("new group north", F, TEN, MAIN, dr, 1); tell("new group south", F, TEN, MAIN, dr, -1)
        tell("frame 14.43 degrees a day", F, TEN, dict(MAIN, rate=14.43 - .9856 - 360 / CR), dr)
        few = [i for i in TEN if i not in (6, 8, 9)]; tell("without 1944, 1964, 1976", F, few, MAIN, draws(np.random.default_rng(2002), few, 1000))
        for b in (12., 18.):
            s = tell("border of the families %+d" % (b - 15), families(G, b), TEN, MAIN, dr)[0]; print("   word:", word(s))
    if stage == "look":
        dr = draws(np.random.default_rng(3001), TEN, 1000); edges = np.arange(-180, 181, 30)
        def curve(d, k):
            h = sum(np.histogram(diffs(*scene(F, *q), **k), edges)[0] for q in d); return h / h.sum()
        for nm, k in (("0 to 136.4 days", {}), ("60 to 200 days", dict(lag=200., lagmin=60.))):
            x = curve(true(TEN), k); z = np.array([curve(d, k) for d in dr]); m, e = z.mean(0), z.std(0); t = (x - m) / e
            print("LOOK, share of pairs by longitude new minus old,", nm); print("from | true | false | spread | distance in errors")
            for a in range(12): print("%+4d | %.4f | %.4f | %.4f | %+.1f" % (edges[a], x[a], m[a], e[a], t[a]))
            top = np.abs((z - m) / e).max(1); print("largest distance %.1f; false draws with one as large: %.2f" % (np.abs(t).max(), np.mean(top >= np.abs(t).max())))
        tell("LOOK lag 60 to 200 days, 25 deg", F, TEN, dict(lag=200., lagmin=60., H=25, half=0, rate=0.), dr)
        # a slow second way for the main number, pair by pair
        a = b = 0
        for i in TEN:
            for t, la, lo in F[i][0]:
                for u, lb, l2 in F[i][1]:
                    if abs(u - t) <= 136.4 and abs(abs(la) - abs(lb)) >= 10: b += 1; e = abs(lo - l2); a += min(e, 360 - e) <= 25
        print("slow second way, main number: near %d of %d = %.4f" % (a, b, a / b))
    if stage == "odd":                         # added AFTER the result, only to look for a fault; changes no number above
        dr = draws(np.random.default_rng(4001), TEN, 1000); W = {b: families(G, b) for b in (12., 15., 18.)}
        for b in (12., 18.):
            z = np.array([share(count(W[b], d, MAIN)) - share(count(F, d, MAIN)) for d in dr]); s = share(count(W[b], true(TEN), MAIN)) - share(count(F, true(TEN), MAIN))
            print("border %+d: step of the share %+.4f; the same false draws step %+.4f +- %.4f; as large or larger %.3f" % (b - 15, s, z.mean(), z.std(), np.mean(np.abs(z - z.mean()) >= abs(s - z.mean()))))
        c = {b: count(W[b], true(TEN), MAIN) for b in W}
        print("minimum: near/pairs at border -3, 0, +3")
        for a, i in enumerate(TEN): print(SILSO[i][0], *["%d/%d=%.3f" % (*c[b][a], c[b][a, 0] / c[b][a, 1]) for b in (12., 15., 18.)])
        x = count(F, true(TEN), MAIN); print("one minimum left out:", *["%d %.4f" % (SILSO[i][0], share(np.delete(x, a, 0))) for a, i in enumerate(TEN)])
