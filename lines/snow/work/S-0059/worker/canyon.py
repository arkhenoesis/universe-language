"""PRACTICE: Colorado River below Glen Canyon Dam, 1986-2007. Known from print (USGS FS 168-97, dye of May 1991):
Lees Ferry to Gneiss Canyon, 235 miles: wave 1.67 days, water 4.33 days. The steady salt springs of the
Little Colorado join at mile 61. Arg: folder."""
import sys, datetime as dt, numpy as np, weekwave as w
w.D0 = dt.date(1986, 10, 1).toordinal(); w.N = dt.date(2007, 9, 30).toordinal() - w.D0 + 1
d = sys.argv[1]
S = [("09380000", 0, "Lees Ferry"), ("09383100", 61, "above Little Colorado"), ("09402500", 88, "near Grand Canyon"), ("09404200", 226, "above Diamond Creek")]
per = (4.33 - 1.67) / 235
q0 = None
for wk in (4, 8):
    print(f"blocks of {wk} weeks")
    for s, mi, nm in S:
        q, c = w.load(f"{d}/{s}.00060"), w.load(f"{d}/{s}.00095")
        for P in (6, 7, 8):
            bq, bc = w.blocks(q, P, wk), w.blocks(c, P, wk); both = np.isfinite(bq) & np.isfinite(bc)
            bq2, bc2 = np.where(both, bq, np.nan), np.where(both, bc, np.nan)
            a, sa, n = w.wave(bq2); k, sk, _ = w.wave(bc2); g, sg, _ = w.gap(bq2, bc2, P)
            print(f"{nm:22s} mile {mi:3d} week of {P}: n {n:3d} flow {abs(a):.4f} ({abs(a)/sa:4.1f}) salt {abs(k):.4f} ({abs(k)/sk:4.1f}) gap {g:5.2f} +- {sg:4.2f} d" +
                  (f"   forecast from the dam {mi*per+.17:4.2f}, from the springs {max(0,mi-61)*per:4.2f}" if P == 7 else ""))
