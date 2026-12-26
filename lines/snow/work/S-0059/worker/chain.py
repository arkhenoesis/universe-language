"""PRACTICE chain, Chattahoochee below Buford Dam: days by which the weekly flow wave passes each station later than at Norcross,
beside the salt gap at each station. Same blocks for both. Args: flow folder, salt folder."""
import sys, numpy as np, weekwave as w
fq, fc = sys.argv[1:3]
S = [("02335000", "Norcross"), ("02335880", "Powers Ferry"), ("02336000", "Atlanta"), ("02337170", "Fairburn (below Atlanta's treatment plants)")]
b0 = w.blocks(w.load(f"{fq}/02335000.q"), 7, 4)
for s, n in S:
    q = w.load(f"{fq}/{s}.q"); bq = w.blocks(q, 7, 4); c = w.load(f"{fc}/{s}.c"); bc = w.blocks(c, 7, 4)
    print(f"{n:45s} wave later than Norcross by %.2f +- %.2f d (n %d)" % w.gap(b0, bq, 7, +1), " salt gap %.2f +- %.2f d" % w.gap(bq, bc)[:2], f" mean salt {np.exp(np.nanmean(c)):.0f} uS/cm")
    # does the gap stand in both halves of the years?
    h = len(bq) // 2; print(" " * 45, "first half %.2f +- %.2f, second half %.2f +- %.2f" % (w.gap(bq[:h], bc[:h])[:2] + w.gap(bq[h:], bc[h:])[:2]))
