"""An invented world of patents in which NOTHING changes from year to year.
Question: if all references to patents before 1976 are struck out (as in the
data of the quarrel), how far does the disruption number CD5 seem to fall from
1980 to 2010 - with all patents, and with only those that keep a reference?
No measured data. All settings are guesses of ours."""
import random, sys, math
from multiprocessing import Pool

def world(a):
    seed, nref, lag, copy, N = a
    rnd = random.Random(seed)
    Y0, Y1 = 1900, 2015
    refs, year = [], []
    start = {}
    for y in range(Y0, Y1 + 1):
        start[y] = len(refs)
        for _ in range(N):
            s = set()
            k = min(int(rnd.expovariate(1 / nref)) + 1, 60)     # at least one true reference
            tries = 0
            while len(s) < k and y > Y0 and tries < 5 * k:
                tries += 1
                if s and rnd.random() < copy:                    # take over a reference of a reference
                    r = rnd.choice(tuple(s))
                    if refs[r]: s.add(rnd.choice(refs[r]))
                    continue
                t = y - 1 - int(rnd.expovariate(1 / lag))
                if t >= Y0: s.add(start[t] + rnd.randrange(N))
            refs.append(tuple(s)); year.append(y)
    n = len(refs)
    cited = [[] for _ in range(n)]
    for i, s in enumerate(refs):
        for r in s: cited[r].append(i)
    out = {}
    for cut in (Y0, 1976):
        for y in (1980, 1985, 1990, 2000, 2010):
            allv, keep, zero = [], [], 0
            for p in range(start[y], start[y] + N):
                own = {c for c in cited[p] if year[c] <= y + 5}
                old = [r for r in refs[p] if year[r] >= cut]
                viaref = {c for r in old for c in cited[r] if y < year[c] <= y + 5}
                B = len(own & viaref); F = len(own) - B; R = len(viaref - own)
                if F + B + R == 0: continue
                cd = (F - B) / (F + B + R)
                allv.append(cd)
                if old: keep.append(cd)
                else: zero += 1
            m = sum(keep) / len(keep)
            sd = math.sqrt(sum((v - m) ** 2 for v in keep) / len(keep))
            out[cut, y] = (sum(allv) / len(allv), m, zero / len(allv), sd)
    return a, out

if __name__ == "__main__":
    jobs = [(1, nref, lag, copy, 1000) for nref in (5, 10) for lag in (6, 12) for copy in (0.2, 0.5)]
    print("mean CD5: all | only with a kept reference | share with none | sd of the kept ones")
    with Pool(8) as p:
        for a, out in p.imap(world, jobs):
            print(f"\ntrue references about {a[1]+0.5}, mean age about {a[2]} years, copied {a[3]}")
            for cut in (1900, 1976):
                print("  all references known" if cut == 1900 else "  references before 1976 struck out")
                for y in (1980, 1985, 1990, 2000, 2010):
                    print("   %d  %.3f | %.3f | %.2f | %.2f" % ((y,) + out[cut, y]))
                print("   change 1980 to 2010: all %.3f, kept %.3f" % (
                    out[cut, 2010][0] - out[cut, 1980][0], out[cut, 2010][1] - out[cut, 1980][1]))
