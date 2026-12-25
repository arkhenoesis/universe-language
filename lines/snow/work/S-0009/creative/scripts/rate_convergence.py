# Is the gap at k=0.2 in rate_identity.py only the cut-off N? The tail of <b,Pb> must fall like N^(-2k).
# So gap(N) must shrink by 2^(-2k) at each doubling, and the extrapolated gap must be about 0.
import numpy as np
from scipy.special import gammaln
def gap(k,N,a,K=6,M=32):
    p=np.empty(N+1);p[0]=np.exp(gammaln(2*k+1)-2*gammaln(k+1))
    for m in range(N):p[m+1]=p[m]*(m-k)/(m+1+k)
    n=np.arange(-N,N+1);m=np.arange(-K,K+1);q=4*np.pi**2*sum(abs(a)**2*p[abs(m)]);tot=0
    for z in np.arange(M)*2*np.pi/M:
        b=np.zeros(2*N+1,complex)
        for i,mm in enumerate(m):
            j=n-mm;b+=a[i]*(-1j*k/(2*np.pi))*np.sign(j)*np.exp(-1j*(j%M)*z)
        c=2*np.pi*b[N];b-=c/(2*np.pi)*np.exp(-1j*(n%M)*z)
        tot+=2*np.pi/k*((4*np.pi**2*(abs(b)**2*p[abs(n)]).sum())-(c/np.pi*2*np.pi*(1j*m*a*p[abs(m)]*np.exp(1j*m*z)).sum()).real)*2*np.pi/M
    return tot+k*q,-k*q
r=np.random.default_rng(20261225);K=6
for k in(.2,.35,.5,.9,1.4):
    h=r.normal(size=K)+1j*r.normal(size=K);a=np.zeros(2*K+1,complex);a[K+1:]=h;a[:K]=h[::-1].conj()
    g=[gap(k,N,a)for N in(5000,10000,20000,40000)];d=[x[0]for x in g];f=2**(-2*k)
    print("k=%.2f true %.5f gaps"%(k,g[0][1]),["%.2e"%x for x in d],"last ratio %.4f, expected %.4f; extrapolated gap %.1e"%(d[3]/d[2],f,(d[3]-f*d[2])/(1-f)))
