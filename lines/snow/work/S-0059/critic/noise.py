"""Point 4, first part: noise of one block (28 d) of the salt wave in the practice years, with and without flood days; days lost to floods later. Arg: folder"""
import sys, numpy as np, mine as m
D = sys.argv[1]; F = m.flow(D); mouth = F["09402300"]; cam = np.nan_to_num(F["09402000"]); kan = np.nan_to_num(F["09403850"])
def away(cut, tail=2):
    b = (cam > cut) | (kan > cut); w = b.copy()
    for k in range(1, tail+1): w[k:] |= b[:-k]
    w[:-1] |= b[1:]; return ~w
if __name__ == "__main__":
    for cut in (1e9, 1000, 300, 100, 30):
        ok = away(cut)
        for s, mi in (("09402500", 88), ("09404200", 226)):
            q, c = m.week(m.lg(F[s])), m.week(m.lg(m.salt(D, s))); q = np.where(ok, q, np.nan); q = np.where(np.arange(m.N) < m.SHUT, q, np.nan)
            Q, C, k, i = m.harm(q, c); g, e, a, sa, h, sh = m.gap(Q, C, k); r = C/k - (C.sum()/Q.sum())*Q/k
            late = ok[m.day("2007-10-01"):]
            print(f"flood cut {cut:6.0f} cfs, mile {mi}: n {len(k)} gap {g:.2f} +- {e:.2f}; salt {h:.4f} +- {sh:.4f}; gain {h/a:.3f}; noise of one block after flow is taken out {np.sqrt((abs(r)**2).mean()/2):.4f}; days kept 2008-26: {late.mean():.2f}")
    # all changes of flow near a week, not only the fixed weekday
    from numpy.fft import rfft
    for s, mi in (("09402500", 88), ("09404200", 226)):
        q, c = m.lg(F[s]), m.lg(m.salt(D, s)); q[~away(300)] = np.nan; Sx = {}; L = 28; w = np.hanning(L)
        parts = [i for i in range(0, m.SHUT-L, L//2) if np.isfinite(q[i:i+L]+c[i:i+L]).mean() > .85]; Z = []
        for i in parts:
            a, d = q[i:i+L].copy(), c[i:i+L].copy(); t = np.arange(L); k = np.isfinite(a+d)
            for v in (a, d): p = np.polyfit(t[k], v[k], 1); v -= np.polyval(p, t); v[~k] = 0
            Z.append((rfft(a*w), rfft(d*w)))
        Z = np.array(Z); X = (Z[:, 1]*np.conj(Z[:, 0])); r = np.random.default_rng(1); ix = r.integers(0, len(Z), (1000, len(Z)))
        for f in (2, 3, 4, 5, 6):
            x = X[:, f]; P = L/f; g = lambda y: -np.angle(-y)*P/2/np.pi; g0 = g(x.sum()); e = ((g(x[ix].sum(1))-g0+P/2) % P-P/2).std(); co = abs(x.sum())/np.sqrt((abs(Z[:, 0, f])**2).sum()*(abs(Z[:, 1, f])**2).sum())
            print(f"mile {mi} all waves of {P:4.1f} days: gap {g0:5.2f} +- {e:.2f}  likeness {co:.2f}  windows {len(Z)}")
