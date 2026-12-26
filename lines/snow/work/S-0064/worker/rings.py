# reads ring files; gives for each stand the matrix years x trees of width / mean width of the five years before
import numpy as np, warnings
warnings.filterwarnings("ignore")
def load(path):
    cores={}
    for l in open(path,errors="replace"):
        l=l.rstrip("\n\r")
        if len(l)<18: continue
        cid=l[:8].strip()
        try: y=int(l[8:12]); v=[int(l[i:i+6]) for i in range(12,min(len(l),72),6) if l[i:i+6].strip()]
        except ValueError: continue
        if not(-3000<y<2030) or not cid or not v: continue
        d=cores.setdefault(cid,{})
        for k,x in enumerate(v):
            if x in(999,-9999): break
            if x>=0: d[y+k]=x
    return {c:d for c,d in cores.items() if len(d)>=30}
def ratio(d):
    y0,y1=min(d),max(d); a=np.full(y1-y0+1,np.nan)
    for y,x in d.items(): a[y-y0]=x
    r=np.full(len(a),np.nan)
    for i in range(5,len(a)):
        m=a[i-5:i].mean()
        if m>0: r[i]=a[i]/m
    return y0,r
def stand(path,mintrees=10):
    c=load(path)
    if len(c)<mintrees: return None,"too few cores"
    tr={}
    for k in c: tr.setdefault(k[:-1],[]).append(k)
    if len(c)/len(tr)>3: return None,"tree names unreadable"
    if len(tr)<mintrees: return None,"too few trees"
    y0=min(min(d) for d in c.values()); y1=max(max(d) for d in c.values())
    R=np.full((y1-y0+1,len(tr)),np.nan)
    for j,ks in enumerate(tr.values()):
        S=np.full((len(ks),y1-y0+1),np.nan)
        for i,k in enumerate(ks):
            a,r=ratio(c[k]); S[i,a-y0:a-y0+len(r)]=r
        R[:,j]=np.nanmean(S,0)
    ok=np.isfinite(R).sum(1)>=mintrees
    if ok.sum()<100: return None,"under 100 years with ten trees"
    return (np.arange(y0,y1+1)[ok],R[ok]),"used"
def classes(R):
    m=np.nanmedian(R,1); q=np.argsort(np.argsort(m))/len(m)
    return np.where(q<.1)[0],np.where(q>=.9)[0],np.where((q>=.4)&(q<.6))[0]
def scores(R):
    # ranks inside each year (ties shared), centred, spread 1; missing = 0 with mask
    from math import sqrt
    Z=np.zeros_like(R); K=np.isfinite(R)
    for t in range(len(R)):
        x=R[t,K[t]]; u,inv,n=np.unique(x,return_inverse=True,return_counts=True)
        rk=(np.cumsum(n)-(n-1)/2)[inv]; rk=rk-rk.mean(); s=rk.std()
        Z[t,K[t]]=rk/s if s>0 else 0
    return Z,K
def pairmean(Z,K,y,a,b,gap=10):
    G=np.abs(y[a][:,None]-y[b][None])>=gap
    n=K[a].astype(float)@K[b].T.astype(float); s=Z[a]@Z[b].T; G&=n>=8
    return s[G].sum()/n[G].sum() if G.any() else np.nan
