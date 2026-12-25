"""S-0031, critic: what if only some of the planted faults can be known from the page? All rates are invented.
Same world, test and verdict rules as worker/feasible.py; on the other planted pages both groups hit only by the judge's 3 percent of false hits.
Usage: OMP_NUM_THREADS=4 python3 dilute.py"""
import contextlib, io, os, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../worker"))
with contextlib.redirect_stdout(io.StringIO()): import feasible as f
f.SD_PAGE = 1.0  # feasible.py ends with 2.0
W, PAGES, K = f.W, 20, 2
def world(h0, h1, a0, a1, knowable, sd):
    j = lambda p: 0.9 * p + 0.03 * (1 - p); can = np.zeros((W, PAGES), bool)
    for w in range(W): can[w, f.R.choice(PAGES, knowable, replace=False)] = True
    r1, r2 = (f.R.normal(size=(W, 2, K)) * sd for _ in "ab"); n = PAGES // 2
    H = [np.concatenate(x, 1) for x in zip(f.rates(j(h0), j(h1), n, K, r1), f.rates(j(h0), j(h1), n, K, r2))]
    H = [np.where(can, x, (f.R.random((W, PAGES, K)) < .03).mean(2)) for x in H]
    A = [np.concatenate(x, 1) for x in zip(f.rates(a0, a1, n, K, r2), f.rates(a0, a1, n, K, r1))]
    dh, da = H[1] - H[0], A[1] - A[0]; H_, A_ = dh.mean(1), da.mean(1); base = H[0].mean(1)
    more = (H_ >= .15 - 1e-9) & (f.pval(dh) <= .05); louder = (A_ >= .15 - 1e-9) & (f.pval(da) <= .05)
    unfit = (base < .10) | (base > .75); up = H_ + 1.64 * dh.std(1, ddof=1) / np.sqrt(PAGES)
    helps = ~unfit & more & (A_ <= H_); price = ~unfit & more & (A_ > H_)
    only = ~unfit & ~more & louder & (H_ < .10); no = ~unfit & ~more & ~only & (up < .20)
    v = [helps, price, only, no]
    return [100 * x.mean() for x in v] + [100 * (~np.any(v, 0)).mean(), 100 * unfit.mean(), 100 * H_.mean()]
print("percent of", W, "worlds\nreader spread, knowable of 20, world          helps price only-noise no-use cannot-tell (unfit) | mean H")
for sd in (.3, .8):
    for name, s in {"no effect 30,30": (.3, .3, .25, .25), "much 30,60": (.3, .6, .25, .3), "middle 30,50": (.3, .5, .25, .3)}.items():
        for k in (20, 15, 10, 6): print(f"{sd}  {k:2d}  {name:18s}" + "".join(f"{x:8.0f}" for x in world(*s, k, sd)))
