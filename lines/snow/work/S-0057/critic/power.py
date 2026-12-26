"""Makes worlds with known truth and keeps their numbers. usage: python3 -I power.py CRITIC MATERIAL SEED WORLDS OUT.npy
columns: whole, minus poles, plus poles, 1975-2000, 2007-2024, raw whole, own error; then the whole with other choices"""
import sys; sys.path.insert(0, sys.argv[1])
from worlds import *
seed, n, out = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; rng = np.random.default_rng(1000 + seed)
def both(y):   # field of the day and the next day together (another day border)
    g = z[f"da{y}"]; q = np.nanmean(np.stack([g[:-1], g[1:]]), 0) if len(g) else g; q = np.vstack([q, g[-1:]]); a, b = q[:, 0], q[:, 1]; return np.where((a > 0) & (b < 0), 1, np.where((a < 0) & (b > 0), -1, 0))
import warnings; warnings.simplefilter("ignore")
ALT = {"45": {y: sect(z, y, "daily45")[:365] for y in TEST}, "By": {y: sect(z, y, "dailyBy")[:365] for y in TEST}, "two days": {y: both(y)[:365] for y in TEST}}
ty = np.array(TEST); mi, pl = np.isin(ty, list(MINUS)), np.isin(ty, list(PLUS)); old = ty <= 2000
KINDS = [("all", f) for f in (.9, 1., 1.1, 1.2, 1.23, 1.29, 1.37, 1.5)] + [("minus only", 1.29), ("minus only", 1.5), ("turns", 1.29), ("summer only", 1.29), ("summer only", 1.5), ("big days only", 1.29), ("big days only", 1.5)]
R = np.zeros((len(KINDS), n, 7 + 7))
for a, (kind, f) in enumerate(KINDS):
    for b in range(n):
        T, S = world(TEST, rng, f, kind); E = expect(T); g = lambda k: logR(T[k], S[k], E[k])
        v = [logR(T, S, E), g(mi), g(pl), g(old), g(~old), logR(T, S, np.ones_like(T)), null_swap(T, S, E, 365, rng, 150).std()]
        v += [logR(T, np.array([ALT[r][y] for y in TEST]), E) for r in ALT]
        lose = S * (rng.random((len(TEST), 31)) > .25).repeat(12, 1)[:, :365]; v.append(logR(T, lose, E))          # another quarter of the field missing
        v.append(logR(T, S, expect(T, 61))); w = T.mean(1, keepdims=True); v.append(logR(T / w, S, E / w))             # season 61 days; every year the same weight
        k = ty <= 2016; v.append(g(k)); R[a, b] = v
np.save(out, R)
