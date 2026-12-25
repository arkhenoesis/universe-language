# Exact formula, half plane: left quarter 1, right quarter s. Contacts anywhere on the rim, also extremely close together or to the border.
# value>=1 <=> F(1)>=0 , value<=s <=> F(s)<=0 , F(q)=exp(-q pi A/2)+exp(-q pi B/2)-1. Report the smallest margins.
import numpy as np
r=np.random.default_rng(20261225)
def G(x,y,s):
    same=x*y>0;c=np.where(x>0,s,1.);k=np.where(x>0,(s-1)/(s+1),(1-s)/(1+s))
    return np.where(same,-(np.log(abs(x-y))+k*np.log(abs(x+y)))/np.pi/c,-2/(1+s)/np.pi*np.log(abs(x-y)))
for s in(1.01,2,10,1e3,1e6):
    lo=hi=9;nl=nh=0
    for _ in range(10):
        n=200000;mag=10**r.uniform(-4,4,(4,n))*r.choice([-1,1],(4,n));mode=r.random(n)<.5
        x0=mag[0];mag[:,mode]=(x0*(1+np.cumsum(10**r.uniform(-4,.5,(4,n)),0)*r.choice([-1,1],n)))[:,mode]
        x=np.sort(mag,0);g=lambda a,b:G(x[a],x[b],s)
        A=2*(g(0,1)+g(2,3)-g(0,2)-g(1,3));B=2*(g(1,2)+g(0,3)-g(0,2)-g(1,3));ok=(np.diff(x,axis=0)>1e-9*abs(x[1:])).all(0)&(abs(x)>1e-300).all(0)
        F=lambda q:np.exp(-q*np.pi/2*A)+np.exp(-q*np.pi/2*B)-1
        a=F(1.)[ok];b=-F(s)[ok];lo=min(lo,a.min());hi=min(hi,b.min());nl+=(a<-1e-10).sum();nh+=(b<-1e-10).sum()
    print("s=%-8g 2 million quartets: value<1 in %d, value>s in %d ; smallest margins %.1e %.1e"%(s,nl,nh,lo,hi))
