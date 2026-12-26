"""How often does each way of reckoning chance cry 'link' at 5 percent, when thunder and field have nothing to do with each other?
usage: python3 -I chance.py CRITIC MATERIAL SEED WORLDS"""
import sys; sys.path.insert(0, sys.argv[1])
from worlds import *
seed, n = int(sys.argv[3]), int(sys.argv[4]); rng = np.random.default_rng(seed)
def run(name, pick, div):
    hit = {}; val = []
    for _ in range(n):
        ys = pick(); T, S = world(ys, rng); E = expect(T) if div else np.ones_like(T); r = logR(T, S, E); val.append(r); L = 365 if len(ys) > 8 else 73
        N = {"days shuffled one by one (paper)": null_days(T, S, E, rng), "field moved along the calendar": null_roll(T, S, E), "27-day turns shuffled": null_swap(T, S, E, 27, rng)}
        if len(ys) > 8: N["fields of other years, same day"] = null_swap(T, S, E, 365, rng)
        for k, v in N.items(): hit.setdefault(k, []).append(((v >= r).mean() < .05, (v <= r).mean() < .05, abs(r - np.median(v)) > np.quantile(abs(v - np.median(v)), .95), v.std()))
        for L2 in (27, 365):
            if L2 == 365 and len(ys) < 9: continue
            b = boot(T, S, E, L2, rng); hit.setdefault(f"blocks of {L2} days drawn again", []).append((r > 1.645 * b.std(), r < -1.645 * b.std(), abs(r) > 1.96 * b.std(), b.std()))
    print(f"{name}; season divided out: {div}; {n} worlds; middle ratio {np.exp(np.median(val)):.3f}, true sd of log {np.std(val):.3f}")
    for k, v in hit.items(): v = np.array(v, float).mean(0); print("   %-34s says T>A %.3f  says A>T %.3f  either %.3f  own sd %.3f" % (k, *v))
six = lambda: (lambda a: [y for y in range(a, a + 6)])(rng.choice([1975, 1981, 1987, 1993, 2007, 2013, 2019]))
for div in (False, True): run("6 years", six, div); run("44 years", lambda: TEST, div)
