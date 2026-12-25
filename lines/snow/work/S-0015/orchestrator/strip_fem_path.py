"""The critic's sheets, found again by kind and number."""
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../critic'))
import strip_fem as f
A, B, K = f.A, f.B, f.K
def pick(H, kind, number):
    f.H = H; f.rng = np.random.default_rng(3)
    for k in ('mixed', 'two values', 'better spot', 'worse spot', 'thin bridge'):
        for i in range(25):
            c = 10**f.rng.uniform(.5, 5); s = f.sheet(k, c); x2, x4 = (f.rng.integers(-2*K, 2*K+1)/K for _ in range(2))
            if (k, i) == (kind, number): return s, x2, x4
