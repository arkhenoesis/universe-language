"""Noise and power on real records of the PRACTICE comets, without seeing the answer.
Arrow A of a visit = brightness after minus before the passage, same distance from the Sun,
in magnitudes (above 0: brighter after), Earth distance taken out as 5 log10.
Every A is turned by a coin that is neither printed nor stored; no agreement of two real visits is printed.
Usage: noise.py DATADIR"""
import sys,secrets,numpy as np
from common import *
D=sys.argv[1]; z=dict(np.load(D+'/orbits.npz')); closed,one=lists(); rng=np.random.default_rng(secrets.randbits(64))
def table(v):
    "for each shell and side: middle value of every observer, and the observer's place in the list"
    y=v['m']-5*np.log10(v['de']); u,o=np.unique(v['ob'],return_inverse=True); t=[]
    for s in v['good']:
        t.append([]) 
        for k in (False,True):
            q=(v['sh']==s)&(v['after']==k); w=np.unique(o[q]); t[-1].append((w,np.array([np.median(y[q&(o==j)]) for j in w])))
    return len(u),t
def value(t,c):
    r=[]
    for a,b in t:
        if c[a[0]].sum() and c[b[0]].sum(): r.append(np.median(np.repeat(a[1],c[a[0]]))-np.median(np.repeat(b[1],c[b[0]])))
    return np.mean(r) if r else np.nan
def arrow(v):
    k,t=table(v); return value(t,np.ones(k,int))
def err(v,B=100):
    k,t=table(v); return np.nanstd([value(t,np.bincount(rng.integers(k,size=k),minlength=k)) for _ in range(B)])
def merged(n):
    "one value per passage; eye and camera each compared with itself, then joined by their errors"
    p={}
    for eye in (True,False):
        for v in visits(D,n,z,eye=eye):
            if len(v['good'])>=2: p.setdefault(round(v['T']),[]).append((arrow(v),max(err(v),.1),geo(v)))
    out=[]
    for T,l in p.items():
        a=np.array(l); w=a[:,1]**-2; out.append(((a[:,0]*w).sum()/w.sum(),w.sum()**-.5,(a[:,2]*w).sum()/w.sum()))
    return np.array(out)
def habit(L):
    "share of the squared arrow that comes back at another visit of the same comet, common mean taken out"
    m=np.mean([l.mean() for l in L]); num=den=0
    for l in L:
        x=l-m; k=len(x); num+=(x.sum()**2-(x**2).sum())/(k*(k-1)); den+=(x**2).mean()
    return num/den
if __name__=='__main__':
    P={n:merged(n) for n in sorted(closed-{73,17,1}) if os.path.exists(f'{D}/obs/{n}.npz')}; P={n:a for n,a in P.items() if len(a)>=2}
    allA=np.concatenate(list(P.values())); A=allA[:,0]*rng.choice([-1,1],len(allA)); E=allA[:,1]
    print('practice comets',len(P),'visits',len(A)); print('error of one visit (chance choice of observers), magnitudes: middle %.2f, 10 to 90 percent %.2f to %.2f'%(np.median(E),*np.percentile(E,[10,90])))
    print('size of one arrow, sign turned by coin: root mean square %.2f, middle of the size %.2f'%(np.sqrt((A**2).mean()),np.median(abs(A))))
    tests={'practice':[len(a) for a in P.values()]}
    T=[]; other=[]
    for f in sorted(glob.glob(D+'/obs/*.npz')):
        n=int(os.path.basename(f)[:-4])
        if n in closed: continue
        g={}
        for eye in (True,False):
            for v in visits(D,n,z,eye=eye):
                if len(v['good'])>=2: g.setdefault(round(v['T']),[]).append(geo(v))
        if len(g)>=2:
            G=[np.mean(x) for x in g.values()]; T.append((n,len(g)))
            if max(G)>.3 and min(G)<-.3: other.append((n,2))
    T.sort(); print('test comets with 2+ visits:',len(T),T,'visits',sum(k for _,k in T)); print('of these seen once from each side:',len(other),sorted(n for n,_ in other))
    tests['test']=[k for _,k in T]; tests['test, other side only']=[k for _,k in other]
    s2=(A**2).mean(); e2=(E**2).mean(); print('share of the squared size that is noise of one visit: %.2f'%(e2/s2)); ex=np.sqrt(np.maximum(1-e2/s2,0))
    for name,K in tests.items():
        def world(h):
            L=[]
            for k in K:
                i=rng.integers(len(A),size=k); c=rng.choice(A)*rng.choice([-1,1]); x=np.sqrt(h)*c+np.sqrt(1-h)*A[i]*rng.choice([-1,1],k); L.append(x)
            return habit(L)
        if len(K)<3: continue
        n0=np.array([world(0) for _ in range(3000)]); cut=np.quantile(n0,.99); print(name,'no habit: middle %.2f, 1 in 100 above %.2f'%(np.median(n0),cut))
        for h in (.3,.5,.6,.7,.8):
            x=np.array([world(h) for _ in range(1500)]); print('   planted share %.1f: found in %.0f of 100; 90 of 100 values lie in %.2f to %.2f'%(h,100*(x>cut).mean(),*np.quantile(x,[.05,.95])))
