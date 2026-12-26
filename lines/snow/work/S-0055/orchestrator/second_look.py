"""The lead's second look at S-0055, own program from the raw file; no file of the worker is imported.
Main fit by the words of the plan; then looks at what 'the coming side' is made of.  Use: second_look.py FILE"""
import sys,numpy as np
D=np.array([[float(x) for x in l.split()] for l in open(sys.argv[1]) if not l.startswith('#') and l.strip()])
SN=D[:,-4].copy(); FL=D[:,-2].copy(); SN[SN<0]=np.nan; FL[FL<=0]=np.nan
n=len(D); idx=np.arange(n); date=D[:,0]+(D[:,1]-1)/12+(D[:,2]-1)/365.25
c=np.r_[0,np.cumsum(np.nan_to_num(SN))]; g=np.r_[0,np.cumsum(np.isnan(SN))]
def mean(lo,hi):
    """mean number of the days lo..hi beside each day"""
    out=np.full(n,np.nan); i=idx[(idx+lo>=0)&(idx+hi<n)]; out[i]=np.where(g[i+hi+1]-g[i+lo]==0,(c[i+hi+1]-c[i+lo])/(hi-lo+1),np.nan); return out
slow=mean(-182,182)
def fit(first,last,near=1,far=5,w=1/3,drop=0,boot=1000,seed=3):
    y=w*np.r_[np.nan,FL[:-1]]+(1-w)*FL if w else FL
    A=mean(-far,-near); B=mean(near,far); z=(SN==0)&(date>=first)&(date<last)&~np.isnan(y)&~np.isnan(A)&~np.isnan(B)&~np.isnan(slow)
    if drop: z&=(mean(-drop,-1)==0)&(mean(1,drop)==0)
    lev=np.searchsorted([1950,1960,1970,1981,2002,2014],date); z&=np.abs(y-np.median(y[z]))<=15
    i=idx[z]; X=np.column_stack([(lev[i]==k).astype(float) for k in np.unique(lev[i])]+[slow[i],A[i],B[i]])
    sol=lambda s:np.linalg.lstsq(X[s],y[i][s],rcond=None)[0][-2:]
    a,b=sol(np.arange(len(i))); u=np.unique(i//81); wh=[np.where(i//81==k)[0] for k in u]; r=np.random.default_rng(seed)
    bs=np.array([sol(np.concatenate([wh[j] for j in r.integers(0,len(u),len(u))])) for _ in range(boot)])
    t=lambda h:((a-b)-h*(a+b))/np.hypot(np.std((bs[:,0]-bs[:,1])-h*(bs[:,0]+bs[:,1])),.05*(a+b))
    word='FORETELLS' if t(-.1)<-2 else 'REMEMBERS' if t(1/3)>2 else 'PAST STRONGER' if t(.1)>2 else 'ALIKE' if t(-1/3)>2 and t(1/3)<-2 else 'COMING SIDE COUNTS' if t(.5)<-2 else 'CANNOT TELL'
    return f"days {len(i):4d}  a {a:+.3f}+-{bs[:,0].std():.3f}  b {b:+.3f}+-{bs[:,1].std():.3f}  lean {(a-b)/(a+b):+.2f}  t(.1) {t(.1):+.1f} t(1/3) {t(1/3):+.1f} t(.5) {t(.5):+.1f}  {word}"
def show(name,*a,**k): print(f"{name:52s}",fit(*a,**k),flush=True)
show("test, as in the plan",1988,2027); show("practice, as in the plan",1947,1988)
show("test, flux of the same day only",1988,2027,w=0); show("test, flux of the day before only",1988,2027,w=1)
print("looks after the result, not tests")
for d in (1,2): show(f"test, {d} day(s) free on both sides, then 5 days",1988,2027,near=d+1,far=d+5,drop=d)
for d in (1,2): show(f"practice, {d} day(s) free on both sides, then 5 days",1947,1988,near=d+1,far=d+5,drop=d)
