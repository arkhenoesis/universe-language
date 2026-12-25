"""Invented ground survey, no measured data. The swap law holds exactly here: nothing but noise separates the two readings.
Question: does the gap still "grow with unevenness" if unevenness is taken from the same readings? And how large is one wrong reading of eight at the 10 percent rule?"""
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import brentq
rng=np.random.default_rng(7); E=96
z=lambda x:(x-x.mean())/x.std()
def world(rough,vary):
    """rough: true unevenness (scatter of log resistivity); noise 1 percent, its size varies between readings by exp(vary*normal)"""
    Y=[];S=[];U=[];W=[];P=0
    for q in range(1,17):
        n=E-3*q; t=rough*z(gaussian_filter1d(rng.normal(size=n),3)); s=.01*np.exp(vary*rng.normal(size=n))
        a,b=t+s*rng.normal(size=n),t+s*rng.normal(size=n); m=(a+b)/2                              # log readings, normal and swapped
        loc=lambda x:np.abs(x[1:-1]-(x[:-2]+x[2:])/2)+1e-6
        Y.append(np.log(np.abs(a-b)+1e-6)[1:-1]); S.append(np.full(n-2,np.log(q))); U.append(np.log(loc(m))); W.append(np.log(loc(t))); P+=(abs(a-b)>.1).sum()
    y,s,u,w=map(np.concatenate,(Y,S,U,W)); y=y/y.std()
    f=lambda v:np.linalg.lstsq(np.c_[np.ones(len(y)),z(s),z(v)],y,rcond=None)[0][2]
    return f(u),f(w),P/len(y)
print('slope of the gap (in units of its scatter) on unevenness; mean of 200 worlds; share above the cut 0.131 of the worker')
for rough in (.02,.1,.3):
    for vary in (0,1,1.5):
        r=np.array([world(rough,vary) for _ in range(200)])
        print(' true scatter %.2f, noise varies %.1f: from the same readings %.3f (%.2f above); from the true ground %.3f (%.2f above); beyond 10 percent %.3f'%(rough,vary,r[:,0].mean(),(r[:,0]>.131).mean(),r[:,1].mean(),(r[:,1]>.131).mean(),r[:,2].mean()))
vdp=lambda x,y:brentq(lambda r:np.exp(-np.pi*x/r)+np.exp(-np.pi*y/r)-1,1e-9*(x+y),20*(x+y))
gap=lambda k,n,x,y:(lambda a,b:2*abs(a-b)/(a+b))(vdp(x,y),vdp(x*(1+(k-1)*n/2),y))
print('wrong factor needed for a gap of 10 percent, even square, else no noise: one of eight readings %.2f; both current directions wrong alike %.2f'%tuple(brentq(lambda k:gap(k,n,1,1)-.1,1,5) for n in (1,2)))
for s in (.01,.03,.05):
    h=[]
    for n in (1,2):
        c=0
        for _ in range(2000):
            v=1+s*rng.normal(size=(4,2)); v[2,:n]*=1.3; x=v.mean(1); a,b=vdp(x[0],x[1]),vdp(x[2],x[3]); c+=2*abs(a-b)/(a+b)>.1
        h.append(c/2000)
    print(' +30 percent, noise %.2f per reading: caught if one of eight is wrong %.2f, if both directions are wrong %.2f'%(s,*h))
