# Noise and power with real rings of the practice stands. Tree names are shuffled inside each stand and year
# (unstored coin) BEFORE anything is compared between trees. The real habit is never computed here.
import sys,glob,numpy as np,collections
sys.path.insert(0,sys.argv[2]); from rings import *
rng=np.random.default_rng()
S=[];why=collections.Counter()
for f in sorted(glob.glob(sys.argv[1]+"/practice/*.rwl")):
    s,w=stand(f); why[w]+=1
    if s: S.append(s)
print(dict(why)); 
print("trees per stand, quarter/middle/three quarters",np.percentile([s[1].shape[1] for s in S],[25,50,75]))
print("years per stand",np.percentile([len(s[0]) for s in S],[25,50,75]))
b=[];z=[]
for y,R in S:
    B,G,O=classes(R); m=np.nanmedian(R,1); b.append([np.median(m[B]),np.median(m[O]),np.median(m[G])]); z.append(np.nanmean(R[B]==0))
print("median growth ratio in bad, ordinary, good years",np.round(np.median(b,0),2),"share of missing rings in bad years",round(float(np.mean(z)),3))
def shuffled(R):
    Q=R.copy()
    for t in range(len(Q)):
        k=np.where(np.isfinite(Q[t]))[0]; Q[t,k]=Q[t,rng.permutation(k)]
    return Q
def five(y,Z,K,c):
    B,G,O=c; return [pairmean(Z,K,y,B,B),pairmean(Z,K,y,G,G),pairmean(Z,K,y,B,G),pairmean(Z,K,y,O,O)]
C=[classes(R) for y,R in S]; N=np.array([s[1].shape[1] for s in S],float)
null=[]
for r in range(40): null.append([five(y,*scores(shuffled(R)),c) for (y,R),c in zip(S,C)])
null=np.array(null)
print("shuffled names: mean of bad-bad, good-good, bad-good, ordinary-ordinary",np.round(np.nanmean(null,(0,1)),4))
print("spread of one stand",np.round(np.nanstd(null,0).mean(0),4))
def P(m): 
    d=(m[...,0]-m[...,3])*(m[...,1]-m[...,3]); return np.where((m[...,0]>m[...,3])&(m[...,1]>m[...,3]),-(m[...,2]-m[...,3])/np.sqrt(np.abs(d)),np.nan)
n=int(572*len(S)/60*0.65)
print("stands expected in the test after drought check and doubles (65 of 100 of the usable):",n)
T=N.astype(int); rngB=np.array([len(c[0]) for c in C],float)
print("each test below: fresh stands drawn from the practice stands, their REAL shuffled noise, plus a planted habit")
Tm=int(T.max())
def world(h,p,k):
    i=rng.integers(0,len(S),n); e=null[rng.integers(0,40,n),i]; e2=null[rng.integers(0,40,n),i]
    hs=np.minimum(h*rng.lognormal(-.18,.6,n),.8)[:,None]; ps=np.clip(p+rng.normal(0,.3,n),-1,1)[:,None]
    # each stand has only its T trees: the habit of these few trees is itself a small sample
    t=T[i]; mk=np.arange(Tm)[None]<t[:,None]; g=rng.normal(size=(3,n,Tm)); u=g[0]; v=-ps*u+np.sqrt(1-ps**2)*g[1]
    parts=[np.sqrt(hs)*u+np.sqrt(k)*g[2],np.sqrt(hs)*v+np.sqrt(k)*g[2],np.sqrt(k)*g[2]]
    parts=[(x-(x*mk).sum(1,keepdims=True)/t[:,None])*mk for x in parts]; b,d,o=parts
    X=np.stack([(b*b).sum(1),(d*d).sum(1),(b*d).sum(1),(o*o).sum(1)],1)/t[:,None]
    X+=rng.normal(size=(n,4))*(2*np.sqrt((h+k)/rngB[i]/t))[:,None]     # habit times the noise of single years
    e=np.nan_to_num(e); e2=np.nan_to_num(e2)
    return X+e, X+e+e2/2, N[i]
def est(X,w): return np.nansum(X*w[:,None],0)/w.sum()
print("PAYS: 95 percent range of p above 0.5. FREE: below 0.5. Also needed: habit above ordinary years in bad and in good years (lower end");print("over 0.005), both halves of the stands and a second, noisier version on the same side of 0.5. Shares of 300 tests in percent.")
print("h own habit, k always better trees, p price: PAYS FREE NO-HABIT CANNOT-TELL | middle p found, width of range")
for k in(.03,.10):
  for h in((.01,.02,.05,.15) if k<.05 else (.05,)):   # run in two parts for time
    for p in(0,.2,.35,.5,.65,.8,1):
        res=collections.Counter();ph=[];wd=[]
        for t in range(300):
            X,X2,w=world(h,p,k); j=rng.integers(0,n,(200,n)); ww=w[j]; bs=(X[j]*ww[...,None]).sum(1)/ww.sum(1)[:,None]
            hb=np.percentile(np.minimum(bs[:,0],bs[:,1])-bs[:,3],2.5); q=P(bs); m=est(X,w)
            lo,hi=np.nanpercentile(q,[2.5,97.5]) if np.isfinite(q).mean()>.95 else (-9,9)
            hv=[float(P(est(X[::2],w[::2]))),float(P(est(X[1::2],w[1::2]))),float(P(est(X2,w)))]
            ph.append(float(P(m)));wd.append(hi-lo)
            if hb<=.005: res["NO"]+=1
            elif lo>.5 and min(hv)>.5: res["PAYS"]+=1
            elif hi<.5 and max(hv)<.5: res["FREE"]+=1
            else: res["CT"]+=1
        print(f"h {h:4.2f} k {k:4.2f} p {p:4.2f}: {res['PAYS']/3:4.0f} {res['FREE']/3:4.0f} {res['NO']/3:4.0f} {res['CT']/3:4.0f} | {np.nanmedian(ph):5.2f} {np.median(wd):5.2f}",flush=True)
