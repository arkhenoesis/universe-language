"""Thunder alone and field alone. usage: python3 -I record.py CRITIC MATERIAL"""
import sys; sys.path.insert(0, sys.argv[1])
from base import *
z = load(sys.argv[2]); ty = sorted(int(k[3:]) for k in z if k.startswith("thr"))
base25 = set.intersection(*[set(z[f"ids{y}"]) for y in ty if not 2001 <= y <= 2006 and y >= 1995])
print("THUNDER ALONE. same 25 stations in every year:", len(base25)); print("year files cover>=.9 | of these stations with >=1 >=3 >=5 thunder days | thunder days per station with >=1 | total")
for y in ty:
    X = z[f"thr{y}"]; k = np.isin(z[f"ids{y}"], list(base25)); X = X[k]; g = (X >= 0).mean(1) >= .9; c = (X == 1).sum(1)[g]
    print(y, len(X), int(g.sum()), "|", *(int((c >= n).sum()) for n in (1, 3, 5)), "| %.1f | %d" % (c[c > 0].mean() if (c > 0).any() else 0, c.sum()), "| counts", sorted(c.tolist(), reverse=True))
print("all files 2001-2006: thunder days a year per station, quartiles; and stations with 0:")
for y in range(2001, 2007):
    X = z[f"thr{y}"]; c = (X == 1).sum(1); print(y, len(X), (c == 0).sum(), np.percentile(c[c > 0], [5, 25, 50, 75, 95]))
print("\nFIELD ALONE. days with known direction, T, A by 5 years (daily means); hourly rule against daily rule 2001-2025")
for a in range(1965, 2025, 5):
    s = np.concatenate([sect(z, y, "daily") for y in range(a, a + 5)]); n = np.concatenate([~np.isnan(z[f"da{y}"][:, 0]) for y in range(a, a + 5)]); print(a, "known %.2f T %d A %d" % (n.mean(), (s == 1).sum(), (s == -1).sum()))
h = np.concatenate([sect(z, y) for y in range(2001, 2026)])
for r in ("daily", "daily45", "dailyBy"):
    d = np.concatenate([sect(z, y, r) for y in range(2001, 2026)]); k = (h != 0) & (d != 0); print(" ", r, "both known %.3f, same %.4f" % (k.mean(), (h[k] == d[k]).mean()))
print("share T of T+A by season, by turn of the Sun's poles (field alone)")
E = {"1971-1979 +": range(1971, 1980), "1981-1989 -": range(1981, 1990), "1991-1999 +": range(1991, 2000), "2001-2012 -": range(2001, 2013), "2015-2023 +": range(2015, 2024)}
for n, ys in E.items():
    r = []
    for m in ((12, 1, 2), (3, 4, 5), (6, 7, 8), (9, 10, 11)):
        t = a = 0
        for y in ys:
            s = sect(z, y, "daily"); mo = np.array([datetime.date.fromordinal(datetime.date(y, 1, 1).toordinal() + d).month for d in range(ndays(y))]); k = np.isin(mo, m); t += (s[k] == 1).sum(); a += (s[k] == -1).sum()
        r.append(round(t / (t + a), 2))
    print(" ", n, "DJF MAM JJA SON", r)
