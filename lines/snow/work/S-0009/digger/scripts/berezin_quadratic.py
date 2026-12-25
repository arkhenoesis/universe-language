"""Is the plain mean seen from every centre >= 0 while one pattern mean is < 0?
Weight (1-|z|^2)^2 (four contacts and more), radial symbol h(t), t=|z|^2.
Pattern means:  lam_n = c_n int h t^n (1-t)^2 dt, c_n = 1/B(n+1,3).
Mean seen from a centre at distance r, s=r^2: weighted sum of the lam_n with
the weights (1-s)^4 (n+1)(n+2)(n+3)/6 s^n (squared Bergman kernel, exponent 4).
Test symbol of the kind of Zhao and Zheng: h = t + a sqrt(t) + b."""
import numpy as np
from scipy.special import beta
n=np.arange(0,4000)
m=lambda p: beta(n+1+p,3)/beta(n+1,3)
s=np.linspace(0,.985,600)
W=(1-s[:,None])**4*((n+1)*(n+2)*(n+3)/6)*s[:,None]**n
print("largest error of the sum of weights",abs(W.sum(1)-1).max())
A=m(1.0);B=m(.5)
for a in(-1.2,-1.0,-.8,-.6):
    lam0=A+a*B
    ber0=W@lam0
    b=-min(ber0.min(),1+a)          # smallest b with every centre mean >= 0 (limit at rim: 1+a+b)
    k=int(lam0.argmin())
    print(f"a={a:5.2f} b={b:.6f}: least centre mean {min(ber0.min(),1+a)+b:.1e}; least pattern mean {lam0[k]+b:+.6f} at n={k}")
"""Second check: weight 2 positive => weight 0 positive, since
1 = sum (k+1) t^k (1-t)^2.  Example the other way round."""
x,wt=np.polynomial.legendre.leggauss(600);x=(x+1)/2;wt=wt/2
VV={}
for w in(0,2):
    V=x[None,:]**np.arange(0,400)[:,None]*(1-x)**w*wt
    VV[w]=V/V.sum(1)[:,None]
def lam(w,h): return VV[w]@h(x)
for name,h in(("poor inside, good outside",lambda t:np.where(t<.4,-1.,1.)),):
    print(name,"| weight 0 least",lam(0,h).min().round(4),"| weight 2 least",lam(2,h).min().round(4))
rng=np.random.default_rng(1);bad=0;got=0
for _ in range(3000):
    c=rng.normal(size=6);g=lambda t:c[np.minimum((t*6).astype(int),5)]
    l2=lam(2,g).min()
    g2=lambda t:g(t)-l2
    got+=1;bad+=lam(0,g2).min()<-1e-9
print("random rings scaled to weight-2 least = 0:",got,"weight 0 negative:",bad)
