"""Critic 1, checks for critique_proof.md. Fixed numbers. Run: OPENBLAS_NUM_THREADS=2 timeout 100 python3 checkproof.py"""
import numpy as np, mpmath as mp
mp.mp.dps = 40
# 1. a POOR spot in the middle (conductance q, radius r) of a good even sheet s0 > 1: does K always break? P_n = Fourier coefficients of exp(-2 pi G)
def Pn(s0, q, r, N=40, J=400):
    m = mp.mpf(q-s0)/(q+s0); al = [mp.mpf(1)]; c = [0]
    for k in range(1, J+1): X = m*mp.mpf(r)**(2*k); c.append(-(1-X)/(1+X)/(s0*k))     # -1/L_k, L_k = k s0 (1+X)/(1-X)
    for n in range(1, J+1): al.append(mp.fsum(j*c[j]*al[n-j] for j in range(1, n+1))/n)
    return [mp.fsum(al[j]*al[j+n] for j in range(J+1-n)) for n in range(1, N+1)]
print("1. poor middle spot: largest P_n/|P_1| for n = 2..40 (positive breaks K)")
for s0, q, r in ((1, .5, .3), (2, .5, .1), (2, .5, .3), (2, .5, .6), (2, .5, .9), (1.05, .5, .1), (1.05, .5, .3)):
    p = Pn(s0, q, r); v = max(p[1:]); print("   sheet %.2f, spot %.2f, radius %.1f: %10.2e at n = %d" % (s0, q, r, v/abs(p[0]), p.index(v)+1), flush=True)
# 2. step 4: |cut integral over z| * |r| / (1+|ln|r||), G = -(k(x)+k(y))/(2 pi) ln|2 sin(r/2)|, k and T vary; graded points, all sizes of r and of the cut eta
k = lambda x: .5+.3*np.sin(x); k1 = lambda x: .3*np.cos(x); T = lambda z: 4+2*np.cos(z+1)
g = lambda x, z: -(k1(z)*np.log(np.abs(2*np.sin((x-z)/2)))/(2*np.pi)+(k(x)+k(z))/(2*np.pi)*(-.5/np.tan((x-z)/2)))
xg, wg = np.polynomial.legendre.leggauss(12); top = 0
def seg(a, b, x, y): z = (a+b)/2+(b-a)/2*xg; return (b-a)/2*(wg@(T(z)*g(x, z)*g(y, z)))
def J(x, y, eta):
    r = y-x; edges = {x-np.pi+r/2, x+np.pi+r/2, x+r/2}; h = np.r_[eta, eta*1.4**np.arange(1, 200)]
    for v in h: edges |= {x-v, x+v, y-v, y+v}
    e = np.array(sorted(v for v in edges if x-np.pi+r/2 <= v <= x+np.pi+r/2)); s = 0
    for a, b in zip(e[:-1], e[1:]):
        m = (a+b)/2
        if b-a > 1e-15 and abs(m-x) > eta and abs(m-y) > eta: s += seg(a, b, x, y)
    return s
for x in (0., 1.3, 4.):
    for r in 10.**-np.arange(0, 6):
        for q in (1e-3, .1, .3, .49, .51, .9, 1.1, 3, 30): 
            if q*r < 1: top = max(top, abs(J(x, x+r, q*r))*r/(1+abs(np.log(r))))
print("2. common bound: largest |cut integral| |r|/(1+|ln r|) over 3 places, r = 1 to 1e-5, eta = 0.001 r to 30 r: %.2f" % top)
