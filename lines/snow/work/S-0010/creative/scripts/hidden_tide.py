# How many unseen bodies can cancel each other's tide at one spot? Tide T = sum c (3 n n' - 1), c = G m / r^3 > 0, sum of c = 1, n = direction.
# (a) at one moment; (b) at all times, bodies on even circles around the spot (their own mutual pulls left out): n = Re(z exp(-i w t)), z = a + i b,
# a, b unit vectors at right angles. T = [1.5 Re sum c z z^H - 1] + 1.5 Re sum c z z' exp(-2 i w t); each rate w must vanish for itself.
# Least root of the sum of squares. Zero = perfectly hidden at the order of the tide.
import numpy as np
from scipy.optimize import least_squares
rng=np.random.default_rng(5);E=np.eye(3);u=lambda v:v/np.linalg.norm(v,axis=1)[:,None]
def now(p,N):n=u(p[:3*N].reshape(N,3));c=p[3*N:]**2+1e-3;c=c/c.sum();return(3*np.einsum('i,ij,ik',c,n,n)-E).ravel()
def ever(p,N,rate):
    a=u(p[:3*N].reshape(N,3));b=p[3*N:6*N].reshape(N,3);b=u(b-(a*b).sum(1)[:,None]*a);c=p[6*N:]**2+1e-3;c=c/c.sum();z=a+1j*b
    R=[(1.5*np.einsum('i,ij,ik',c,z,z.conj()).real-E).ravel()]
    for w in set(rate):k=rate==w;S=1.5*np.einsum('i,ij,ik',c[k],z[k],z[k]).ravel();R+=[S.real,S.imag]
    return np.concatenate(R)
def best(f,dim,N,*a):return min(np.sqrt(2*least_squares(f,rng.normal(size=dim),args=(N,*a),max_nfev=100).cost)for _ in range(8))
def splits(N,m=None):
    m=m or N
    if N==0:yield();return
    for k in range(min(N,m),0,-1):
        for s in splits(N-k,k):yield(k,)+s
print("bodies   one moment   for ever, one rate   for ever, best over all ways to share rates")
for N in range(1,7):
    r=[best(ever,7*N,N,np.repeat(np.arange(len(s)),s))for s in splits(N)];print("%4d %14.1e %16.1e %20.1e"%(N,best(now,4*N,N),r[0],min(r)),flush=True)
