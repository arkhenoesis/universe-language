"""The proposed main number on the practice years (miles 88 and 226 only, so no spare gauge); flood and high-release days out; moved choices. Arg: folder"""
import sys, warnings, numpy as np; warnings.filterwarnings("ignore")
import mine as m, worlds as w, noise
D = sys.argv[1]; F = m.flow(D); y0 = m.week(m.lg(F["09380000"])); s0 = m.week(m.lg(m.salt(D, "09380000"))); rng = np.random.default_rng(2)
clock = lambda z: -np.angle(z)*7/2/np.pi
def blocks(s, mi, cut, L, way):
    ok = noise.away(cut); q, c = m.week(m.lg(F[s])), m.week(m.lg(m.salt(D, s))); k = np.isfinite(q+c+y0) & ok & (np.arange(m.N) < m.SHUT); k &= ~w.h2; z = np.where(np.isfinite(s0), s0, 0)
    t = np.arange(m.N); e = np.exp(-2j*np.pi*t/7); n = m.N//L; f = lambda x: np.where(k, x, 0)[:n*L].reshape(n, L).sum(1); d = f(1.*k); u = d > .6*L
    return [2*f(np.nan_to_num(x)*e)[u]/d[u] for x in (q, c, y0, z)] + [np.nansum(np.where(k, F[s], 0))/k.sum()]
def x0(b, way, sub, draw=True):
    tau, W = [], []; u = 45.
    for mi, (q, c, q0, z, _) in b.items():
        i = rng.integers(0, len(q), len(q)) if draw else np.arange(len(q)); cc = c-sub*.87*z*np.exp(-2j*np.pi*mi/u/7); p = (cc[i]*np.conj(q[i])).sum() if way == "all" else cc[i].mean()*np.conj(q[i].mean())
        wv = clock((q[i]*np.conj(q0[i])).sum()); g = clock(-p); W.append(wv); tau.append(wv+g)
    sl = (tau[1]-tau[0])/138; X = np.arange(-150, 88.); f = np.where(X < 88, X*W[0]/88, 0); d = tau[0]+sl*(X-88)-f; j = np.where(d <= 0)[0]
    return (X[j[-1]] if len(j) else -150), 1/sl, tau[0]-W[0], tau[1]-W[1]
print("way | flood cut | block | mark out | x0 (16-84 %) | water miles a day | gaps 88, 226 | mean flow")
for way in ("weekday", "all"):
    for cut in (300, 1e9, 100):
        for L in (28, 56):
            b = {mi: blocks(s, mi, cut, L, way) for s, mi in (("09402500", 88), ("09404200", 226))}
            for sub in (0, 1):
                a = x0(b, way, sub, False); r = np.array([x0(b, way, sub) for _ in range(1000)])
                print(f"{way:8s}{cut:12.0f} {L} {sub} | {a[0]:4.0f} ({np.quantile(r[:,0],.16):.0f}..{np.quantile(r[:,0],.84):.0f}) | {a[1]:.0f} ({np.quantile(r[:,1],.16):.0f}..{np.quantile(r[:,1],.84):.0f}) | {a[2]:.2f} {a[3]:.2f} | {b[88][4]:.0f} {b[226][4]:.0f} | n {len(b[88][0])} {len(b[226][0])}")
