"""Printed claim (Marchitelli and others 2020): more quakes (M 5.6+) on the first day after the
solar wind's proton density falls below about 15.5 per cm3.
Years 1996-2016 only, the years of the paper. New Zealand, Alaska, California are left out.
For 2017-2026 only days of solar wind are counted; no quake of these years was asked for.
usage: python3 -I sunquake.py FOLDER omni_01_av.dat usgs_folder"""
import sys, site, csv, glob, datetime, math
sys.path.insert(0, sys.argv[1]); sys.path.append(site.getusersitepackages())
import numpy as np
D0 = datetime.date(1996, 1, 1).toordinal(); D1 = datetime.date(2016, 12, 31).toordinal(); DE = datetime.date(2026, 11, 30).toordinal()
n = np.full(DE - D0 + 1, np.nan)
for l in open(sys.argv[2]):
    f = l.split(); t = datetime.date(int(f[0]), 1, 1).toordinal() + int(f[1]) - 1
    if D0 <= t <= DE and float(f[23]) < 999: n[t - D0] = float(f[23])
P = D1 - D0 + 1
print("days with density 1996-2016: %d of %d; 2017 to Nov 2026: %d of %d" % (np.isfinite(n[:P]).sum(), P, np.isfinite(n[P:]).sum(), len(n) - P))
Q = {}
for p in glob.glob(sys.argv[3] + "/?.csv"):
    for r in csv.DictReader(open(p, encoding="utf-8")):
        if r["type"] != "earthquake": continue
        t = datetime.datetime.fromisoformat(r["time"].rstrip("Z"))
        Q[r["id"]] = (t.toordinal() + (t.hour * 60 + t.minute) / 1440, float(r["latitude"]), float(r["longitude"]), float(r["mag"]), float(r["depth"] or 0))
E = np.array(sorted(Q.values()))
def lone(E):
    """drop a quake if a larger or earlier equal one was within R km in the T days before (Gardner-Knopoff windows)"""
    keep = np.ones(len(E), bool); la, lo = np.radians(E[:, 1]), np.radians(E[:, 2])
    for i in np.argsort(-E[:, 3], kind="stable"):
        if not keep[i]: continue
        m = E[i, 3]; R = 10 ** (0.1238 * m + 0.983); T = 10 ** (0.032 * m + 2.7389) if m >= 6.5 else 10 ** (0.5409 * m - 0.547)
        c = np.clip(np.sin(la[i]) * np.sin(la) + np.cos(la[i]) * np.cos(la) * np.cos(lo - lo[i]), -1, 1)
        keep &= ~((6371 * np.arccos(c) < R) & (abs(E[:, 0] - E[i, 0]) < T) & (np.arange(len(E)) != i))
    return E[keep]
def perday(E): return np.bincount((E[:, 0].astype(int) - D0), minlength=P)[:P].astype(float)
def cond(x, th):
    c = np.zeros(len(x), bool); c[1:] = (x[:-1] > th) & (x[1:] <= th); return c
def R(k, c, ok): return k[c & ok].mean() / k[ok & ~c].mean()
L = lone(E); print("quakes", len(E), "after taking out followers", len(L))
rng = np.random.default_rng(57)
x = n[:P]; ok = np.isfinite(x)
SH = rng.integers(60, P - 60, 4000)
print("limit  days(1996-2016)  days(2017-2026) | all quakes: R, noise sd, chance | without followers: R, noise sd, chance")
for th in (10, 11, 12, 12.7, 13.3, 14, 15, 15.5, 16, 17):
    c = cond(x, th); c2 = cond(n[P - 1:], th)[1:]; out = []
    for k in (perday(E), perday(L)):
        r = R(k, c, ok); z = np.array([R(np.roll(k, s), c, ok) for s in SH]); out += [r, z.std(), (np.sum(z >= r) + 1) / 4001]
    print(f"{th:5.1f} {c.sum():6d} {c2.sum():10d}          |  {out[0]:.3f}  {out[1]:.3f}  {out[2]:.4f}  |  {out[3]:.3f}  {out[4]:.3f}  {out[5]:.4f}")
for a, b in ((1996, 2005), (2006, 2016)):
    i, j = datetime.date(a, 1, 1).toordinal() - D0, datetime.date(b, 12, 31).toordinal() - D0 + 1
    for th in (13.3, 15.5):
        c = cond(x, th)[i:j]; print(a, b, th, "days", c.sum(), " R all %.3f  without followers %.3f" % tuple(R(perday(q)[i:j], c, ok[i:j]) for q in (E, L)))
