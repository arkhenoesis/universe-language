#!/usr/bin/env python3
"""Critic of S-0020: how often does each outcome come out? Exact binomials; readers find a share s of losses,
condemn a share f of good pages (after the judge). Simplification: cuts, core pages and repaired pages behave alike."""
from math import comb
b = lambda n, k, p: comb(n, k) * p**k * (1 - p)**(n - k)
def outcome(true, s, f, n=65, coldfinds=0.9):
    kd = [sum(b(true, i, s) * b(n - true, k - i, f) for i in range(max(0, k - n + true), min(true, k) + 1)) for k in range(n + 1)]
    cuts = [b(12, i, s) for i in range(13)]; fine = sum(b(12, j, f) for j in range(3))
    count = sum(cuts[8:]) * fine
    left = true * (1 - s) / n * coldfinds                      # chance that one cold page adds a hit, about
    rare = sum(cuts[11:]) * fine * sum(kd[:4]) * (1 - left)**12
    common = count * sum(kd[10:])
    return 1 - count, rare, count - rare - common, common
print("true losses, share found, share of good pages condemned -> no count / rare / between / common (percent)")
for true in (0, 2, 6, 10, 20):
    for s, f in ((0.6, 0), (0.8, 0), (0.9, 0), (0.9, 0.05), (0.9, 0.10), (0.9, 0.15)):
        print(f"  {true:2d}  {s:.1f}  {f:.2f}  -> " + " / ".join(f"{100*x:3.0f}" for x in outcome(true, s, f)))
print("0 to 2 of 12 repaired pages condemned: upper 95 percent limit (one-sided) of the share of good pages condemned")
for j in (0, 1, 2):
    lo, hi = 0, 1
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if sum(b(12, i, m) for i in range(j + 1)) > 0.05 else (lo, m)
    print(f"  {j}: {100*lo:.0f} percent, that is up to {65*lo:.0f} of 65 pages")
