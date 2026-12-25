"""S-0051 repair: what can the counts tell? Reads only the invented years of groups_sim.py."""
import json, numpy as np
from scipy.stats import poisson, chi2
G = [json.load(open("groups_sim_seed%d.json" % k)) for k in (1, 2, 3, 4)]
m = lambda f: float(np.mean([f(g) for g in G]))
P = 0.914778                                             # millions of orbits in the printed search
print("chance groups per invented year of 960,000 (12 jittered clocks, 4 years) | true order, nothing planted")
for w in ("tight", "narrow"):
    for h, lab in enumerate(("outside showers", "showers, not peak", "peak nights GEM PER QUA")):
        print("  %-7s %-24s 3+ %8.2f | %7.2f    4+ %7.2f | %6.2f" % (w, lab, m(lambda g: g[w]["jitter"][h][0]), m(lambda g: g[w]["true"][h][0]), m(lambda g: g[w]["jitter"][h][1]), m(lambda g: g[w]["true"][h][1])))
w = "printed"; print("  window as wide as the printed table, no limit of distance: 4+ outside %.1f, showers %.0f, peak %.0f" % tuple(m(lambda g: g[w]["true"][h][1]) for h in range(3)))
for r in ("0.01", "0.05"):
    print("  double entries %s + cut meteors %s: 3+ outside showers %.0f without guard, %.2f with guard" % (r, r, m(lambda g: g["double %s guard False" % r][0][0]), m(lambda g: g["double %s guard True" % r][0][0])))
print("  end to end, share found of 300 planted: 3+ %.2f, 4+ %.2f" % tuple(m(lambda g: g["end to end: share of 300 planted groups found (3+, 4+)"][i]) for i in (0, 1)))
print("  chance pairs of one direction, 30-200 km, 10 s, per year: %.0f" % m(lambda g: g["chance pairs 30-200 km, 10 s"]))
eff = {(w, q): [m(lambda g: g["found printed-like %s loss %.1f" % (w, q)][i]) for i in (0, 1)] for w in ("tight", "narrow") for q in (0, .3, .6)}
print("share of printed-like groups found (3+, 4+):", {"%s loss %.1f" % k: [round(x, 2) for x in v] for k, v in eff.items()})
false = 0.5                                              # false groups per year from double entries, at most
arms = {"outside showers, tight, 3+": ("tight", 0, 0, 3, false), "showers without peaks, narrow, 3+": ("narrow", 1, 0, 7, false), "peak nights, narrow, 3+": ("narrow", 2, 0, 6, false)}
k = np.arange(0, 1500)
for N, years in ((1.9, 2), (3.8, 3)):                    # 3.8 million: chance taken as three full years (cautious)
    print("\n=== %.1f million meteors" % N)
    for a, (w, h, i, c, fa) in arms.items():
        b = years*(m(lambda g: g[w]["jitter"][h][i])+fa); r0 = c/P; lo, hi = chi2.ppf(.025, 2*c)/2/P, chi2.ppf(.975, 2*c+2)/2/P
        ncrit = np.argmax(poisson.sf(k-1, b) < .01)      # so many groups are needed to say "seen"
        print("%s: printed %d = %.1f per million (%.1f to %.1f); chance+false %.1f; 'seen' from %d groups" % (a, c, r0, lo, hi, b, ncrit))
        for q in (0, .3, .6):
            e = eff[w, q][i]; up = np.array([chi2.ppf(.95, 2*n+2)/2-b for n in k[:400]])/N/e       # 95 percent upper limit
            low = np.array([chi2.ppf(.05, 2*n)/2-b if n else 0 for n in k[:400]])/N/e
            row = []
            for t in (r0, lo, 1., 0.):
                p = poisson.pmf(k[:400], b+t*N*e); row.append("%.1f/M: seen %.2f, below printed %.2f, above 1/M %.2f" % (t, p[k[:400] >= ncrit].sum(), p[up < r0].sum(), p[low > 1].sum()))
            print("   loss %.1f (finds %.2f; limit if only chance: %.1f/M) | " % (q, e, up[int(round(b))]) + " | ".join(row))
print("\n=== physics")
for kd in ("chips", "four equal"):
    T = m(lambda g: g["breakup "+kd]["lookback_days_3"]); T4 = m(lambda g: g["breakup "+kd]["lookback_days_4"]); f = lambda c: np.round(np.mean([g["breakup "+kd][c] for g in G], 0), 2).tolist()
    print("%s: look-back %.2f days for 3+, %.2f for 4+; age (10,50,90%%) %s days; parting %s m/s; parent magnitude %s" % (kd, T, T4, f("age_days"), f("parting_m_s"), f("parent_mag")))
    print("   groups per million: " + ", ".join("%d years -> %.2f" % (y, 1e6*T/365.25/y) for y in (14000, 21700)) + "; printed 3.3 per million needs a life of %.0f years" % (T/365.25/3.28e-6))
    for N, lim in ((1.9, 3.0), (3.8, 3.0)): print("   none seen outside showers in %.1f million (70%% of them): life longer than %.0f years (95%%), with 30%% loss about %.0f" % (N, .7*N*1e6*T/365.25/lim, .7*N*1e6*T/365.25/lim*eff["tight", .3][0]/eff["tight", 0][0]))
