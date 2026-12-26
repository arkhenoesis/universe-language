"""Shares of words against truth. usage: python3 -I words.py CRITIC FILES"""
import sys, site; sys.path.append(site.getusersitepackages()); import numpy as np
R = np.concatenate([np.load(p) for p in sys.argv[2:]], 1)
K = ["true 0.90", "true 1.00", "true 1.10", "true 1.20", "true 1.23", "true 1.29", "true 1.37", "true 1.50", "1.29 minus poles only", "1.50 minus poles only", "1.29 turns with the poles", "1.29 summer only", "1.50 summer only", "1.29 big days only", "1.50 big days only"]
print("worlds each:", R.shape[1]); print("%-26s %s" % ("", "middle ratio: whole, minus, plus, 75-00, 07-24, raw | sd of log: the same | own error"))
for k, r in zip(K, R): print("%-26s" % k, *("%.2f" % x for x in np.exp(np.median(r[:, :6], 0))), "|", *("%.3f" % x for x in r[:, :6].std(0)), "| %.3f" % r[:, 6].mean())
def word(x, s, lo, hi): return np.where((x > np.log(hi)) & (x > 1.645 * s), 1, np.where(x < np.log(lo), -1, 0))
for lo, hi in ((1.15, 1.22), (1.10, 1.15), (1.08, 1.15), (1.10, 1.18)):
    print(f"\nwords: 'not seen again' < {lo}; 'seen again' > {hi} and beats 95 % of swapped fields.   not / cannot tell / seen")
    for k, r in zip(K, R): w = word(r[:, 0], r[:, 6], lo, hi); print("   %-26s %.3f %.3f %.3f" % (k, *[(w == v).mean() for v in (-1, 0, 1)]))
lo, hi = 1.10, 1.15; print(f"\nborders {lo}, {hi}: other choices. share of worlds whose word changes, share that flips from one end to the other; middle ratio")
A = ["side of the 45-degree line", "By alone", "field of day and next day", "a quarter more field missing", "season over 61 days", "each year same weight", "to 2016 only"]
for i in (1, 2, 4, 6):
    w = word(R[i][:, 0], R[i][:, 6], lo, hi); print("  ", K[i]); 
    for j, a in enumerate(A): v = word(R[i][:, 7 + j], R[i][:, 6], lo, hi); print("      %-30s changes %.3f flips %.3f middle %.3f" % (a, (v != w).mean(), (v * w == -1).mean(), np.exp(np.median(R[i][:, 7 + j]))))
    v = word(R[i][:, 5], R[i][:, 6], lo, hi); print("      %-30s changes %.3f flips %.3f middle %.3f" % ("season NOT divided out", (v != w).mean(), (v * w == -1).mean(), np.exp(np.median(R[i][:, 5]))))
s = (R[1][:, 1] - R[1][:, 2]).std(); print("\nminus poles / plus poles: sd of log without link %.3f; share beyond 1.96 sd:" % s)
for k, r in zip(K, R): d = r[:, 1] - r[:, 2]; print("   %-26s middle %.2f  beyond, either side %.3f" % (k, np.exp(np.median(d)), (abs(d) > 1.96 * s).mean()))
s = R[1][:, 1].std(); print("\nminus poles alone (15 years, the paper's poles): share under 1.05 / over 1.15 and over 1.645 sd")
for k, r in zip(K, R): print("   %-26s %.3f %.3f" % (k, (r[:, 1] < np.log(1.05)).mean(), ((r[:, 1] > np.log(1.15)) & (r[:, 1] > 1.645 * s)).mean()))
