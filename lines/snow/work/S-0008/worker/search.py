# The search of plan_v4. NOT RUN before the lock. "--check" builds the starts and climbs nothing. "--go" searches.
import sys,time
from multiprocessing import Pool
from planted2 import *
D=lambda F,x:(lambda R:R.sum(1) if F.real else R[:,0]+2*R[:,1])(x[1:].reshape(3,3))
class N7:                                       # signs of D(A), D(B), D(C) kept, each at least 0.05 of the largest
    def ok(s,x):d=D(s,x)*s.sign;return d.min()>=.05*np.abs(d).max()
class N7r(N7,F1r):real=True
class N7c(N7,F1c):real=False
RUN=[("F1 real",F1r,191,200,2),("F1 complex",F1c,192,200,2),("F2 hyperbola",F2h,193,100,2),("F2 line",F2l,194,100,2),
     ("N8 held, real",F1r,195,10,0),("N8 held, complex",F1c,196,10,0),("N7 held, real",N7r,197,10,0),("N7 held, complex",N7c,198,10,0)]
def held(nm,F,r):
    if nm.startswith("N7"):v=np.array([1,1,-1.])[r.permutation(3)];F.sign=v if r.random()<.5 else -v
    if nm.startswith("N8"):K=r.integers(3);keep=0 if "complex" in nm else r.integers(3);return [(np.eye(10)[1+3*K+i],0.) for i in range(3) if i!=keep]
    return ()
def job(a):
    nm,C,seed,z,faces,go=a;F=C();r=np.random.default_rng([seed,z]);H=held(nm,F,r);E=H or (F.face(r) if faces and z%2 else ())
    b=np.zeros(21);b[[0,7]]=10**r.uniform(-3,-.5,2);x=start(F,r,E)
    if not go:return nm,z,valid(F,x),len(E)
    x,s=climb(F,x,b,E)
    if s<-1e-9 and len(E) and not H:x,s=climb(F,x,b)
    w=weights(F,x)[0];return nm,z,s,w.min(),np.sort(w[::7])[1],cond(F,x),x.tolist()
if __name__=="__main__":
    go="--go" in sys.argv;L=[(nm,C,seed,z,f,go) for nm,C,seed,n,f in RUN for z in range(n)]
    with Pool(2) as P:R=P.map(job,L,chunksize=5)
    for nm,*_ in RUN:
        Q=[v for v in R if v[0]==nm]
        if not go:print(nm,len(Q),"starts, all in the box:",all(v[2] for v in Q),"; on a face or held:",sum(v[3]>0 for v in Q));continue
        for q in(0,1):
            T=[v for v in Q if v[1]%2==q]
            c=[v for v in T if v[3]>=-1e-9 and v[4]>=1e-3 and v[5]<=1e8];T.sort(key=lambda v:-v[2])
            print(nm,"odd" if q else "even","starts",len(T),"candidates",len(c),"best s",[float("%.2e"%v[2]) for v in T[:3]])
            for v in c or T[:1]:print("   ",v)
