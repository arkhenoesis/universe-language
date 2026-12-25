# 1. The cosine table C at one pair of contacts against the eigenvalue test. 2. Largest gain of five (eight) contacts over quartets: round sheets with a
# round core of any conductance (exact series; by a conformal map this is a disc-shaped fault or hole anywhere in a round sheet), contacts anywhere.
import time;from anglelab import *
from scipy.optimize import minimize
rng=np.random.default_rng(7);kk=np.arange(1,400)
def Cmin(L,a,b):
    o=[i for i in range(len(L))if i not in(a,b)];p=L[a,o]*L[b,o];M=(np.outer(L[a,o],L[b,o])+np.outer(L[b,o],L[a,o])-L[a,b]*L[np.ix_(o,o)])/(2*np.sqrt(np.outer(p,p)));return np.linalg.eigvalsh(M)[0]
def disc(ts,r,k,rd):
    m=(1-k)/(1+k);x=m*r**(2*kk);e=(2*x/(1-x))/kk/np.pi;G=lambda t:-np.log(2*abs(np.sin(t/2)))/np.pi+np.cos(np.outer(np.atleast_1d(t),kk))@e
    n=len(ts);d=np.zeros((n,n));i,j=np.triu_indices(n,1);d[i,j]=d[j,i]=-2*G(ts[i]-ts[j]);return readings(d,rd),d
if __name__=="__main__":
    bad=n=0
    for _ in range(4000):
        m=rng.integers(4,9);rd,_D=plan(m);ts=np.sort(rng.uniform(0,2*np.pi,m))
        if np.diff(ts).min()<.05:continue
        x,d=disc(ts,rng.uniform(.2,.9),10**rng.uniform(-3,2),rd);q=rng.uniform(.3,1.5);L=np.exp(np.pi*q*d);np.fill_diagonal(L,0);s=1/np.sqrt(L.sum(1));e=np.linalg.eigvalsh(L*np.outer(s,s))[-2];c=min(Cmin(L,*rng.choice(m,2,replace=False))for _ in range(2));n+=1
        if abs(e)>1e-9 and abs(c)>1e-9:bad+=(e<0)!=(c>0)
    print("cosine table against eigenvalues: %d sheets, disagree %d"%(n,bad),flush=True)
    for m in(5,8):
        rd,D=plan(m);q4=list(itertools.combinations(range(m),4));full=[range(m)];best=(9,)
        def f(p):
            g=np.exp(np.clip(p[2:],-5,5));t=np.cumsum(2*np.pi*g/g.sum());
            if np.diff(np.r_[t[-1]-2*np.pi,t]).min()<.03:return 9.
            r=.97/(1+np.exp(-p[0]));k=np.exp(np.clip(p[1],-9,9));x,_=disc(t,r,k,rd)
            if x.min()<=1e-9:return 9.
            return qstar(x,D,full)[0][0]/qstar(x,D,q4)[0].min()
        t0=time.time();P=[]
        while time.time()-t0<30:p=np.r_[rng.normal(1,1.5),rng.uniform(-9,3),rng.normal(size=m)];P.append((f(p),p))
        P.sort(key=lambda z:z[0]);v=np.array([z[0]for z in P if z[0]<9]);print("%d contacts, %d random sheets: q*/least v: median %.4f, best 1%% %.4f, best %.4f"%(m,len(v),np.median(v),np.quantile(v,.01),v[0]),flush=True)
        for _,p in P[:4]:
            o=minimize(f,p,method="Nelder-Mead",options=dict(maxiter=400,maxfev=400))
            if o.fun<best[0]:best=(o.fun,o.x)
            if time.time()-t0>150:break
        p=best[1];g=np.exp(np.clip(p[2:],-5,5));t=np.cumsum(2*np.pi*g/g.sum());r=.97/(1+np.exp(-p[0]));k=np.exp(np.clip(p[1],-9,9));x,_=disc(t,r,k,rd)
        print("   climb: ratio %.4f, core radius %.3f, conductance %.4f, contacts at (degrees)"%(best[0],r,k),np.degrees(t-t[0]).round(1),"least v %.4f, q* %.4f"%(qstar(x,D,q4)[0].min(),qstar(x,D,full)[0][0]),"smallest/largest reading %.1e"%(x.min()/x.max()),flush=True)
