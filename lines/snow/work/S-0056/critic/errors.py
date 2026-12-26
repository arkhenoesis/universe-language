"""Which error is honest? Invented Suns without a link (strong and normal nests) and with one; how often is p <= 0.05 (one side)?"""
from suns import *
from math import erf
ND=40; tail=lambda z:.5*(1-erf(z/2**.5)); E0={"W":.110,"M":.140}
def clusters(n):
    lab=np.arange(len(n))
    for b in range(len(n)):
        c=np.where((n[b,0]-n[:b,0]<=54)&(np.abs(n[:b,1]-n[b,1])<=6)&(np.abs(wr(n[:b,4]-n[b,4]))<=15))[0]
        if len(c): lab[b]=lab[c[-1]]
    return lab
def pvals(S,m):
    k=MEAS[m]; P=measure(S,m); x=stat(P,"pairs"); r={}
    def draw(kind):
        Q=[]
        for i,(o,n) in enumerate(S):
            if kind=="false":
                j=int(rng.choice([q for q in range(13) if q!=i])); o=S[j][0].copy(); o[:,0]+=(round((M0[i]-M0[j])/CR)+int(rng.integers(-4,5)))*CR
            elif kind=="shift": o=o.copy(); o[:,0]+=int(rng.choice([-1,1])*rng.integers(6,16))*CR
            else: o=o.copy(); o[:,4]+=rng.uniform(0,360)
            Q.append(near(o,n,**k))
        return stat(Q,"pairs")
    for kind in("false","shift","turn"): r[kind]=(1+sum(draw(kind)>=x for _ in range(ND)))/(ND+1)
    a=np.concatenate([p[0] for p in P]).astype(float); b=np.concatenate([p[1] for p in P]).astype(float); e=E0[m]
    r["naive pairs"]=tail((x-e)/(e*(1-e)/b.sum())**.5)
    d=a-e*b; r["new groups"]=tail(d.sum()/((d**2).sum())**.5)
    lab=np.concatenate([1000*i+clusters(n) for i,(o,n) in enumerate(S)]); u=np.unique(lab); dc=np.array([d[lab==q].sum() for q in u]); r["new nests"]=tail(dc.sum()/((dc**2).sum())**.5)
    dm=np.array([(p[0]-e*p[1]).sum() for p in P]); r["minima"]=tail(dm.sum()/((dm**2).sum())**.5)
    return x,r
line={m:np.quantile([stat(real_false()[m],"pairs") for _ in range(250)],.95) for m in MEAS}
for nm,q,life,p,N in (("no link, nests .45",.45,100,0,24),("no link, nests .7 for a year",.7,365,0,24),("months .15",.45,100,.15,10)):
    c={m:{} for m in MEAS}
    for _ in range(N):
        S=[]
        for o,n in F:
            o=withL(o,nests(o,q,life)); L=nests(n,q,life)
            if p: L,_h=link(o,n,L,p,"months")
            S.append((o,withL(n,L)))
        for m in MEAS:
            x,r=pvals(S,m); c[m]["real false line"]=c[m].get("real false line",0)+(x>line[m])
            for a,b in r.items(): c[m][a]=c[m].get(a,0)+(b<=.05)
    for m in MEAS: print(nm,"|",m,"|",N,"|"," ".join("%s=%d"%(a.replace(" ","_"),b) for a,b in c[m].items()),flush=True)
