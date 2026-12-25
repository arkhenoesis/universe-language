"""S-0023, main worker. INVENTED data. The belt beyond Neptune is weighed with (R) a smooth ring or (L) 500 single bodies of equal mass whose total is fitted.
What does the fitted total do if the true belt has the other shape? Same toy as ring_planet.py: Saturn, ranges, six start values free."""
import io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open(__file__.replace("lumps", "ring_planet")).read())
B = S[:, :6] / np.linalg.norm(S[:, :6], axis=0); Q, _ = np.linalg.qr(B); clean = lambda x: x - Q @ (Q.T @ x)
g = clean(S[:, 6]); sr = 1 / np.linalg.norm(g); Zt = clean(S[:, 7:])
def list_tide(eps, phase, rng, n=500):
    """total mass 1; two-fold lopsided by eps in longitude; tide to second order in r/R, slowly turning belt held still"""
    th = rng.uniform(0, 2 * np.pi, 40 * n); keep = rng.uniform(0, 1 + 2 * eps, 40 * n) < 1 + 2 * eps * np.cos(2 * (th - phase)); th = th[keep][:n]
    R = rng.choice([39.4, 44., 47.5], n); b = np.arcsin(np.sin(rad(rng.rayleigh(6, n))) * np.sin(rng.uniform(0, 2 * np.pi, n)))
    v = np.c_[np.cos(b) * np.cos(th), np.cos(b) * np.sin(th), np.sin(b)]; T = np.einsum("i,ij,ik->jk", 3 / R**3, v, v) / n - np.eye(3) * np.mean(1 / R**3)
    return np.array([T[0, 0], T[1, 1], T[2, 2], T[0, 1], T[0, 2], T[1, 2]]), abs(np.mean(np.exp(2j * th)))
rng = np.random.default_rng(3); smooth = Zt @ np.array([1, 1, -2, 0, 0, 0.]) * .5 * np.mean([R**-3 for R in (39.4, 44., 47.5)])
print(f"check: second-order ring against the full ring: factor {smooth @ g / (g @ g):.3f}; formal error {sr:.4f}")
print("true belt smooth, 0.060 Earth masses. Fitted total with 500 bodies | 5%, median, 95% | sigma left over (median) || true belt = the 500 bodies, 0.026; fitted with the ring 5%, median, 95% | sigma left")
for eps in (0, .05, .1, .2, .3):
    a, b, ca, cb, e = [], [], [], [], []
    for _ in range(1500):
        T, q = list_tide(eps, rng.uniform(0, np.pi), rng); L = Zt @ T; e.append(q)
        m = .06 * (L @ smooth) / (L @ L); a.append(m); ca.append(np.linalg.norm(.06 * smooth - m * L)); m2 = .026 * (L @ smooth) / (smooth @ smooth); b.append(m2); cb.append(np.linalg.norm(.026 * L - m2 * smooth))
    f = lambda x: " ".join(f"{v:+.3f}" for v in np.percentile(x, (5, 50, 95))); print(f"built in {eps:.2f}, found in the list {np.median(e):.3f} | {f(a)} | {np.median(ca):.0f} || {f(b)} | {np.median(cb):.0f}")
print("\nThe strongest reason against: lists that turn 0.060 into 0.024 to 0.028. How badly do they fit (179 points)?")
for eps in (0, .05, .1, .2):
    c = []; n = 0
    for _ in range(3000):
        T, q = list_tide(eps, rng.uniform(0, np.pi), rng); L = Zt @ T; m = .06 * (L @ smooth) / (L @ L); n += 1
        if .024 < m < .028: c.append(np.linalg.norm(.06 * smooth - m * L))
    print(f"built in {eps:.2f}: {len(c)/n:.1%} of lists | sigma left 5%, median {np.percentile(c, 5):.0f}, {np.median(c):.0f} | the scatter of the ranges grows by a factor {np.sqrt(1 + np.median(c)**2/173):.1f}")
print("smooth list, ring of the wrong size: 0.060 at 44 au read as a ring at", *(f"{R:.0f} au: {.06 * (R/44)**3:.3f} |" for R in (33, 39.4, 47.5)))
