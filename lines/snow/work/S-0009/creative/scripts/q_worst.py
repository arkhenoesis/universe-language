# How badly does Q fail? Descent on ln[v * mean(1/sigma)] over b x b blocks (mesh 32), checked on meshes 64 and 128.
# Then a pattern simple enough to say in words.
import sys,time,numpy as np
sys.path.insert(0,"../../../S-0006/creative/scripts")
from sheet import Sheet
from scipy.optimize import minimize
rng=np.random.default_rng(3);t0=time.time();n=32;S=Sheet(n)
def setup(n,ts):
    s=Sheet(n);C=[int(s.node(t))for t in ts];v0,g=s.solve(np.ones((n,n)),C,True);return s,C,v0,g/g.sum()
def val(s,C,v0,w,h):n=s.n;H=np.kron(h,np.ones((n//len(h),)*2));return np.log(s.solve(np.exp(H),C)/v0*(w*np.exp(-H)).sum())
for name,ts in(("corners",(0,1,2,3)),("middles",(.5,1.5,2.5,3.5))):
    s,C,v0,w=setup(n,ts)
    for b in(8,16):
        k=n//b;red=lambda Z:Z.reshape(b,k,b,k).sum((1,3))
        def f(x):
            H=np.kron(x.reshape(b,b),np.ones((k,k)));c=np.exp(H);v,g=s.solve(c,C,True);m=w/c;return np.log(v/v0*m.sum()),(red(g*c)/v-red(m)/m.sum()).ravel()
        best=None
        for _ in range(3):
            o=minimize(f,rng.normal(size=b*b)*.5,jac=True,method="L-BFGS-B",bounds=[(-3,3)]*(b*b),options=dict(maxiter=60))
            if best is None or o.fun<best.fun:best=o
            if time.time()-t0>85:break
        h=best.x.reshape(b,b);r=[val(*setup(m,ts),h)for m in(64,128)]
        s1=np.exp(h);print("%s b=%d |ln sigma|<=3: v*mean(1/sigma) = %.4f (mesh 32), %.4f (64), %.4f (128)"%(name,b,np.exp(best.fun),*np.exp(r)),flush=True)
        if b==8 and name=="corners":print(h.round(1))
print("simple: contacts at the corners, sigma = 1; half rim strip on side 1 good (left) and poor (right), plus a weak inner spot; all signs")
b=16
for a,t in((1,.1),(1,.3),(2,.3)):
    out=[]
    for sg in(1,-1):
        h=np.zeros((b,b));h[0,2:7]=a;h[0,9:14]=-a;h[5:11,2:7]=sg*t;h[5:11,9:14]=-sg*t;out.append([val(*setup(m,(0,1,2,3)),h)for m in(32,64,128)])
    print("  strip +-%.1f, inner +-%.1f:"%(a,t),[["%+.5f"%x for x in o]for o in out])
