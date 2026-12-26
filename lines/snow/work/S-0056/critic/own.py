"""Critic's own program for S-0056. Reads the group lists anew, does not import the worker's code.
BLIND: real longitudes of old and new groups are only ever paired across DIFFERENT minima (pair() asserts it).
Same-minimum pairs exist only with invented longitudes (flag invented=True)."""
import os,glob,datetime as D,collections
import numpy as np
DATA=os.environ["SUNDATA"]; CR=27.2753
# minima as printed by SILSO (13-month smoothed), year and month
PRINT=[(1878,12),(1890,3),(1902,1),(1913,7),(1923,8),(1933,9),(1944,2),(1954,4),(1964,10),(1976,3),(1986,9),(1996,8),(2008,12)]
M0=np.array([D.date(y,m,15).toordinal() for y,m in PRINT],float)
wr=lambda x:(x+180)%360-180
lon=lambda t,c:(c-360*((t%CR)/CR))%360          # frame turning once in 27.2753 days as seen from the Earth
def groups():
    r=collections.defaultdict(list)
    for f in sorted(glob.glob(DATA+"/z/g*.txt"))+[DATA+"/g%d.txt"%y for y in (2014,2015,2016)]:
        for l in open(f,errors="replace"):
            try: d=D.date(int(l[:4]),int(l[4:6]),int(l[6:8])).toordinal(); row=(d+float(l[8:12] or .5),float(l[63:68]),float(l[69:74]),float(l[40:44]),float(l[57:62]))
            except ValueError: continue
            g=l[12:20].strip()
            if g not in("","0"): r[g].append(row)
    out=[]
    for g,v in r.items():
        v=sorted(set(v)); s=[v[0]]
        for a in v[1:]:
            if a[0]-s[-1][0]>15: out.append(s); s=[]
            s.append(a)
        out.append(s)
    # first time, latitude, distance from the middle, largest area, printed Carrington longitude
    return np.array(sorted((s[0][0],s[0][1],s[0][2],max(x[3] for x in s),s[0][4]) for s in out))
def families(G,border=15.,slope=5.,half=1.5,move=0.):
    F=[]
    for m in M0+move*365.25:
        dt=(G[:,0]-m)/365.25; g=G[np.abs(dt)<=half]; dt=dt[np.abs(dt)<=half]
        new=np.abs(g[:,1])>border-slope*dt
        F.append((g[~new],g[new]))
    return F
def pair(i,j,F,s=0,lag=14,H=20,sep=10,hem=1,rate=0.,invented=False,amin=0):
    """old family of j (moved by whole rotations to minimum i) against new family of i.
    returns near and all for each new group. rate: extra turning (deg/day) of the frame. hem 1 same half, 0 both, -1 other"""
    assert invented or i!=j
    o,n=F[j][0],F[i][1]; k=(round((M0[i]-M0[j])/CR)+s)*CR
    o=o[o[:,3]>=amin]; n=n[n[:,3]>=amin]
    dt=n[:,0][None]-(o[:,0]+k)[:,None]
    ok=(np.abs(dt)<=lag)&(np.abs(np.abs(o[:,1])[:,None]-np.abs(n[:,1])[None])>=sep)
    if hem: ok&=(o[:,1][:,None]*n[:,1][None]>0)==(hem>0)
    d=wr(lon(n[:,0],n[:,2])[None]-lon(o[:,0],o[:,2])[:,None]-rate*dt)
    return ((np.abs(d)<=H)&ok).sum(0),ok.sum(0)
def stat(P,vote):
    a=np.concatenate([p[0] for p in P]).astype(float); b=np.concatenate([p[1] for p in P]).astype(float)
    if vote=="pairs": return a.sum()/max(b.sum(),1)
    if vote=="group": q=b>0; return (a[q]/b[q]).mean()
    if vote=="minimum": return np.mean([p[0].sum()/p[1].sum() for p in P if p[1].sum()>=5])
    if vote=="capped":   # each new group counts at most as sqrt of its partners
        q=b>0; return (a[q]/b[q]**.5).sum()/(b[q]**.5).sum()
def false_world(F,rng,use,**k):
    return [pair(i,int(rng.choice([q for q in range(len(F)) if q!=i])),F,int(rng.integers(-4,5)),**k) for i in use]
