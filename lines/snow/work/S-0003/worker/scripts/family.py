"""Real sizes, star distance, 3 kinds. Family: kinds 0 and 1 'pull the same way', kind 2 against both.
(0 or 1, r) + (2, s): signed number a r - s: positive -> (same kind, (a r - s)/a), negative -> (2, s - a r).
(0, r) + (1, s), r >= s: (0, g) with g = r - c s; r < s: (1, s - c r). Fixed seed; largest defect by random draws + local climb."""
import numpy as np
rng = np.random.default_rng(3)
def add(k, r, l, s, a, c):
    same = k == l; two = (k == 2) | (l == 2); swap = l < k
    k1, r1, l1, s1 = np.where(swap, l, k), np.where(swap, s, r), np.where(swap, k, l), np.where(swap, r, s)
    d = a*r1-s1; kA = np.where(d >= 0, k1, 2); rA = np.where(d >= 0, d/a, -d)
    big = r1 >= s1; kB = np.where(big, k1, l1); rB = np.where(big, r1-c*s1, s1-c*r1)
    return np.where(same, k, np.where(two, kA, kB)), np.where(same, r+s, np.where(two, rA, rB))
def defect(K, R, a, c):
    x = add(*add(K[0], R[0], K[1], R[1], a, c), K[2], R[2], a, c); y = add(K[0], R[0], *add(K[1], R[1], K[2], R[2], a, c), a, c)
    return np.where(x[0] == y[0], abs(x[1]-y[1]), x[1]+y[1])/R.sum(0)
T = np.array([(i, j, k) for i in range(3) for j in range(3) for k in range(3)]).T
def worst(a, c, m=4000, steps=12):
    K = np.repeat(T, m, 1); R = rng.exponential(1, (3, K.shape[1]))*np.where(K == 2, a, 1)*np.exp(rng.normal(size=(3, K.shape[1]))*.7); R /= R.sum(0)
    # exact borders matter: include the special ratios 1, a
    d = defect(K, R, a, c); h = .1
    keep = np.argsort(-d.reshape(27, m), 1)[:, :60]+m*np.arange(27)[:, None]; K, R, d = K[:, keep.ravel()], R[:, keep.ravel()], d[keep.ravel()]
    for _ in range(steps*12):
        N = abs(R*(1+h*rng.normal(size=R.shape))); N /= N.sum(0); e = defect(K, N, a, c); ok = e > d; R[:, ok] = N[:, ok]; d[ok] = e[ok]; h *= .955
    i = d.argmax(); return d[i], K[:, i], R[:, i]
if __name__ == '__main__':
    print('check, pleccative rule (a = 1, c = 1):', round(worst(1, 1)[0], 4))
    best = (9,)
    for a in np.arange(1, 5.1, .25):
        row = [(worst(a, c, 1500, 8)[0], a, c) for c in np.arange(-.2, 1.01, .1)]; b = min(row); best = min(best, b); print('a', a, 'best c', round(b[2], 2), 'worst defect', round(b[0], 4))
    for w in (.12, .05, .02):
        for _ in range(60):
            a, c = best[1]+w*rng.normal()*2, best[2]+w*rng.normal(); v = worst(a, c, 1500, 8)[0]; best = min(best, (v, a, c))
    v = worst(best[1], best[2], 20000, 20); print('best of the family: a', round(best[1], 3), 'c', round(best[2], 3), 'worst defect', round(v[0], 4), 'at kinds', v[1], 'sizes', v[2].round(3))
