"""As sunquake.py, but with the paper's own instrument: hourly density of SOHO's proton monitor, averaged by day.
Quakes 1996-2016 only (NZ, Alaska, California left out). After 2016 only days of solar wind are counted.
usage: python3 -I sohoquake.py FOLDER omni_01_av.dat usgs_folder soho_folder"""
import sys, io, contextlib, glob, os, datetime
sys.path.insert(0, sys.argv[1]); 
with contextlib.redirect_stdout(io.StringIO()):
    from sunquake import *
s = np.zeros(len(n)); h = np.zeros(len(n))
for p in glob.glob(sys.argv[4] + "/**/*.txt", recursive=True):
    for l in open(p, encoding="latin-1"):
        f = l.split()
        try: yy = int(f[0]); y = 1900 + yy if yy > 90 else 2000 + yy; doy = int(f[3][:3]); v = float(f[4]); d = float(f[5])
        except (ValueError, IndexError): continue
        t = datetime.date(y, 1, 1).toordinal() + doy - 1 - D0
        if 0 <= t < len(n) and v > 0 and d > 0: s[t] += d; h[t] += 1
q = np.where(h > 0, s / np.maximum(h, 1), np.nan)
print("SOHO days 1996-2016:", np.isfinite(q[:P]).sum(), "(paper: 6472); of these with under 12 hours:", ((h[:P] > 0) & (h[:P] < 12)).sum(), "; after 2016:", np.isfinite(q[P:]).sum())
b = np.isfinite(q) & np.isfinite(n); print("SOHO against OMNI, same day: correlation %.2f, middle ratio %.2f" % (np.corrcoef(q[b], n[b])[0, 1], np.median(q[b] / n[b])))
def cond2(x, th):  # last known day above, today known and not above
    return cond(np.where(np.isfinite(x), x, -1), th) & np.isfinite(x)
x = q[:P]; ok = np.isfinite(x)
print("in the paper's years; limit, days, later days | all: R, sd, chance | without followers: R, sd, chance")
for th in (8, 10, 11, 12, 12.7, 13.3, 14, 15, 15.5, 16, 17):
    c = cond2(x, th); later = cond2(q[P - 1:], th)[1:].sum(); out = []
    for k in (perday(E), perday(L)):
        r = R(k, c, ok); z = np.array([R(np.roll(k, a), c, ok) for a in SH]); out += [r, z.std(), (np.sum(z >= r) + 1) / 4001]
    print(f"{th:5.1f} {c.sum():5d} {later:5d}  |  {out[0]:.3f} {out[1]:.3f} {out[2]:.4f}  |  {out[3]:.3f} {out[4]:.3f} {out[5]:.4f}")
for a, z in ((1996, 2005), (2006, 2016)):
    i, j = datetime.date(a, 1, 1).toordinal() - D0, datetime.date(z, 12, 31).toordinal() - D0 + 1
    for th in (13.3, 15.5):
        c = cond2(x, th)[i:j]; print(a, z, th, "days", c.sum(), " R all %.3f  without followers %.3f" % tuple(R(perday(w)[i:j], c, ok[i:j]) for w in (E, L)))
