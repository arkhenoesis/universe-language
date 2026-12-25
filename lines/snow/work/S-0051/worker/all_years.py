"""Same verdict rule as power_pairs.py, scaled to all years 2019 to 2026 (3.8 million)."""
import numpy as np
from scipy.stats import poisson
import power_pairs as p
for N in (1_900_000, 3_800_000):
    b = 5.3*N/1.9e6
    for eff in (0.43, 0.215):
        for rate in (p.R_FREQ, p.R_RARE, 0):
            k = np.arange(0, 200); w = poisson.pmf(k, b+rate*N*eff); out = {}
            for q, c in zip(k, w):
                if c > 1e-6: z = p.verdict(q, b, eff, N); out[z] = out.get(z, 0)+c
            print(N, eff, "%.1f per million" % (1e6*rate), {a: round(float(c), 2) for a, c in out.items()})
