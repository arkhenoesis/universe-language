# Part 3: arrow (pairs of stays) against the law of the stays (nearest mixture of falling exponentials with weights >= 0). Best possible use of each: true laws known.
import time
from bit import *
r=np.random.default_rng(5);t0=time.time()
print("balanced machines: most negative weight %.1e"%min(stay(M(*make(r,True)),x)[1].min() for _ in range(300) for x in(0,1)))
def run(name,gen,limit):
    R=[];t1=time.time()
    while time.time()-t1<limit and len(R)<1500:
        m=M(*gen());D=[unmix(*stay(m,x)) for x in(0,1)];neg=min(stay(m,x)[1].min() for x in(0,1))<0;R.append((m.heat,arrow_pair(m),sum(D),neg))
    R=np.array(R);print("\n%s: %d machines; weight below 0 somewhere: %.0f percent"%(name,len(R),100*R[:,3].mean()))
    for lo,hi in((0,.01),(.01,.1),(.1,.5),(.5,1.5),(1.5,99)):
        i=(R[:,0]>=lo)&(R[:,0]<hi);S=R[i]
        if len(S)<10:continue
        print("  heat per jump %.2f-%.2f (%4d):"%(lo,hi,len(S)),end="")
        for n in(1e3,1e4,1e5):
            a=n*S[:,1]/2>=9;b=n*S[:,2]>=9;print("  n=%g: arrow %3.0f, stays %3.0f, stays only %3.0f, any %3.0f %%"%(n,*[100*v.mean() for v in(a,b,b&~a,a|b)]),end=";")
        print()
    return R
def equal():u,d,k=make(r);d=u.prod()/u*np.exp(r.normal())/u.mean();return u,d,k
run("ANY RATES",lambda:make(r),55);run("EQUAL PRODUCTS",equal,35)
