"""The lead's second look at S-0058: own program from the raw files, written from the words of the plan; nothing imported.
Differs on purpose: season by a smooth curve (year mean times three pairs of waves fitted over the summer) in place of the
27-day mean; error by leaving out each summer in turn and by drawing summers again.   Use: second_look.py FOLDER"""
import sys,glob,csv,datetime as T,numpy as np
from multiprocessing import Pool
OLD=list(range(1998,2010)); A=list(range(1990,1998)); B=list(range(2010,2025))
def one(f):
    rows=[]
    with open(f) as h:
        for r in csv.DictReader(h):
            d=T.date.fromisoformat(r['DATE'])
            if 6<=d.month<=8:
                if not (32.5<=float(r['LATITUDE'] or 0)<=40 and -100<=float(r['LONGITUDE'] or 0)<=-80): return None
                rows.append((d.toordinal(),d.weekday(),r['FRSHTT'].zfill(6)[4]=='1',float(r['TEMP_ATTRIBUTES'] or 0)))
    if len(rows)<80 or sum(x[2] for x in rows)<5: return None
    h=np.array([x[3] for x in rows]); wd=np.array([x[1] for x in rows])
    if h.mean()<20 or abs(h[wd<5].mean()-h[wd>4].mean())>1: return None
    return d.year,[(x[0],x[2]) for x in rows]
if __name__=='__main__':
    with Pool(4) as p: S=[s for s in p.map(one,sorted(glob.glob(sys.argv[1]+'/gsod/**/*.csv',recursive=True)),chunksize=20) if s]
    Y=sorted({s[0] for s in S}); H={y:np.zeros(92) for y in Y}; W={y:np.zeros(92) for y in Y}; N={y:0 for y in Y}
    for y,r in S:
        z=T.date(y,6,1).toordinal(); N[y]+=1
        for o,t in r: W[y][o-z]+=1; H[y][o-z]+=t
    x=np.arange(92)/92*np.pi
    def counts(years,week=None,shift=0):
        """thunder and expected, Tue-Thu and Sat-Mon, one row a summer; week = false week of that length"""
        s=np.mean([H[y]/W[y]/(H[y].sum()/W[y].sum()) for y in years],0); X=np.column_stack([np.ones(92)]+[g(k*x) for k in (1,2,3) for g in (np.sin,np.cos)]); s=X@np.linalg.lstsq(X,s,rcond=None)[0]; out=[]
        for y in years:
            z=T.date(y,6,1).toordinal(); w=(np.arange(92)+z-1-shift)%7      # 0 = Monday
            E=s*W[y]*H[y].sum()/W[y].sum(); a=np.isin(w,[1,2,3]); b=np.isin(w,[5,6,0]); out.append([H[y][a].sum(),E[a].sum(),H[y][b].sum(),E[b].sum()])
        return np.array(out)
    f=lambda c:(c[0]/c[1])/(c[2]/c[3]); g=np.random.default_rng(58)
    def tell(name,years,**k):
        c=counts(years,**k); r=f(c.sum(0)); bs=[f(c[g.integers(0,len(c),len(c))].sum(0)) for _ in range(4000)]; print(f"{name:42s} R {r:.3f}   95 of 100 draws of summers {np.quantile(bs,.025):.2f} to {np.quantile(bs,.975):.2f}",flush=True); return r
    print("stations that count: least",min(N[y] for y in A+B),"most",max(N[y] for y in A+B))
    tell("1998-2009, the printed years",OLD); tell("23 other summers",A+B); tell("1990-1997",A); tell("2010-2024",B)
    print("looks"); tell("23 summers without 2021 and 2023",[y for y in A+B if y not in (2021,2023)]); tell("2010-2024 without 2021 and 2023",[y for y in B if y not in (2021,2023)]); tell("all 35 summers",A+OLD+B); tell("23 summers, days one later",A+B,shift=1)
