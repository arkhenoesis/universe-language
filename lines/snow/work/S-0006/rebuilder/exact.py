"""Attack with closed formulas only (no mesh): disc cut along a diameter, and disc made of round layers."""
import numpy as np, sys
from scipy.optimize import minimize
from sheet import vfrom
from t1 import ex_diam, ex_core
pi=np.pi; rng=np.random.default_rng(5)
N=np.arange(1,6001)
def layered(t, r, s):
    """radii r[0]<...<1 (last layer ends at 1), conductances s from the centre outwards"""
    Y=np.full(len(N),float(s[0])); rr=list(r)+[1.]
    for j in range(1,len(s)):
        c=(s[j]-Y)/(s[j]+Y)*np.exp(2*N*np.log(rr[j-1]/rr[j])); Y=s[j]*(1-c)/(1+c)
    cor=(s[-1]/Y-1)/N
    G=lambda a: (-np.log(2*abs(np.sin(a/2)))+cor@np.cos(N*a))/(pi*s[-1])
    q=lambda i,j,k,l: G(t[i]-t[k])-G(t[i]-t[l])-G(t[j]-t[k])+G(t[j]-t[l])
    return q(0,1,3,2), q(1,2,0,3)
def margin(R,s):
    m,M=min(s),max(s); v=vfrom(*R); return (v-m)/(M-m),(M-v)/(M-m),abs(v)*1e-15*50/(M-m)
if __name__=='__main__':
    t=np.array([.1,1.,2.5,4.]); print('two formulas for one core agree:',np.subtract(layered(t,[.6],[3,1]),ex_core(t,3,1,.6)))
    for name,n in (('diameter',20000),('layers',6000)):
        L=[];bad=0;single=0
        for q in range(n):
            t=np.sort(rng.random(4))*2*pi
            if q%3==0: t=np.cumsum(np.r_[rng.random()*7,10**rng.uniform(-2.5,0,3)])      # contacts close together
            C=1+10**rng.uniform(-3,4)
            if name=='diameter': s=[1,C][::rng.choice([1,-1])]; R=ex_diam(t,*s); R0=ex_diam(t,1,1)
            else:
                k=rng.integers(2,6); r=np.sort(1-10**rng.uniform(-2.7,-.05,k-1)); s=C**rng.random(k); s[rng.integers(k)]=1
                if q%2: s=np.where(rng.random(k)<.5,1.,C); s[0]=1; s[-1]=C
                if min(s)==max(s): continue
                R=layered(t,r,s); R0=layered(t,r,np.ones(k))
            if not(min(R)>1e-9): continue
            lo,hi,e=margin(R,s); L.append((min(lo,hi),e,C,lo<hi)); bad+=min(lo,hi)<-5*e
            ss=R0[0]/R[0]; single+=(ss<min(s)*(1-1e-9)) or (ss>max(s)*(1+1e-9))
        a=np.array(L); i=a[:,0].argmin()
        print('%s: %d sheets, violations beyond 5 err: %d, smallest margin %.2e (round-off there %.0e, contrast %.4g, %s side), single-R detector fires %d'%(name,len(a),bad,a[i,0],a[i,1],a[i,2],'low' if a[i,3] else 'high',single))
