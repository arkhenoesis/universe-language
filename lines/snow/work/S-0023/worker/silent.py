"""S-0023, main worker. Candidate a1: the largest shift of the ring mass by a planet that leaves at most 3 formal sigma. Invented data."""
import io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open(__file__.replace("silent", "ring_planet")).read())
B = S[:, :6] / np.linalg.norm(S[:, :6], axis=0); Q, _ = np.linalg.qr(B); Z = S[:, 6:] - Q @ (Q.T @ S[:, 6:]); g = Z[:, 0]; sr = 1 / np.linalg.norm(g)
for top in (20, 40, 88):
  best = (0,)
  for l in range(0, 360, 2):
    for b in range(-top, top + 1, 2):
        s = Z[:, 1:] @ vec(l, b, 1, 500.); h = g @ s * sr**2; left = np.linalg.norm(s - g * h); M = min(3 / left, 100); best = max(best, (abs(h * M), l, b, M))
  print(f"latitude up to {top}: largest shift {best[0]:.4f} Earth masses of ring ({best[0]/sr:.1f} formal errors), direction {best[1:3]}, planet {best[3]:.1f} Earth masses at 500 au")
