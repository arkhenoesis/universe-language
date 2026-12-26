"""Invented Suns. Dates, latitudes, areas and the spread of first-seen distances are real; ALL longitudes of the
worlds are invented. The lines A and B come from real families of DIFFERENT minima (own.pair forbids the same).
A part number is the first argument of every program that uses this."""
import sys
from own import *
SEED=int(sys.argv[1]); rng=np.random.default_rng(500+SEED)
G=groups(); F=families(G); POOL=G[:,2][np.abs(G[:,2])<=80]
turn=lambda lat:14.38-2.96*np.sin(np.radians(lat))**2-.9856-360/CR     # deg/day against the frame
def link(o,n,L,p,kind,used=None):
    """moves share p of the new groups to a visible place taken from an old group; returns longitudes"""
    base=lon(n[:,0],0*n[:,0]); L=L.copy(); Lo=o[:,4]; hit=np.zeros(len(n),bool)
    for b in np.where(rng.random(len(n))<p)[0]:
        dt=n[b,0]-o[:,0]; same=o[:,1]*n[b,1]>0; far=np.abs(np.abs(o[:,1])-abs(n[b,1]))>=10
        if kind in("days","big"): ok=(np.abs(dt)<=14)&same&far
        else: ok=(np.abs(dt)<=136.4)&far
        if kind=="big":
            if n[b,3]<100: continue
        sd=12 if kind in("days","big") else 15
        c=np.where(ok)[0]
        if len(c)==0: continue
        for a in rng.permutation(c)[:12]:
            x=Lo[a]+rng.normal(0,sd)+(60 if kind=="offset" else 0)+(turn(n[b,1])*dt[a] if kind=="drift" else 0)
            if abs(wr(x-base[b]))<=80: L[b]=x%360; hit[b]=True; break
    return L,hit
def nests(g,share=.45,life=100.,sd=8.,sides=0.,phase=0.):
    """one family with nests: a group joins an earlier one of the same half, 6 degrees of latitude, some months"""
    n=len(g); base=lon(g[:,0],0*g[:,0]); L=(base+rng.choice(POOL,n))%360; u=rng.random(n); v=rng.random(n)
    for b in range(n):
        if v[b]<sides:                                          # two fixed sides, 14.43 deg/day (Li 2011)
            for a in rng.permutation(2):
                x=phase+180*a+.25*(g[b,0]-g[0,0])+rng.normal(0,25)
                if abs(wr(x-base[b]))<=80: L[b]=x%360; break
        elif u[b]<share and b:
            dt=g[b,0]-g[:b,0]; w=np.exp(-dt/life)*(np.abs(g[:b,1]-g[b,1])<=6)*(rng.random(b)<np.exp(-dt/life))
            c=np.where(w>0)[0]
            for a in rng.permutation(c)[:8]:
                x=L[a]+turn(g[b,1])*dt[a]+rng.normal(0,sd)
                if abs(wr(x-base[b]))<=80: L[b]=x%360; break
    return L
def near(o,n,lag,H,hem,sep=10):
    dt=n[:,0][None]-o[:,0][:,None]; ok=(np.abs(dt)<=lag)&(np.abs(np.abs(o[:,1])[:,None]-np.abs(n[:,1])[None])>=sep)
    if hem: ok&=(o[:,1][:,None]*n[:,1][None]>0)
    return ((np.abs(wr(n[:,4][None]-o[:,4][:,None]))<=H)&ok).sum(0),ok.sum(0)
MEAS={"W":dict(lag=14,H=20,hem=1),"M":dict(lag=136.4,H=25,hem=0)}
def withL(g,L): g=g.copy(); g[:,4]=L; return g
R=[(withL(o,lon(o[:,0],o[:,2])),withL(n,lon(n[:,0],n[:,2]))) for o,n in F]       # real longitudes
def false_scene(i,j,s):
    assert i!=j
    o=R[j][0].copy(); o[:,0]+=(round((M0[i]-M0[j])/CR)+s)*CR; return o,R[i][1]
def real_false(p=0,kind="days",use=range(13)):
    out={m:[] for m in MEAS}
    for i in use:
        o,n=false_scene(i,int(rng.choice([q for q in range(13) if q!=i])),int(rng.integers(-4,5)))
        if p: n=withL(n,link(o,n,n[:,4],p,kind)[0])
        for m,k in MEAS.items(): out[m].append(near(o,n,**k))
    return out
def invented(p,kind,use=range(13)):
    S=[]; some=set(rng.permutation(13)[:4]); hits=[0,0]
    for i in use:
        o,n=F[i]; ph=rng.uniform(0,360); sd=p if kind=="sides" else 0
        o=withL(o,nests(o,sides=sd,phase=ph)); L=nests(n,sides=sd,phase=ph+.25*(n[0,0]-F[i][0][0,0]))
        if p and kind!="sides" and (kind!="some" or i in some):
            L,h=link(o,n,L,p,"months" if kind=="some" else kind); hits[0]+=h.sum()
        hits[1]+=len(n); S.append((o,withL(n,L)))
    return S,hits[0]/hits[1]
measure=lambda S,m:[near(o,n,**MEAS[m]) for o,n in S]
