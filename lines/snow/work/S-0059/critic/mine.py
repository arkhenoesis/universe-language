"""Critic's own tools, written without the worker's module. Weekday table -> first harmonic; errors by drawing whole blocks.
Refuses salt of canyon gauges after September 2007."""
import numpy as np, datetime as dt
O = dt.date(1986, 9, 29).toordinal()            # a Monday, day 0
END = dt.date(2026, 9, 30).toordinal(); N = END - O + 1
day = lambda s: dt.date.fromisoformat(s).toordinal() - O
SHUT = day("2007-10-01")
def flow(folder):
    F = {}
    for l in open(f"{folder}/critic/flow.rdb"):
        p = l.rstrip("\n").split("\t")
        if p[0] != "USGS": continue
        x = F.setdefault(p[1], np.full(N, np.nan))
        try: x[day(p[2])] = float(p[3])
        except ValueError: pass
    return F
def salt(folder, s):
    x = np.full(N, np.nan)
    for l in open(f"{folder}/canyon/{s}.00095"):
        p = l.split()
        if len(p) == 2 and (day(p[0]) < SHUT or s == "09380000"): x[day(p[0])] = float(p[1])
    if s != "09380000": x[SHUT:] = np.nan
    else:                                       # Lees Ferry itself is open in all years
        for l in open(f"{folder}/salt_practice/{s}.c"):
            p = l.split()
            if len(p) == 2 and SHUT <= day(p[0]) < N: x[day(p[0])] = float(p[1])
    return x
def lg(x):
    with np.errstate(all="ignore"): return np.where(x > 0, np.log(x), np.nan)
def week(x, P=7, clip=5):
    """log value minus the mean of the P days round it (half weights at the ends for even P); wild days cut"""
    w = np.ones(P) if P % 2 else np.r_[.5, np.ones(P-1), .5]; w /= w.sum()
    y = x - np.convolve(x, w, "same")           # nan spreads by itself
    y[:P] = y[-P:] = np.nan
    s = 1.4826 * np.nanmedian(np.abs(y)); y[np.abs(y) > clip*s] = np.nan
    return y
def harm(q, c, P=7, L=28, least=.6):
    """sums per block of L days for both series on the same days"""
    ok = np.isfinite(q) & np.isfinite(c); t = np.arange(len(q)); e = np.exp(-2j*np.pi*t/P)
    n = len(q)//L; cut = lambda z: np.where(ok, z, 0)[:n*L].reshape(n, L).sum(1)
    k = cut(np.ones(len(q))); use = k > least*L
    return 2*cut(q*e)[use], 2*cut(c*e)[use], k[use], np.arange(n)[use]
def pha(a, b, P=7, sign=-1):
    """days by which the (turned) b comes after a"""
    return -np.angle(sign*b*np.conj(a))*P/2/np.pi
def gap(Q, C, k, P=7, B=2000, rng=None, sign=-1):
    rng = rng or np.random.default_rng(1); n = len(k)
    if n < 5: return (np.nan,)*6
    i = rng.integers(0, n, (B, n)); a, c, m = Q.sum()/k.sum(), C.sum()/k.sum(), k[i].sum(1)
    ab, cb = Q[i].sum(1)/m, C[i].sum(1)/m
    g = pha(a, c, P, sign); d = (pha(ab, cb, P, sign) - g + P/2) % P - P/2
    sa, sc = (np.sqrt((np.abs(x-y)**2).mean()/2) for x, y in ((ab, a), (cb, c)))
    return g, d.std(), abs(a), sa, abs(c), sc
