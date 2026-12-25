#!/usr/bin/env python3
"""S-0020: how wide is the uncertainty? No data needed. Only the standard library."""
from math import comb, exp, lgamma, log


def tail(n, k, p):                                   # chance of k or more of n
    return sum(comb(n, j) * p**j * (1 - p)**(n - j) for j in range(k, n + 1))


def solve(f):                                        # f grows with p
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return lo


def exact(n, k):                                     # exact 95 percent range (Clopper and Pearson)
    low = 0.0 if k == 0 else solve(lambda p: tail(n, k, p) - 0.025)
    high = 1.0 if k == n else solve(lambda p: tail(n, k + 1, p) - 0.975)
    return low, high


def lbeta(a, b):
    return lgamma(a) + lgamma(b) - lgamma(a + b)


def really(n, k, found, cuts):
    """k pages stand among n. The readers found `found` of `cuts` planted losses. How many of the n pages really have one?
    Every number from 0 to n is equally likely beforehand; the share that is found has a flat beginning too. No false hits."""
    a, b = found + 1, cuts - found + 1
    w = [0.0 if t < k else exp(log(comb(t, k)) + lbeta(a + k, b + t - k) - lbeta(a, b)) for t in range(n + 1)]
    total, run, marks = sum(w), 0.0, []
    for t, x in enumerate(w):
        run += x / total
        while len(marks) < 3 and run >= (0.025, 0.5, 0.975)[len(marks)]: marks.append(t)
    return marks


print("1. If the pages are draws from one way of shortening: exact 95 percent range of the share")
for n in (65, 66, 70):
    print(f"   n={n}: " + "  ".join(f"{k}: {100*exact(n,k)[0]:.0f}-{100*exact(n,k)[1]:.0f}%" for k in (0, 3, 6, 10, 15, 20)))
print("2. Planted losses found, of 12: range of the share that is found")
print("   " + "  ".join(f"{k}: {100*exact(12,k)[0]:.0f}-{100*exact(12,k)[1]:.0f}%" for k in (6, 8, 9, 10, 11, 12)))
print("3. How many of these 65 pages really have a loss? low, middle, high (95 percent)")
for found in (8, 9, 11, 12):
    print(f"   {found:2d} of 12 found: " + "  ".join(f"{k} stand: {'/'.join(map(str, really(65, k, found, 12)))}" for k in (0, 3, 6, 10, 15)))
print("4. Cold reader finds 0, 1, 2, 3 more on 12 pages: exact range")
print("   " + "  ".join(f"{k}: {100*exact(12,k)[0]:.0f}-{100*exact(12,k)[1]:.0f}%" for k in (0, 1, 2, 3)))
