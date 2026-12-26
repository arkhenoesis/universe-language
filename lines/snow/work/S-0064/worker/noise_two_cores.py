# Power of the MAIN test: bad years are read from one core of a tree, the compared years from the OTHER core (a wrongly dated or
# faulty core cannot imitate a habit then). Names shuffled inside stand and year, both cores of a tree together. No real habit computed.
import sys,glob,numpy as np,collections
sys.path.insert(0,sys.argv[2]); from rings import *
rng=np.random.default_rng()
def cross(Z,Y,K,y,a,b):
    G=np.abs(y[a][:,None]-y[b][None])>=10; m=K[a].astype(float)@K[b].T.astype(float); s=Z[a]@Y[b].T; G&=m>=8
    return s[G].sum()/m[G].sum() if G.any() else np.nan
S=[]
for f in sorted(glob.glob(sys.argv[1]+"/practice/*.rwl")):
    s,_=stand(f)
    if not s: continue
    y,R=s; t={}; c=load(f)
    for q in c: t.setdefault(q[:-1],[]).append(q)
    t=[v for v in t.values() if len(v)>1]
    if len(t)<8: continue
    D=[np.full((len(y),len(t)),np.nan) for _ in range(2)]
    for a in range(len(t)):
        for b in range(2):
            y0,r=ratio(c[t[a][b]]); d=dict(zip(range(y0,y0+len(r)),r)); D[b][:,a]=[d.get(int(x),np.nan) for x in y]
    both=np.isfinite(D[0])&np.isfinite(D[1])
    for d in D: d[~both]=np.nan
    if (both.sum(1)>=8).sum()<60: continue
    S.append((y,D,classes(R),both.sum(1).max()))
C=[x[2] for x in S]; N=np.array([x[3] for x in S],float); null=[]
print("practice stands for the two-core test",len(S),"trees with both cores, middle stand",np.median(N))
for r in range(10):
    row=[]
    for y,D,c,_ in S:
        Q=[d.copy() for d in D]
        for a in range(len(y)):
            q=np.where(np.isfinite(D[0][a]))[0]; p=rng.permutation(q)
            for b in(0,1): Q[b][a,q]=D[b][a,p]
        (Z1,K1),(Z2,K2)=scores(Q[0]),scores(Q[1]); B,G,O=c
        def x(p,q):
            KK=K1; return (cross(Z1,Z2,KK,y,p,q)+cross(Z2,Z1,KK,y,p,q))/2
        row.append([x(B,B),x(G,G),x(B,G),x(O,O)])
    null.append(row)
null=np.array(null); print("spread of one stand, bad-bad good-good bad-good ordinary",np.round(np.nanstd(null,0).mean(0),4))
def P(m): 
    d=(m[...,0]-m[...,3])*(m[...,1]-m[...,3]); return np.where((m[...,0]>m[...,3])&(m[...,1]>m[...,3]),-(m[...,2]-m[...,3])/np.sqrt(np.abs(d)),np.nan)
n=int(572*len(S)/60*0.65)
print("stands expected in the test after drought check and doubles (65 of 100 of the usable):",n)
T=N.astype(int); rngB=np.array([len(c[0]) for c in C],float)
print("each test below: fresh stands drawn from the practice stands, their REAL shuffled noise, plus a planted habit")
Tm=int(T.max())
def world(h,p,k):
    i=rng.integers(0,len(S),n); e=null[rng.integers(0,10,n),i]; e2=null[rng.integers(0,10,n),i]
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
print("PAYS: 95 percent range of p above 0.5. FREE: below 0.5. Also needed: habit above ordinary years in bad and in good years (lower end");print("over 0.005), both halves of the stands and a second, noisier version on the same side of 0.5. Shares of 100 tests in percent.")
print("h own habit, k always better trees, p price: PAYS FREE NO-HABIT CANNOT-TELL | middle p found, width of range")
for k in(.03,):
  for h in(.02,.05,.10):
    for p in(0,.2,.35,.65,.8,1):
        res=collections.Counter();ph=[];wd=[]
        for t in range(100):
            X,X2,w=world(h,p,k); j=rng.integers(0,n,(200,n)); ww=w[j]; bs=(X[j]*ww[...,None]).sum(1)/ww.sum(1)[:,None]
            hb=np.percentile(np.minimum(bs[:,0],bs[:,1])-bs[:,3],2.5); q=P(bs); m=est(X,w)
            lo,hi=np.nanpercentile(q,[2.5,97.5]) if np.isfinite(q).mean()>.95 else (-9,9)
            hv=[float(P(est(X[::2],w[::2]))),float(P(est(X[1::2],w[1::2]))),float(P(est(X2,w)))]
            ph.append(float(P(m)));wd.append(hi-lo)
            if hb<=.005: res["NO"]+=1
            elif lo>.5 and min(hv)>.5: res["PAYS"]+=1
            elif hi<.5 and max(hv)<.5: res["FREE"]+=1
            else: res["CT"]+=1
        print(f"h {h:4.2f} k {k:4.2f} p {p:4.2f}: {res['PAYS']/1:4.0f} {res['FREE']/1:4.0f} {res['NO']/1:4.0f} {res['CT']/1:4.0f} | {np.nanmedian(ph):5.2f} {np.median(wd):5.2f}",flush=True)
