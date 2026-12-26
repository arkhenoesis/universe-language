"""Printed claim (Owens and others 2014): British thunder is 40-60 % more frequent when the Sun's magnetic field near
the Earth points toward the Sun (T) than away from it (A). Years 2001-2006, the years of the paper, ONLY.
Of 2007-2025 only the direction of the field is read, never thunder beside it.
usage: python3 -I thunder.py FOLDER gsod/y omni/h"""
import sys, site, csv, glob, datetime
sys.path.append(site.getusersitepackages())
import numpy as np
def sectors(y):
    D = (datetime.date(y + 1, 1, 1) - datetime.date(y, 1, 1)).days; s = np.zeros(D); k = np.zeros(D)
    for l in open(f"{sys.argv[3]}/{y}.dat"):
        f = l.split(); bx, by = float(f[12]), float(f[13])
        if bx > 999 or by > 999: continue
        d = int(f[1]) - 1; k[d] += 1; s[d] += (bx < 0 and by > 0) * 1 - (bx > 0 and by < 0) * 1
    m = np.where(k > 0, s / np.maximum(k, 1), 0); return np.where(m > .3, 1, np.where(m < -.3, -1, 0))
thr, sta = {}, {}
for y in range(2001, 2007):
    D = (datetime.date(y + 1, 1, 1) - datetime.date(y, 1, 1)).days; a = np.zeros(D); b = np.zeros(D); q = 0
    for p in glob.glob(f"{sys.argv[2]}/{y}/*.csv"):
        R = [(datetime.date.fromisoformat(r["DATE"]).timetuple().tm_yday - 1, r["FRSHTT"][4] == "1") for r in csv.DictReader(open(p))]
        if any(t for _, t in R):
            q += 1
            for d, t in R: a[d] += t; b[d] += 1
    thr[y] = a / np.maximum(b, 1); sta[y] = q
Y = sorted(thr); T = np.concatenate([thr[y] for y in Y]); S = np.concatenate([sectors(y) for y in Y])
def ratio(T, S): return T[S == -1].mean() / T[S == 1].mean()
if __name__ == "__main__":
    print("stations that log thunder, by year:", [sta[y] for y in Y])
    print("mean thunder-day rate %.4f (paper 0.0210); days T %d, A %d, neither %d" % (T.mean(), (S == -1).sum(), (S == 1).sum(), (S == 0).sum()))
    print("T %.4f (paper 0.0240)  A %.4f (paper 0.0175)  ratio %.3f (paper 1.37)" % (T[S == -1].mean(), T[S == 1].mean(), ratio(T, S)))
    print("ratio by year:", [round(ratio(thr[y], sectors(y)), 2) for y in Y])
    top = np.argsort(-T); print("share of all thunder on the fullest 1 %% / 5 %% of days: %.2f / %.2f" % (T[top[:22]].sum() / T.sum(), T[top[:110]].sum() / T.sum()))
    rng = np.random.default_rng(57); r = ratio(T, S); N = len(T)
    a = np.array([ratio(rng.permutation(T), S) for _ in range(10000)])
    # real noise: the field of whole years set beside the thunder of other years, and moved along the calendar
    b = np.array([ratio(T, np.roll(S, k)) for k in range(30, N - 30)])
    print("chance, days shuffled one by one (paper's way): sd %.3f, share as large %.4f" % (a.std(), (a >= r).mean()))
    print("chance, field moved along the calendar        : sd %.3f, share as large %.4f, either way %.4f" % (b.std(), (b >= r).mean(), (abs(np.log(b)) >= abs(np.log(r))).mean()))
    F = {y: sectors(y) for y in range(2007, 2026)}
    print("2007-2025, days T, A, neither:", *[sum((f == v).sum() for f in F.values()) for v in (-1, 1, 0)])
    def world(f, ys):
        t, s = [], []
        for y in ys:
            x = thr[Y[rng.integers(6)]][:365].copy(); g = F[y][:365]; x = np.roll(x, rng.integers(-20, 21))
            if f > 1: x = x * ~((g == 1) & (rng.random(365) > 1 / f))
            t.append(x * rng.uniform(.6, 1.4)); s.append(g)
        return ratio(np.concatenate(t), np.concatenate(s))
    for name, ys in (("2007-2025, 19 years", range(2007, 2026)), ("38 years (2007-2025 twice, stands for 1981-2000 too)", list(range(2007, 2026)) * 2)):
        print(name)
        for f in (1.0, 1.1, 1.2, 1.3, 1.37, 1.5):
            w = np.array([world(f, ys) for _ in range(1500)])
            print(f"  true {f:.2f}: middle {np.median(w):.2f} sd {w.std():.3f}; 'not as printed' (<1.15) {np.mean(w < 1.15):.2f}, cannot tell {np.mean((w >= 1.15) & (w <= 1.22)):.2f}, 'as printed' (>1.22) {np.mean(w > 1.22):.2f}")
