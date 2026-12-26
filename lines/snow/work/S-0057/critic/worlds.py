"""Worlds of real noise: real thunder of one year beside the real field of ANOTHER year (pair() watches over it).
Later years get fewer stations and weaker logging, as the 25 stations show. Links are planted by taking away whole A days."""
from base import *
z = load(sys.argv[2]); FULL = list(range(2001, 2007)); RULE = "daily"
F = {y: sect(z, y, RULE)[:365] for y in range(1971, 2026)}
MON = np.array([datetime.date.fromordinal(datetime.date(2001, 1, 1).toordinal() + d).month for d in range(365)]); JJA = np.isin(MON, (6, 7, 8))
XX = {y: (lambda X: X[(X == 1).any(1)][:, :365])(z[f"thr{y}"]) for y in FULL}
TEST = [y for y in range(1975, 2025) if not 2001 <= y <= 2006]
MINUS = set(range(1981, 1990)) | set(range(2001, 2013))        # poles as in the paper's years
PLUS = set(range(1971, 1980)) | set(range(1991, 2000)) | set(range(2015, 2024))
def level(y): return (80, 1.) if y <= 2006 else (int(80 - 40 * (y - 2006) / 18), 1 - .45 * (y - 2006) / 18)
def world(ys, rng, f=1., kind="all"):
    T, S = np.zeros((len(ys), 365)), np.zeros((len(ys), 365), int)
    for i, y in enumerate(ys):
        t = rng.choice([v for v in FULL if v != y]); pair(t, y); X = XX[t]; K, keep = level(y)
        X = X[rng.permutation(len(X))[:min(K, len(X))]]; h = (X == 1) & (rng.random(X.shape) < keep); x = np.roll(h.sum(0) / len(X), rng.integers(-20, 21)); g = F[y]; S[i] = g
        ff = f
        if kind == "minus only" and y not in MINUS: ff = 1.
        if kind == "turns" and y in PLUS: ff = 1 / f
        if ff != 1:
            hit = (g == -1) if ff > 1 else (g == 1); p = 1 - min(ff, 1 / ff)
            if kind == "summer only": hit = hit & JJA
            if kind == "big days only": hit = hit & (x >= np.sort(x)[-18])
            x = x * ~(hit & (rng.random(365) < p))
        T[i] = x
    return T, S
def expect(T, w=27):
    c = T / T.mean(1, keepdims=True); c = c.mean(0); k = w // 2; c = np.convolve(np.concatenate([c[-k:], c, c[:k]]), np.ones(w) / w, "valid"); return c * T.mean(1, keepdims=True)
def logR(T, S, E): a, b = S == 1, S == -1; return np.log(T[a].sum() / E[a].sum() / (T[b].sum() / E[b].sum()))
def parts(T, S, E): a, b = (S == 1) * 1., (S == -1) * 1.; return a, b
def lr(q): return np.log(q[0] / q[1] / (q[2] / q[3]))
def blocks(T, S, E, L):
    """matrix form: thunder block i beside field block j"""
    n = T.size // L * L; t, e, s = T.ravel()[:n].reshape(-1, L), E.ravel()[:n].reshape(-1, L), S.ravel()[:n].reshape(-1, L)
    a, b = (s == 1) * 1., (s == -1) * 1.; return t @ a.T, e @ a.T, t @ b.T, e @ b.T
def null_swap(T, S, E, L, rng, n=400):
    q = blocks(T, S, E, L); m = len(q[0]); i = np.arange(m); P = np.array([rng.permutation(m) for _ in range(n)]); return lr([x[i, P].sum(1) for x in q])
def null_roll(T, S, E):
    a, b = (S == 1).ravel() * 1., (S == -1).ravel() * 1.; f = np.fft.rfft; N = a.size
    c = lambda x, g: np.fft.irfft(f(x.ravel()) * np.conj(f(g)), N)
    return lr([c(T, a), c(E, a), c(T, b), c(E, b)])[30:-30]
def null_days(T, S, E, rng, n=300):
    s = S.ravel(); t, e = T.ravel(), E.ravel(); k = np.flatnonzero(s); s = s[k]; t, e = t[k], e[k]; na = (s == 1).sum(); o = np.empty(n)
    for j in range(n): p = rng.permutation(len(k))[:na]; ta, ea = t[p].sum(), e[p].sum(); o[j] = lr([ta, ea, t.sum() - ta, e.sum() - ea])
    return o
def boot(T, S, E, L, rng, n=400):
    q = [np.diag(x) for x in blocks(T, S, E, L)]; m = len(q[0]); w = rng.multinomial(m, np.ones(m) / m, size=n); return lr([w @ x for x in q])
