"""Mean salt at the gauges on the same days, practice years. Arg: folder"""
import sys, numpy as np, mine as m
D = sys.argv[1]; F = m.flow(D); S = {0: "09380000", 61: "09383100", 88: "09402500", 226: "09404200"}; c = {k: m.salt(D, s)[:m.SHUT] for k, s in S.items()}
for i, j in ((0, 61), (0, 88), (61, 88), (88, 226), (0, 226), (61, 226)):
    ok = np.isfinite(c[i]) & np.isfinite(c[j]); q = F[S[88 if i < 200 and j != 226 else 226]][:m.SHUT][ok]
    if ok.sum() < 20: print(i, j, ok.sum()); continue
    r = c[j][ok] - c[i][ok]; k = np.isfinite(q); a = np.polyfit(1/q[k], r[k], 1) if k.sum() > 30 else (np.nan, np.nan)
    print(f"mile {i}->{j}: days {ok.sum()} salt {c[i][ok].mean():.0f} -> {c[j][ok].mean():.0f}; rise {np.median(r):.0f}; rise = {a[1]:.0f} + {a[0]/12000:.0f}*(12000 cfs/flow); mean flow {np.nanmean(q):.0f}")
