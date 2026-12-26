"""The proposed words on the same worlds. usage: python3 -I final.py CRITIC FILES
seen: whole >= 1.15 and beats 95 % of swaps | not: whole < 1.10, minus poles < 1.15, and the two poles differ by less than 1.96 sd | else cannot tell
last column: the two poles differ by more than 1.96 sd (second number, own word)"""
import sys, site; sys.path.append(site.getusersitepackages()); import numpy as np
R = np.concatenate([np.load(p) for p in sys.argv[2:]], 1)
K = ["true 0.90", "true 1.00", "true 1.10", "true 1.20", "true 1.23", "true 1.29", "true 1.37", "true 1.50", "1.29 minus poles only", "1.50 minus poles only", "1.29 turns with the poles", "1.29 summer only", "1.50 summer only", "1.29 big days only", "1.50 big days only"]
s = (R[1][:, 1] - R[1][:, 2]).std(); L = np.log
print("%-26s not  cannot  seen | poles differ" % "")
for k, r in zip(K, R):
    t = abs(r[:, 1] - r[:, 2]) > 1.96 * s; seen = (r[:, 0] >= L(1.15)) & (r[:, 0] > 1.645 * r[:, 6]); no = ~t & (r[:, 0] < L(1.10)) & (r[:, 1] < L(1.15))
    print("%-26s %.3f %.3f %.3f | %.3f" % (k, no.mean(), 1 - no.mean() - seen.mean(), seen.mean(), t.mean()))
