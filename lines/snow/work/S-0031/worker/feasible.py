"""S-0031: can 8 readers show whether the list helps? All rates are invented. Usage: OMP_NUM_THREADS=4 python3 feasible.py
World: each page has its own difficulty, shared by ALL readers (readers of one model fail on the same pages); the list helps on some pages more
than on others; each reader has a small habit of its own; the judge misses 10 percent of true hits and grants 3 percent false ones.
Test: per page the difference (list minus neutral), sign flipped by chance (pages are the units, not single answers).
Both rates are chances per page: h = names the lost condition on a planted page, a = complains on the same page left whole."""
import numpy as np
R = np.random.default_rng(31); W = 1500; F = 400
lo = lambda p: np.log(p / (1 - p)); ex = lambda x: 1 / (1 + np.exp(-x))
SD_PAGE, SD_HELP, SD_READER = 1.0, 0.5, 0.3
def centre(p, sd):  # logit whose average over pages is p
    z = np.random.default_rng(1).normal(size=20000) * sd; a, b = -9., 9.
    for _ in range(40):
        m = (a + b) / 2; a, b = (m, b) if ex(m + z).mean() < p else (a, m)
    return m
def rates(p0, p1, pages, k, reader):  # answers averaged over the k readers of each group; reader = habits, shape (W, 2, k)
    page = R.normal(size=(W, pages)) * SD_PAGE; h = R.normal(size=(W, pages)) * SD_HELP; out = []
    for g, p in enumerate((p0, p1)):
        x = centre(p, np.hypot(SD_PAGE, SD_HELP * g)) + page + g * h
        out.append((R.random((W, pages, k)) < ex(x[:, :, None] + reader[:, g][:, None, :])).mean(2))
    return out
def pval(d):  # one-sided, by flipping signs of pages
    s = R.choice([-1., 1.], size=(F, d.shape[1])); t = d @ s.T; return (1 + (t >= d.sum(1)[:, None] - 1e-9).sum(1)) / (F + 1)
def world(h0, h1, a0, a1, pages=20, k=2, whole=20, gain=0.15):
    # twin design: `pages` pages, planted for one half of the readers and whole for the other; k readers of each group see each version
    r1 = R.normal(size=(W, 2, k)) * SD_READER; r2 = R.normal(size=(W, 2, k)) * SD_READER
    j = lambda p: 0.9 * p + 0.03 * (1 - p)
    n = pages // 2; H = [np.concatenate(x, 1) for x in zip(rates(j(h0), j(h1), n, k, r1), rates(j(h0), j(h1), pages - n, k, r2))]
    m = whole // 2; A = [np.concatenate(x, 1) for x in zip(rates(a0, a1, m, k, r2), rates(a0, a1, whole - m, k, r1))]
    dh, da = H[1] - H[0], A[1] - A[0]; H_, A_ = dh.mean(1), da.mean(1); ph, pa = pval(dh), pval(da); base = H[0].mean(1)
    more = (H_ >= gain - 1e-9) & (ph <= .05); louder = (A_ >= gain - 1e-9) & (pa <= .05)
    unfit = (base < .10) | ((base > .75))
    up = H_ + 1.64 * dh.std(1, ddof=1) / np.sqrt(pages)  # upper end, 95 percent one-sided
    helps = ~unfit & more & (A_ <= H_); price = ~unfit & more & ~(A_ <= H_)
    only = ~unfit & ~more & louder & (H_ < .10); no = ~unfit & ~more & ~only & (up < .20)
    v = [helps, price, only, no]; return [100 * x.mean() for x in v] + [100 * (~np.any(v, 0)).mean(), 100 * unfit.mean()]
S = {"no effect at all": (.30, .30, .25, .25), "only more complaints": (.30, .30, .25, .55), "helps much": (.30, .60, .25, .30), "helps, middle": (.30, .50, .25, .30),
     "helps a little": (.30, .40, .25, .27), "both rise much": (.30, .60, .25, .55), "hurts": (.30, .20, .25, .25), "very hard faults, doubled": (.08, .16, .25, .30), "very easy faults": (.80, .90, .25, .30)}
def table(title, names=S, **kw):
    print(f"\n{title}\n{'invented world: hits without, with; complaints without, with':62s} helps  price  only-noise  no-use  cannot-tell (of it unfit)")
    for n in names: print(f"{n + ' ' + str(S[n]):62s}" + "".join(f"{x:8.0f}" for x in world(*S[n], **kw)))
short = ["no effect at all", "only more complaints", "helps much", "helps, middle"]
print("Percent of", W, "invented worlds with each verdict. Page spread", SD_PAGE, "| spread of the help", SD_HELP, "| reader spread", SD_READER, "(logit)")
table("THE PLAN: 8 readers, 20 pages, each page planted for 4 readers and whole for the other 4")
table("The same packet for all 8: 10 planted pages, 10 other whole pages, 4 readers of each group", short, pages=10, k=4, whole=10)
table("16 readers instead of 8 (over the budget)", short, k=4)
SD_READER = 0.8; table("THE PLAN, but readers differ much from each other (0.8)", short)
SD_READER = 0.3; SD_PAGE = 2.0; table("THE PLAN, but pages differ very much (2.0)", short)
