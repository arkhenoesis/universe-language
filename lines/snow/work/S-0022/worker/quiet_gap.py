"""Invented data only. Can the quietness of a mirror gap show that one side copies the other?
Gap of a pair (importer i, partner j) in month t:
  g = level + drift + importer error + leftover (threshold estimates, late revisions, secrecy).
From month 36 on the copying importer loses its own error; the leftover stays.
Statistic: per pair, robust spread of month-to-month steps of g, after/before; median over partners.
Two rules are tried:  A: ratio of the copier below 1/2.  B: ratio of the copier the lowest of all.
"""
import numpy as np
rng = np.random.default_rng(22)
BEFORE, PARTNERS, CONTROLS, RUNS = 36, 26, 22, 400

def spread(x):                      # robust, last axis = months
    s = np.diff(x, axis=-1)
    return np.median(np.abs(s - np.median(s, axis=-1, keepdims=True)), axis=-1)

def world(after, leftover, copier_copies=True, office_shift=0.25):
    n = CONTROLS + 1                # importer 0 is the copier
    T = BEFORE + after
    size = np.exp(rng.normal(np.log(0.08), 0.6, (n, PARTNERS, 1)))   # importer error, pair by pair
    left = leftover * size
    own = size * rng.standard_t(4, (n, PARTNERS, T))
    # every office may get quieter or louder by itself, in all pairs at once
    own[:, :, BEFORE:] *= np.exp(rng.normal(0, office_shift, (n, 1, 1)))
    if copier_copies:
        own[0, :, BEFORE:] = 0
    rest = left * rng.standard_t(4, (n, PARTNERS, T))
    drift = np.cumsum(rng.normal(0, 0.005, (n, PARTNERS, T)), axis=-1)
    g = own + rest + drift
    return np.median(spread(g[:, :, BEFORE:]) / spread(g[:, :, :BEFORE]), axis=1)

print("months after | leftover/own | copier's ratio | A: below 1/2 | B: lowest of 23 | a control below 1/2")
for after in (6, 9, 12):
    for leftover in (0.0, 0.25, 0.5, 1.0, 2.0):
        r = np.array([world(after, leftover) for _ in range(RUNS)])
        low = r[:, 0] < r[:, 1:].min(axis=1)
        print(f"{after:12d} | {leftover:12.2f} | {np.median(r[:,0]):14.2f} | {np.mean(r[:,0]<.5):12.2f} | {low.mean():15.2f} | {np.mean(r[:,1:].min(axis=1)<.5):.2f}")
r = np.array([world(9, 0.5, copier_copies=False) for _ in range(RUNS)])
print("nobody copies, 9 months: A", np.mean(r[:,0]<.5), " B", np.mean(r[:,0]<r[:,1:].min(axis=1)), "(luck: 1/23 = 0.043)")
