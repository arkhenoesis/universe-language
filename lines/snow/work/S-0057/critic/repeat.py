"""Do the worker's numbers come back, and why 1.29 and not 1.37? Inside 2001-2006 only. usage: python3 -I repeat.py CRITIC MATERIAL"""
import sys; sys.path.insert(0, sys.argv[1])
from base import *
z = load(sys.argv[2]); Y = range(2001, 2007)
def ser(need=1, cover=0., rule="paper"):
    T, S = [], []
    for y in Y: pair(y, y); T.append(rate(z[f"thr{y}"], need, cover)[0]); S.append(sect(z, y, rule))
    return np.concatenate(T), np.concatenate(S)
R = lambda T, S: T[S == 1].mean() / T[S == -1].mean()
T, S = ser(); print("again: ratio %.3f  T %.4f A %.4f mean %.4f  days T/A/neither" % (R(T, S), T[S == 1].mean(), T[S == -1].mean(), T.mean()), (S == 1).sum(), (S == -1).sum(), (S == 0).sum())
print("link number with T=-1, A=+1: %.4f (paper -0.0724)" % np.corrcoef(T, -S)[0, 1])
r = R(T, S); b = np.array([R(T, np.roll(S, k)) for k in range(30, len(T) - 30)]); print("moved along the calendar: sd %.3f one side %.4f two sides %.4f" % (b.std(), (b >= r).mean(), (abs(np.log(b)) >= abs(np.log(r))).mean()))
print("least thunder days a year for a station: stations by year, mean rate, ratio")
for need in (1, 2, 3, 5, 8):
    for cover in (0., .9):
        T, S = ser(need, cover); print(f"  need {need} cover {cover}:", [rate(z[f'thr{y}'], need, cover)[1] for y in Y], "%.4f %.3f" % (T.mean(), R(T, S)))
print("rule for the direction:"); T1, _ = ser()
for rule in ("paper", "loose", "strict", "daily", "daily45", "dailyBy", "dailyBx"):
    _, S = ser(rule=rule); print("  %-8s ratio %.3f  T/A/neither" % (rule, R(T1, S)), (S == 1).sum(), (S == -1).sum(), (S == 0).sum())
_, S = ser(); print("thunder moved by days against the field (+ = thunder later):", [(k, round(R(np.roll(T1, -k), S), 2)) for k in range(-3, 4)])
rng = np.random.default_rng(1); h = []; 
for _ in range(400):
    a, b = [], []
    for y in Y:
        X = z[f"thr{y}"]; X = X[(X == 1).any(1)]; p = rng.permutation(len(X)); a.append(rate(X[p[::2]])[0]); b.append(rate(X[p[1::2]])[0])
    h.append(np.log(R(np.concatenate(a), S) / R(np.concatenate(b), S)))
print("two random halves of the stations: sd of the log of ratio A / ratio B %.3f; so one copy with half the stations is off by %.3f" % (np.std(h), np.std(h) / 2))
top = np.argsort(-T1)[:110]; q = S[top]; print("fullest 110 days: T %d A %d neither %d; ratio without them %.3f" % ((q == 1).sum(), (q == -1).sum(), (q == 0).sum(), R(np.delete(T1, top), np.delete(S, top))))
top = np.argsort(-T1)[:22]; print("ratio without the fullest 22 days %.3f" % R(np.delete(T1, top), np.delete(S, top)))
M = np.concatenate([[datetime.date.fromordinal(datetime.date(y, 1, 1).toordinal() + d).month for d in range(ndays(y))] for y in Y])
for n, m in (("DJF", (12, 1, 2)), ("MAM", (3, 4, 5)), ("JJA", (6, 7, 8)), ("SON", (9, 10, 11))):
    k = np.isin(M, m); print("  %s ratio %.2f, share of thunder %.2f" % (n, R(T1[k], S[k]), T1[k].sum() / T1.sum()))
