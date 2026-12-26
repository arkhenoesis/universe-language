"""Which settings change the word? The same invented Sun is read with other settings; the lines are made anew for each."""
from suns import *
BASE=dict(border=0,lag=136.4,H=25,hem=0,sep=10,rate=0.,half=1.5)
SET={"base":{},"border +3":dict(border=3),"border -3":dict(border=-3),"minima 0.4 y later":dict(border=2,half=1.1),"H 10":dict(H=10),"H 20":dict(H=20),"H 30":dict(H=30),"H 40":dict(H=40),"14 d":dict(lag=14),"27 d":dict(lag=27.3),"60 d":dict(lag=60),"273 d":dict(lag=272.8),"same half":dict(hem=1),"lat apart 5":dict(sep=5),"lat apart 15":dict(sep=15),"frame 14.43":dict(rate=.25),"frame -0.2":dict(rate=-.2),"1 year":dict(half=1.)}
def scene_stat(S,q):
    k={**BASE,**q}; A=B=0
    for (g,m) in S:
        dt=(g[:,0]-m)/365.25; g=g[np.abs(dt)<=k["half"]]; dt=dt[np.abs(dt)<=k["half"]]; new=g[:,1].__abs__()>15+k["border"]-5*dt
        o,n=g[~new].copy(),g[new].copy(); r=k["rate"]; o[:,4]-=r*(o[:,0]-m); n[:,4]-=r*(n[:,0]-m)
        a,b=near(o,n,k["lag"],k["H"],k["hem"],k["sep"]); A+=a.sum(); B+=b.sum()
    return A/max(B,1)
def false_set(q,p=0):
    """as scene_stat, but old family and new family come from different minima, real longitudes"""
    k={**BASE,**q}; A=B=0
    for i in range(13):
        j=int(rng.choice([a for a in range(13) if a!=i])); o,n=RF[j][0].copy(),RF[i][1].copy(); o[:,0]+=(round((M0[i]-M0[j])/CR)+int(rng.integers(-4,5)))*CR
        if p: n=withL(n,link(o,n,n[:,4],p,"months")[0])
        r=k["rate"]; o[:,4]-=r*(o[:,0]-M0[i]); n[:,4]-=r*(n[:,0]-M0[i])
        a,b=near(o,n,k["lag"],k["H"],k["hem"],k["sep"]); A+=a.sum(); B+=b.sum()
    return A/B
names=list(SET); L={}
for nm in names:
    q={**BASE,**SET[nm]}; f=families(G,border=15+q["border"],half=q["half"]); RF=[(withL(o,lon(o[:,0],o[:,2])),withL(n,lon(n[:,0],n[:,2]))) for o,n in f]
    z=[false_set(SET[nm]) for _ in range(120)]; L[nm]=(np.quantile(z,.975),np.quantile([false_set(SET[nm],.3) for _ in range(60)],.025))
word=lambda x,l:"LINK" if x>l[0] and x>=l[1] else "WEAK" if x>l[0] else "NO" if x<l[1] else "?"
T=collections.defaultdict(lambda:np.zeros(5,int))
for kind,p in (("none",0),("months",.15),("months",.3),("months",.5),("sides",.5),("sides",.75),("drift",.5)):
    for _ in range(12):
        S,h=invented(p,kind); S=[(np.concatenate([o,n]),M0[i]) for i,(o,n) in enumerate(S)]
        w={nm:word(scene_stat(S,SET[nm]),L[nm]) for nm in names}
        for nm in names: T[kind,p,nm]+=np.array([w[nm]=="LINK",w[nm]=="WEAK",w[nm]=="NO",w[nm]=="?",w[nm]!=w["base"]])
for nm in names: print(nm,"|","%.4f %.4f"%L[nm],"|"," | ".join("%s %.2f "%(k,p)+" ".join(map(str,T[k,p,nm])) for k,p in (("none",0),("months",.15),("months",.3),("months",.5),("sides",.5),("sides",.75),("drift",.5))))
