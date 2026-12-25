"""Rounded arrows, n directions, chord distance: a built triple whose defect times n tends to 4 pi. (r, y, z) = strong y, weak x and z at its sides."""
import numpy as np
rng = np.random.default_rng(5)
def rnd(z, n): return np.abs(z)*np.exp(2j*np.pi*np.round(np.angle(z)*n/(2*np.pi))/n)
for n in (8, 16, 32, 64, 128, 256):
    t = 2*np.pi/n; best = 0
    for rep in range(30):
        k = rng.integers(1, max(2, n//4+1), (2, 20000)); e = np.exp(rng.uniform(-14, 0, (2, 20000)))
        for sg in (1, -1):
            x = np.tan(t/2)/np.sin(k[0]*t)*(1+e[0]*sg)*np.exp(1j*k[0]*t); z = np.tan(t/2)/np.sin(k[1]*t)*(1+e[1]*sg)*np.exp(-1j*k[1]*t)
            best = max(best, (abs(rnd(rnd(x+1, n)+z, n)-rnd(x+rnd(1+z, n), n))/(1+abs(x)+abs(z))).max())
    print('directions', n, 'defect * n >=', round(best*n, 3), ' lower bound for every rule of section 5 with c = cos^2(pi/n):', round(2*n*np.sin(np.pi/n)*np.cos(np.pi/n)**2, 3))
print('4 pi =', round(4*np.pi, 3))
