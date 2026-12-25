# Check of the rate formula (Step 4 of proof.md) on even round sheets, where everything is known: conductance s, k=1/s,
# P(x,y)=|2 sin((x-y)/2)|^(2k) e^(-k t), so the true rate of a.P.a at fixed a is -k a.P.a .
# Formula: 2 pi s * integral dz [ <b,Pb> - (c/pi) d/dz (Pa)(z) ],  b = a g - c delta_z , g = dG(x,z)/dz , c = integral a g.
import numpy as np
from scipy.special import gammaln,gammasgn
r=np.random.default_rng(20261225);N=40000;K=6;n=np.arange(-N,N+1)
def coeff(k):                      # Fourier coefficients of |2 sin(r/2)|^(2k), by recursion p_{n+1} = p_n (n-k)/(n+1+k)
    p=np.empty(N+1);p[0]=np.exp(gammaln(2*k+1)-2*gammaln(k+1))
    for m in range(N):p[m+1]=p[m]*(m-k)/(m+1+k)
    return p
for k in(.2,.5,.9,1.,1.4):
    p=coeff(k);a=np.zeros(2*K+1,complex);h=r.normal(size=K)+1j*r.normal(size=K);a[K+1:]=h;a[:K]=h[::-1].conj();m=np.arange(-K,K+1)   # a(x)=sum a_m e^{imx}, mean 0
    q=2*np.pi*sum(abs(a)**2*p[abs(m)])*2*np.pi;tot=0;M=32
    for z in np.arange(M)*2*np.pi/M:
        # g(x)=(k/pi) sum_{j>=1} sin j(x-z) ; Fourier g_j = -(i k/2pi) sgn(j) e^{-ijz}
        b=np.zeros(2*N+1,complex)
        for i,mm in enumerate(m):
            j=n-mm;b+=a[i]*(-1j*k/(2*np.pi))*np.sign(j)*np.exp(-1j*(j%M)*z)
        c=2*np.pi*b[N];b-=c/(2*np.pi)*np.exp(-1j*(n%M)*z);form=(2*np.pi)**2*(abs(b)**2*p[abs(n)]).sum()
        dPa=2*np.pi*(1j*m*a*p[abs(m)]*np.exp(1j*m*z)).sum();tot+=2*np.pi/k*(form-(c/np.pi*dPa).real)*2*np.pi/M
    print("s=1/k, k=%.1f: true rate %.6f, formula %.6f ; largest p_n, n>=1: %.2e (<=0 needed)"%(k,-k*q,tot.real,p[1:].max()))
