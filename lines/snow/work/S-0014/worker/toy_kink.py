# Do children of an earthquake know their mother's size? Invented catalogues only.
# D = beta2 - beta1: slope of child sizes above minus below the mother's size.
# Published numbers (Nandan and others, arXiv 2104.04592v2): beta1 1.6, beta2 3.1, background 2.4, threshold 3.
import numpy as np
from scipy.optimize import minimize
M0=3.0
def gr(r,b,n): return M0+r.exponential(1/b,n)
def kink(r,m,b1=1.6,b2=3.1):
    x=m-M0; A=(1-np.exp(-b1*x))/b1; B=np.exp(-b1*x)/b2; u=r.random(len(m))*(A+B)
    lo=-np.log(np.clip(1-b1*u,1e-300,None))/b1
    hi=x-np.log(np.clip((A+B-u)*b2/np.exp(-b1*x),1e-300,None))/b2
    return M0+np.where(u<A,lo,hi)
def nll(p,x,c):   # x=child-M0, c=mother-M0
    b1,b2=p
    if min(p)<.2: return 1e9
    n=(1-np.exp(-b1*c))/b1+np.exp(-b1*c)/b2
    return np.sum(np.log(n)+b1*np.minimum(x,c)+b2*np.maximum(x-c,0))
def score(x,c,r,b1=1.6,b2=3.1):
    # per child, in units of its own chance error (mothers dealt out at random); any fixed fault of the scale drops out
    # T: the published kinked law.  L: a plain slope, 'large mothers have larger children', without a kink
    z=[]
    for h in (lambda x,c: b1*0-(b2-b1)*np.maximum(x-c,0)-np.log((1-np.exp(-b1*c))/b1+np.exp(-b1*c)/b2), lambda x,c: (x-x.mean())*(c-c.mean())):
        p=np.array([h(x,r.permutation(c)).mean() for _ in range(200)]); z.append((h(x,c).mean()-p.mean())/p.std())
    return z
def world(kind,seed,N,spread=.25,direct=.5,backg=.15,err=.1,delay=2/1440,tilt=False):
    r=np.random.default_rng(seed); nm=N*8; b=2.4*np.exp(spread*r.normal(size=nm)) if kind=='place' else np.full(nm,2.4)
    m=M0+r.exponential(1/b); ok=(m>=3.5)&(m<5); m=m[ok]; b=b[ok]
    w=np.exp(1.1*(m-M0)); i=r.choice(len(m),N*3,p=w/w.sum()); M=m[i]; B=b[i]
    if kind in('memory','half'):
        k=dict(memory=(1.6,3.1),half=(2.0,2.75))[kind]
        c=kink(r,M,*k)                         # direct child
        sib=kink(r,M,*k); c2=kink(r,sib,*k)    # grandchild: knows the sibling, not the mother
        c=np.where(r.random(len(c))<direct,c,c2)
    else: c=M0+r.exponential(1/B)
    c=np.where(r.random(len(c))<backg,gr(r,2.4,len(c)),c)
    t=np.exp(r.uniform(np.log(10/86400 if kind=='missing_early' else delay),np.log(3),len(c)))
    if kind.startswith('missing'):
        mc=M-4.5-.75*np.log10(t)+(1.2 if kind=='missing_worse' else 0)
        keep=r.random(len(c))<1/(1+np.exp(-(c-mc)/.1)); c=c[keep]; M=M[keep]
    c=c+r.normal(0,err,len(c)); Mo=M+r.normal(0,err,len(M))
    if kind=='scale':    # the network changes its magnitude scale at 3.9: larger ones come out too small
        q=lambda y: np.where(y>3.9,3.9+.75*(y-3.9),y); c=q(c); Mo=q(Mo)
    s=(c>=M0+.1)&(Mo>=3.5); c=c[s][:N]; Mo=Mo[s][:N]
    if tilt: return score(c-M0-.1,Mo-M0-.1,r)
    fit=lambda q: minimize(nll,[2.4,2.4],args=(c-M0-.1,q-M0-.1),method='Nelder-Mead').x
    f=fit(Mo); g=np.mean([np.diff(fit(r.permutation(Mo)))[0] for _ in range(5)])
    return f[0],f[1],g
if __name__=='__main__':
    W=[('independent',{}),('place',{}),('place',dict(spread=.15)),('missing',{}),('missing_worse',{}),('scale',{}),('half',{}),('memory',{}),('memory',dict(direct=.3,backg=.3))]
    print('T: published kinked law, L: plain slope; both in chance errors, mean +- scatter over 60 invented catalogues')
    for N in (1000,2000,4000):
        print('children',N)
        for k,kw in W:
            a=np.array([world(k,s,N,tilt=True,**kw) for s in range(60)])
            print('  %-14s%-34s T %.1f +- %.1f   L %.1f +- %.1f'%(k,kw or '',a[:,0].mean(),a[:,0].std(),a[:,1].mean(),a[:,1].std()))
    print('fitted D = beta2 - beta1, and K = D minus D with random mothers')
    for k,kw in W:
        a=np.array([world(k,s,2000,**kw) for s in range(30)]); d=a[:,1]-a[:,0]; K=d-a[:,2]
        print('  %-14s%-34s D %.2f +- %.2f  K %.2f +- %.2f'%(k,kw or '',d.mean(),d.std(),K.mean(),K.std()))
