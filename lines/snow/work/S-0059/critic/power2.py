"""Point 4, 5: shares of the words with the noise of practice blocks. Arg: folder"""
import sys, pickle, warnings, numpy as np; warnings.filterwarnings("ignore")
import mine as m, river as r, worlds as w
D = sys.argv[1]; R = pickle.load(open(f"{D}/critic/worlds.pkl", "rb")); rng = np.random.default_rng(4); T = 3000; MI = np.array([61, 87, 166, 226.])
SD = np.array([.0032, .0035, .0053, .0053]); nb = R["springs"].shape[2]; b0 = np.arange(nb)
i0 = m.SHUT; t = np.arange(m.N-i0); y = m.week(m.lg(r.C0[i0:])); k = np.isfinite(y) & w.OK[i0:]; k[:14] = False; s = lambda z: np.where(k, z, 0)[:nb*28].reshape(nb, 28).sum(1)
S0, K0 = 2*s(y*np.exp(-2j*np.pi*t/7)), s(1.*k)
since = (13*5)                                   # mile 166 begins about five years later
def clock(ph): return -np.angle(ph)*7/2/np.pi
def cross(W4, G, se):                            # W4: flow clock at 61, 87, 166, 226; G: gaps at the last three; both (T, ...)
    x, wt = MI[1:], 1/se**2; tau = W4[:, 1:]+G; xm = (wt*x).sum()/wt.sum(); tm = (tau*wt).sum(1)/wt.sum(); sl = (wt*(x-xm)*(tau-tm[:, None])).sum(1)/(wt*(x-xm)**2).sum()
    X = np.arange(-150, 226.); f = np.array([np.interp(X, np.r_[-150, 0, MI], np.r_[-150*a[0]/61, 0, a]) for a in W4])
    d = tm[:, None]+sl[:, None]*(X-xm)-f        # above zero below the crossing
    j = X.size-1-np.argmax((d <= 0)[:, ::-1], 1); return np.where((d <= 0).any(1), X[j], -150), 1/sl
def line(G, se):
    x, wt = MI[1:], 1/se**2; xm = (wt*x).sum()/wt.sum(); gm = (G*wt).sum(1)/wt.sum(); sl = (wt*(x-xm)*(G-gm[:, None])).sum(1)/(wt*(x-xm)**2).sum(); return xm-gm/sl, sl
def draw(z, way="weekday", sub=False, T=T, noise=1., pick=None):
    Q, C, n, Q0, sf = z.transpose(1, 0, 2); n = n.real; use = (n > 17); use[2, :since] = False
    if pick is not None: use = use & pick
    G, W4 = np.zeros((T, 4)), np.zeros((T, 4)); u = 47.
    for g in range(4):
        i = b0[use[g]]; i = i[rng.random(len(i)) < .8]; c = C[g, i]/n[g, i]; q = Q[g, i]/n[g, i]; q0 = Q0[g, i]/n[g, i]
        if sub: c = c-.87*S0[i]/np.maximum(K0[i], 1)*np.exp(-2j*np.pi*MI[g]/u/7)
        j = rng.integers(0, len(i), (T, len(i))) if noise else np.tile(np.arange(len(i)), (T, 1)); e = noise*SD[g]*(rng.normal(size=j.shape)+1j*rng.normal(size=j.shape)); cc = c[j]*0+c[None]+e
        if way == "weekday": G[:, g] = clock(-cc.mean(1)*np.conj(q.mean())); 
        else: G[:, g] = clock(-(cc*np.conj(q)[None]).sum(1))
        W4[:, g] = clock((q*np.conj(q0)).sum())
    return W4, G
if __name__ == "__main__":
    se = np.array([.08, .12, .11])
    a, b = np.angle(-1), 0
    print("Lees Ferry's own weekly salt wave 2007-26 on usable days: height %.4f, peak %.2f d after the dip of flow" % (abs(S0.sum()/K0.sum()), clock(-S0.sum()*np.conj((R['springs'][0, 3]).sum()))))
    for way in ("weekday", "all"):
        print(f"\nway: {way}\nworld | gaps without noise at 61, 87, 166, 226 | error of gap | line x0 (16-84 %) | crossing x0 (16-84 %) | the same, Lees Ferry's mark taken out | water miles/day | shares by crossing 40-82 'springs', < 25 'far above', rest")
        for nm, z in R.items():
            W0, g0 = draw(z, way, noise=0, T=1); W4, G = draw(z, way); xl, _ = line(G[:, 1:], se); xc, u = cross(W4, G[:, 1:], se); W5, H = draw(z, way, sub=True); xs, u2 = cross(W5, H[:, 1:], se)
            q = lambda v: "%4.0f (%.0f..%.0f)" % tuple(np.quantile(v, (.5, .16, .84))); wd = lambda v: "%.2f %.2f %.2f" % ((np.abs(v-61) <= 21).mean(), (v < 25).mean(), ((v >= 25) & (v < 40) | (v > 82)).mean())
            print(f"{nm:28s}|", " ".join(f"{v:5.2f}" for v in g0[0]), "|", " ".join(f"{v:.2f}" for v in G.std(0)[1:]), "|", q(xl), "|", q(xc), "|", q(xs), "|", q(u2), "|", wd(xc), "| out:", wd(xs), "| worker's words (30-90, -50..15):", "%.2f %.2f" % (((xl > 30) & (xl < 90)).mean(), ((xl > -50) & (xl < 15)).mean()))
    print("\nforecast by flow (springs): gap at 87, 166, 226")
    z = R["springs"]; fl = (z[:, 4]/z[:, 2]).real; md = np.nanmedian(fl[1])
    for nm, p in ((f"flow below {md:.1f} thousand cfs", fl[1] < md), ("flow above", fl[1] >= md)):
        for way in ("weekday", "all"):
            W0, g0 = draw(z, way, noise=0, T=1, pick=p); W4, G = draw(z, way, pick=p); print(nm, way, "mean flow %.1f" % np.nanmean(fl[1][p]), g0[0, 1:].round(2), "+-", G.std(0)[1:].round(2))
