# Guess Q: for one quartet, 1/v <= mean of 1/sigma, weight |f|^2 (1-|z|^2)^2 dA, f = 1/prod(z - x_i). Also seen: v <= mean of sigma?
# Round sheets of rings, exact series for G. Weight per ring by quadrature.
import time
from ringtools import *
from scipy.optimize import brentq
rng=np.random.default_rng(4);t0=time.time()
def G0(r,s):
    q=np.full(J,s[0],float);rr=list(r)+[1.]
    for i in range(1,len(s)):
        x=np.exp(2*kk*np.log(rr[i-1]/rr[i]));m=(s[i]-q)/(s[i]+q);q=s[i]*(1-m*x)/(1+m*x)
    e=1/(kk*q)-1/(kk*s[-1]);return lambda t:(np.cos(t*kk)@e-np.log(abs(2*np.sin(t/2)))/s[-1])/np.pi
gx,gw=np.polynomial.legendre.leggauss(40)
def ring_weights(r,x):            # Gauss in t=r^2, sum over angles, fine near the rim by substitution
    e=[0]+[a*a for a in r]+[1.];W=[]
    for a,b in zip(e[:-1],e[1:]):
        u=(gx+1)/2;t=b-(b-a)*u**2 if b==1 else a+(b-a)*u;w=gw/2*(b-a)*(2*u if b==1 else 1);A=512;S=0
        for ti,wi in zip(t,w):
            n=max(A,int(40/(1-np.sqrt(ti))));n=min(n,60000);z=np.sqrt(ti)*np.exp(2j*np.pi*np.arange(n)/n);S+=wi*(1-ti)**2*np.mean(1/abs(np.prod([z-np.exp(1j*xx)for xx in x],0))**2)
        W.append(S)
    return np.array(W)
def v(g,x):
    f=lambda i,j:g(x[i]-x[j]);Ra=f(0,3)+f(1,2)-f(0,2)-f(1,3);Rb=f(0,1)+f(2,3)-f(0,2)-f(1,3)
    return brentq(lambda v:np.exp(-np.pi*v*Ra)+np.exp(-np.pi*v*Rb)-1,1e-9,1e9)
lo=hi=1e9;n=bl=bh=0;fo=0;wl=wh=None
while time.time()-t0<80:
    m=rng.integers(1,4);r=np.sort(rng.uniform(.1,.9,m));C=10**rng.uniform(-2.5,.7);h=C*rng.uniform(-1,1,m+1);s=np.exp(h);x=np.sort(rng.uniform(0,2*np.pi,4))
    if min(np.diff(np.r_[x,x[0]+2*np.pi]))<.1:continue
    w=ring_weights(r,x);w/=w.sum();V=v(G0(r,s),x);n+=1
    if C<.01:fo=max(fo,abs(np.log(V)-w@h)/C)
    a=np.log(V*(w@(1/s)))/C**2;b=np.log((w@s)/V)/C**2;bl+=a<-1e-6;bh+=b<-1e-6
    if a<lo:lo,wl=a,(C,r.round(3),h.round(3),x.round(3))
    if b<hi:hi,wh=b,(C,r.round(3),h.round(3),x.round(3))
print("%d quartets. First order ln v = mean ln sigma: largest error/contrast %.1e"%(n,fo))
print("v below 1/mean(1/sigma): %d cases, smallest margin/C^2 %.3e at"%(bl,lo),wl);print("v above mean(sigma): %d cases, smallest margin/C^2 %.3e at"%(bh,hi),wh)
