"""Fact A by direct check. Lam' = -Lam^2 - d T d on the circle (cylinder F_uu + d_w(T F_w) = 0), started from the even part T = s^2.
B = first two symbol terms: b1 = sigma|xi|, b0 from the printed recursion (Uhlmann's notes (2.14),(2.15), E = 0, g2 = T xi^2, g1 = -i T_w xi, sign of u reversed):

 b0 = ( -d_u b1 + i d_xi b1 d_w b1 - i T_w xi )/(2 b1), d_u outward; |xi| cancels: b0 = -(sigma_u + i sign(xi) sigma sigma_w)/(2 sigma).
  Then Lam - Op(b1) should have order 0, Lam - Op(b1+b0) order -1."""
import numpy as np
def run(M):
    n = np.arange(-M, M+1); K = 2*M+1; q = 4*M+4; w = 2*np.pi*np.arange(q)/q
    T = lambda u: (1.5+h(u)*(.5*np.cos(w)+.3*np.sin(2*w)))**2; h = lambda u: np.exp(-1/u)*2 if u > 0 else 0*u
    F = lambda f: np.fft.fft(f)/q; I = (n[:, None]-n[None, :]) % q
    mult = lambda f: F(f)[I]
    A = lambda u: n[:, None]*mult(T(u))*n[None, :]
    L = np.diag(1.5*np.abs(n)).astype(complex); steps = 4000; du = 1/steps; E = np.eye(K)
    # exact step for frozen T by the square root of A: tanh-type update through the Moebius form
    for j in range(steps):
        a = A((j+.5)*du); lam, V = np.linalg.eigh((a+a.conj().T)/2); r = np.sqrt(np.maximum(lam, 0)); X = V.conj().T@L@V
        c, t = 1., np.where(r > 1e-9, np.tanh(r*du)/np.maximum(r, 1e-9), du)
        X = np.linalg.solve((E+t[:, None]*X).T, (np.diag(r**2*t)+X).T).T; X = (X+X.conj().T)/2; L = V@X@V.conj().T
    s = np.sqrt(T(1.)); e = 1e-5; su = (np.sqrt(T(1.+e))-np.sqrt(T(1.-e)))/(2*e); k = np.fft.fftfreq(q, 1/q); dw = lambda f: np.fft.ifft(1j*k*np.fft.fft(f)).real
    Tw = dw(s*s); B1 = mult(s)*np.abs(n)[None, :]; sg = np.sign(n)[None, :]
    b0 = lambda sgn: (-su+1j*sgn*s*dw(s)-1j*sgn*Tw)/(2*s)
    B0 = np.where(sg > 0, mult(b0(1)), np.where(sg < 0, mult(b0(-1)), 0))
    return n, L, B1, B0
if __name__ == '__main__':
    n, L, B1, B0 = run(48); M = 48
    print('largest entry in the column of wave m (rows within 12 of m):   |Lam-b1|      |Lam-b1-b0|   times m')
    for m in (4, 8, 12, 16, 24, 30):
        c = m+M; R = slice(max(c-12, 0), c+13); x = abs(L-B1)[R, c].max(); y = abs(L-B1-B0)[R, c].max(); print('  m = %2d   %.5f   %.5f   %.4f' % (m, x, y, y*m))
