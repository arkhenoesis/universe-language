"""S-0002: for parts of 2 and 3 levels, both fully mixed, no whole is best in every measure. Explicit states."""
import numpy as np
H = lambda e: float(-(e[e > 1e-12]*np.log2(e[e > 1e-12])).sum())
def show(name, rho):
    r = rho.reshape(2, 3, 2, 3); e = np.sort(np.linalg.eigvalsh(rho))[::-1]
    assert np.allclose(np.einsum('iaja->ij', r), np.eye(2)/2) and np.allclose(np.einsum('iaib->ab', r), np.eye(3)/3)
    print(name, 'spectrum', e.round(4)+0, 'impurity', round(1-e[0], 4), 'entropy', round(H(e), 4), 'purity', round((e**2).sum(), 4)); return e
f = np.zeros(6); f[0*3+0] = f[1*3+1] = np.sqrt(1/3)                       # weight 2/3 in one pure state
X = np.outer(f, f); X[2, 2] += 1/6; X[5, 5] += 1/6                         # rest: third level with a mixed bit
s = 1/np.sqrt(2); T = np.array([[1,0,0,0],[0,s,s,0],[0,0,0,1.]])           # three symmetric states of two bits (B, C)
psi = (T/np.sqrt(3)).reshape(3, 2, 2).transpose(1, 0, 2).reshape(6, 2)     # index (B A, C)
Y = psi @ psi.T
x, y = show('X', X), show('Y', Y)
print('sums of the two largest:', round(x[:2].sum(), 4), round(y[:2].sum(), 4), '-> neither spectrum majorizes the other')
print('older entropy test gives', round(np.log2(3)-1, 4), '; Q gives', round(2*2/3-2/3-1/2, 4), '; exact least impurity 1/3')
