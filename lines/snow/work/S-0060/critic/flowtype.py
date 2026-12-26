"""Flow alone: is 'top 5 % of the month' a flood at all? Args: folder"""
from load import *; import sys
S = load(sys.argv[1]); r = []; z = 0
for s, x in S.items():
    q = x["q"]; v = []
    for m in range(12):
        k = q[(CM == m) & ~np.isnan(q)]; md = np.median(k); v.append(np.percentile(k, 95) / md if md > 0 else np.inf)
    r.append(np.median(v)); z += (q[~np.isnan(q)] <= 0).mean() > .05
r = np.array(r); print("month's 95th percentile over its median, median of 12 months: stations", len(r), "min/median/max", np.round([r.min(), np.median(r), r.max()], 1), "below 2:", (r < 2).sum(), "below 3:", (r < 3).sum(), "more than 5 % of days without flow or negative:", z)
