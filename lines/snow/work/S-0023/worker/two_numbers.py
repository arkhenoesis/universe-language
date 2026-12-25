"""S-0023, main worker. Same toy as ring_planet.py. If a planet is ALLOWED by a fit although it leaves k formal sigma, then k formal sigma cannot be trusted; what is then the fair error of the ring mass? Invented data."""
import io, contextlib, numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open(__file__.replace("two_numbers", "ring_planet")).read())
def clean(b): X = b[:, :6] / np.linalg.norm(b[:, :6], axis=0); Q, _ = np.linalg.qr(X); Z = b[:, 6:] - Q @ (Q.T @ b[:, 6:]); return Z
Z = clean(S); g = Z[:, 0]; sr = 1 / np.linalg.norm(g)
rng = np.random.default_rng(1); lat = np.degrees(np.arcsin(rng.uniform(-1, 1, 4000))); lon = rng.uniform(0, 360, 4000)
for M, d in ((5, 500), (10, 650), (5, 700), (5, 1000)):
    a = np.array([(lambda s: (g @ s * sr**2, np.linalg.norm(s - g * (g @ s) * sr**2)))(Z[:, 1:] @ vec(l, b, M, d)) for l, b in zip(lon, lat)])
    q = np.percentile; print(f"{M} Earth masses at {d} au, whole sky: |shift of ring mass| median {np.median(abs(a[:,0])):.4f}, 90% {q(abs(a[:,0]),90):.4f}, max {abs(a[:,0]).max():.4f} = {abs(a[:,0]).max()/sr:.0f} formal errors | sigma left, ring free: 5% {q(a[:,1],5):.1f}, median {np.median(a[:,1]):.1f}")
# both sides can win: invented ranges with a planet and ring 0.02, fitted with ring only, noise white or slow (30 days)
t = ts; K = np.exp(-abs(t[:, None] - t[None]) / 30.) ; Lc = np.linalg.cholesky(K + 1e-9 * np.eye(len(t)))
for name, amp in (("white noise", 0), ("plus slow errors as large as the noise", 1), ("plus slow errors three times the noise", 3)):
    for M in (0, 5):
        e = []; chi = []
        for r in range(400):
            n = rng.standard_normal(len(t)) + amp * (Lc @ rng.standard_normal(len(t))); T = vec(rng.uniform(0, 360), 15, M, 500.) if M else np.zeros(6)
            y = Z[:, 0] * .02 + Z[:, 1:] @ T + n; m = g @ y * sr**2; e.append(m); chi.append(np.sqrt(np.mean((y - g * m)**2)))
        print(f"{name}, planet {M}: ring mass {np.mean(e):.4f} +- {np.std(e):.4f} (true 0.0200, formal error {sr:.4f}); size of the rest {np.mean(chi):.2f} +- {np.std(chi):.2f}")
