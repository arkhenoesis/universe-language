"""Own repeat, no shared code. Ten things in a round trap, nine seen. Law known. Every look: find the unseen place and the common shaking from the nine accelerations; then ask how strongly the unseen thing gives way (b).
First try: noise of 0.001 mm made the accelerations worse than the pushes; the gliding hill then gave b far from 0 (repeat_first_too_noisy.txt). Now 0.00003 mm. The path starts at the true place."""
import numpy as np
from scipy.optimize import least_squares
W2, G, A, L, DT = 30., 1.0, 60., 1.0, .01       # trap, drag, push, reach (mm, s)
def push(x, y, L=L):                         # push on x from y (unit charges)
    d = x - y; r = np.linalg.norm(d, axis=-1, keepdims=True); return A*d/r*np.exp(-r/L)*(1/r**2 + 1/(r*L))/10
def film(seed, q, m, glide, T=20.):
    g = np.random.default_rng(seed); n = int(T/DT); x = g.normal(0, 1.2, (10, 2)); v = np.zeros((10, 2)); ch = np.ones(10); ch[9] = q; ma = np.ones(10); ma[9] = m
    if glide: ma[9] = 1
    X = np.zeros((n, 10, 2)); s = np.zeros(2); warm = 1500
    def acc(x, v, s):
        d = x[:, None]-x[None]; r = np.sqrt((d**2).sum(-1)) + np.eye(10); f = A/10*np.exp(-r/L)*(1/r**2+1/(r*L))*(1-np.eye(10))*ch[None]*ch[:, None]
        F = (f[..., None]*d/r[..., None]).sum(1)
        if glide: F[9] = 0
        return F/ma[:, None] - W2*x - G*v + s
    for k in range(-warm, n):
        for _ in range(5):
            h = DT/5; s = s*(1-h/.2) + 90*np.sqrt(h)*g.normal(size=2)*np.sqrt(2/.2)/6; a = acc(x, v, s); v = v+h*a; x = x+h*v
        if k >= 0: X[k] = x
    return X
def read(X, noise, wrong, seed, qg=1.):
    g = np.random.default_rng(seed); S = X[:, :9] + g.normal(0, noise, X[:, :9].shape)
    from scipy.signal import savgol_filter as sg
    P, V, C = (sg(S, 9, 4, deriv=d, delta=DT, axis=0) for d in (0, 1, 2)); k = 1+wrong; n = len(P); H = np.zeros((n, 2)); Sh = np.zeros((n, 2)); h0 = X[0, 9]
    for i in range(n):
        d = P[i][:, None]-P[i][None]; own = sum(np.where(np.arange(9)[:, None] == j, 0, push(P[i]+1e-9*(np.arange(9)[:, None] == j)[:, :1]+0, P[i][j])) for j in range(9))
        R = C[i]+W2*P[i]+G*V[i]-k*own
        fun = lambda h: (lambda z: (z-z.mean(0)).ravel())(R-k*qg*push(P[i], h))
        o = least_squares(fun, np.clip(h0, -3.9, 3.9), bounds=(-4, 4)); H[i] = o.x; h0 = o.x; Sh[i] = (R-k*qg*push(P[i], o.x)).mean(0)
    Hs, Hv, Ha = (sg(H, 15, 4, deriv=d, delta=DT, axis=0) for d in (0, 1, 2)); Ss = sg(Sh, 15, 4, axis=0)
    F = np.array([k*qg*push(H[i][None], P[i]).sum(0) for i in range(n)]); Y = Ha+W2*Hs+G*Hv-Ss
    u, w = Y[20:-20].ravel(), F[20:-20].ravel(); return (u@w)/(w@w), np.median(np.linalg.norm(H-X[:, 9], axis=1))
if __name__ == '__main__':
    for lab, q, m, gl in (('body like the others', 1, 1, 0), ('body, 3 times as heavy', 1, 3, 0), ('body, 10 times as heavy', 1, 10, 0), ('body, charge 2, mass 2', 2, 2, 0), ('gliding hill', 1, 1, 1)):
        for wr in (0., .15):
            r = [read(film(s, q, m, gl), .00003, wr, s) for s in (1, 2, 3)]
            print('%-26s pushes wrong by %2.0f%%: b = %s | place off by %s mm' % (lab, 100*wr, ' '.join('%5.2f' % a for a, _ in r), ' '.join('%.3f' % c for _, c in r)), flush=True)
