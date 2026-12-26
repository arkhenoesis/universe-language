"""Shared parts. Thunder and field are held apart: pair() refuses to set them side by side for the same year outside 2001-2006.
Thunder: GSOD station files (FRSHTT, digit 5). Field: OMNI hourly files 2001-2025 and OMNI daily means 1963-2025."""
import sys, site, os, csv, glob, datetime
sys.path.append(site.getusersitepackages())
import numpy as np
def ndays(y): return 366 if y % 4 == 0 else 365
def build(M):
    out = {}
    for sub in ("y", "y_other"):
        for yd in sorted(glob.glob(f"{M}/gsod/{sub}/*")):
            y = int(os.path.basename(yd)); D = ndays(y); X, ids = [], []
            for p in sorted(glob.glob(yd + "/*.csv")):
                x = np.full(D, -1, np.int8); ids.append(os.path.basename(p)[:5])
                for r in csv.DictReader(open(p)):
                    x[datetime.date.fromisoformat(r["DATE"]).timetuple().tm_yday - 1] = r["FRSHTT"][4] == "1"
                X.append(x)
            out[f"thr{y}"] = np.array(X); out[f"ids{y}"] = np.array(ids)
    for y in range(2001, 2026):
        A = np.loadtxt(f"{M}/omni/h/{y}.dat", usecols=(1, 2, 12, 13)); h = np.full((ndays(y), 24, 2), np.nan)
        for d, k, bx, by in A:
            if bx < 999 and by < 999: h[int(d) - 1, int(k)] = bx, by
        out[f"hr{y}"] = h
    A = np.loadtxt(f"{M}/omni/omni_01_av.dat", usecols=(0, 1, 12, 13))
    for y in range(1963, 2026):
        a = A[A[:, 0] == y]; g = np.full((ndays(y), 2), np.nan)
        for _, d, bx, by in a:
            if bx < 999 and by < 999: g[int(d) - 1] = bx, by
        out[f"da{y}"] = g
    np.savez_compressed(f"{M}/critic/cache.npz", **out)
def load(M):
    p = f"{M}/critic/cache.npz"
    if not os.path.exists(p): build(M)
    z = np.load(p); return {k: z[k] for k in z.files}
def sect(z, y, rule="paper"):
    """+1 = toward the Sun (Bx>0, By<0), -1 = away, 0 = neither or unknown"""
    if rule == "daily":
        g = z[f"da{y}"]; a, b = g[:, 0], g[:, 1]
        return np.where((a > 0) & (b < 0), 1, np.where((a < 0) & (b > 0), -1, 0))
    if rule == "daily45":      # which side of the garden-hose line the daily mean lies on
        g = z[f"da{y}"]; q = g[:, 0] - g[:, 1]; return np.where(np.isnan(q), 0, np.sign(q)).astype(int)
    if rule == "dailyBy": g = -z[f"da{y}"][:, 1]; return np.where(np.isnan(g), 0, np.sign(g)).astype(int)
    if rule == "dailyBx": g = z[f"da{y}"][:, 0]; return np.where(np.isnan(g), 0, np.sign(g)).astype(int)
    h = z[f"hr{y}"]; a, b = h[..., 0], h[..., 1]; ok = ~np.isnan(a)
    f = ((a > 0) & (b < 0)) * 1. - ((a < 0) & (b > 0)) * 1.; k = ok.sum(1)
    m = np.where(k > 0, np.where(ok, f, 0).sum(1) / np.maximum(k, 1), 0); c = {"paper": .3, "strict": .6, "loose": 0.}[rule]
    return np.where(m > c, 1, np.where(m < -c, -1, 0))
def pair(yt, yf):
    assert yt != yf or 2001 <= yt <= 2006, "forbidden pair"
def rate(X, need=1, cover=0.):
    """share of stations with thunder, day by day; a station counts in a year if it logs at least `need` thunder days"""
    q = ((X == 1).sum(1) >= need) & ((X >= 0).mean(1) >= cover); X = X[q]
    return (X == 1).sum(0) / np.maximum((X >= 0).sum(0), 1), int(q.sum())
