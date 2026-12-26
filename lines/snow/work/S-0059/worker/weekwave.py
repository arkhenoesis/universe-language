"""Tools: the steady weekly wave in a daily series, and its error from the blocks' own scatter.
Phase in days; a positive lag means later."""
import numpy as np, datetime as dt
D0 = dt.date(2007, 10, 1).toordinal(); N = dt.date(2026, 9, 30).toordinal() - D0 + 1
def load(f):
    x = np.full(N, np.nan)
    for l in open(f):
        p = l.split()
        if len(p) == 2:
            i = dt.date.fromisoformat(p[0]).toordinal() - D0; v = float(p[1])
            if 0 <= i < N and v > 0: x[i] = v
    return np.log(x)
def highpass(x, P):
    """minus the centred running mean over one full false week P (6, 7 or 8 days): keeps the wave of period P whole"""
    w = np.ones(P) if P % 2 else np.r_[.5, np.ones(P - 1), .5]
    w = w / w.sum(); h = len(w) // 2
    m = np.convolve(np.where(np.isnan(x), 0, x), w, "same"); g = np.convolve(~np.isnan(x) * 1.0, w, "same")
    y = np.where(g > .999, x - m, np.nan); y[:h] = np.nan; y[-h:] = np.nan
    return y
def blocks(x, P, weeks=8):
    """complex height of the wave of period P in each block of 8 false weeks; outliers clipped at 4 robust widths"""
    y = highpass(x, P); s = 1.4826 * np.nanmedian(np.abs(y))
    y = np.clip(y, -4 * s, 4 * s); t = np.arange(len(y)); L = P * weeks; n = len(y) // L
    z = 2 * y * np.exp(-2j * np.pi * t / P); z = z[:n * L].reshape(n, L)
    ok = np.isfinite(z).sum(1) > .8 * L
    with np.errstate(all="ignore"): b = np.nanmean(z, 1)
    b[~ok] = np.nan
    return b
def wave(b):
    b = b[np.isfinite(b)]; n = len(b)
    if n < 10: return np.nan, np.nan, n
    m = b.mean(); se = np.sqrt((np.abs(b - m) ** 2).sum() / 2 / n / (n - 1))   # one of the two directions
    return m, se, n
def gap(bq, bc, P=7, sign=-1):
    """days by which the (turned over, sign=-1) second wave comes after the first; error by leaving out blocks in turn"""
    ok = np.isfinite(bq) & np.isfinite(bc); q, c = bq[ok], bc[ok]; n = len(q)
    if n < 10: return np.nan, np.nan, n
    f = lambda q, c: -np.angle(sign * c.mean() * np.conj(q.mean())) * P / 2 / np.pi
    g = f(q, c); j = np.array([f(np.delete(q, i), np.delete(c, i)) for i in range(n)])
    d = (j - g + P / 2) % P - P / 2
    return g, np.sqrt((n - 1) / n * (d ** 2).sum()), n
if __name__ == "__main__":
    # planted gap of 1.3 days in noise comes back; none in a false week
    r = np.random.default_rng(1); t = np.arange(N)
    def red(s, a=.8):
        e = r.normal(0, s, N); x = np.zeros(N)
        for i in range(1, N): x[i] = a * x[i-1] + e[i]
        return x
    for g0 in (0, .5, 1.3, 3.0):
        q = red(.08) + .08 * np.cos(2*np.pi*(t-3)/7); c = red(.03) - .02 * np.cos(2*np.pi*(t-3-g0)/7)
        for P in (6, 7, 8):
            bq, bc = blocks(q, P), blocks(c, P); a, sa, n = wave(bq); k, sk, _ = wave(bc)
            print(f"planted {g0:3.1f} d, week of {P}: flow {abs(a):.4f} ({abs(a)/sa:5.1f} errors), salt {abs(k):.4f} ({abs(k)/sk:5.1f}), gap %.2f +- %.2f" % gap(bq, bc, P)[:2])
