"""Reads the Greenwich + USAF/NOAA group lists (1874-2016). Used blind: callers print only counts,
never the difference of longitude between a last and a next group."""
import os,sys,glob,datetime as D,collections
import numpy as np
DATA=os.environ.get("SUNDATA")
def syn(lat):  # degrees a day seen from the Earth (Newton & Nunn 1951, long-lived groups)
    return 14.38-2.96*np.sin(np.radians(lat))**2-0.9856
def load():
    rows=collections.defaultdict(list); days=set(); miss=set()
    files=[f for f in sorted(glob.glob(DATA+"/z/g*.txt"))]+[DATA+"/g%d.txt"%y for y in (2014,2015,2016)]
    seen=set()
    for f in files:
        k=os.path.basename(f)
        if k in seen: continue
        seen.add(k)
        for l in open(f,errors="replace"):
            if len(l)<70: continue
            try:
                y,m,d=int(l[0:4]),int(l[4:6]),int(l[6:8]); day=D.date(y,m,d).toordinal(); t=day+float(l[8:12] or .5)
            except ValueError: continue
            g=l[12:20].strip()
            try: lat=float(l[63:68]); cmd=float(l[69:74]); area=float(l[40:44])
            except ValueError: continue
            if g in("","0"): miss.add(day); continue
            rows[g].append((t,day,lat,cmd,area)); days.add(day)
    for l in open(DATA+"/MissingDays.txt"):
        l=l.rstrip()
        try: miss.add(D.date(int(l[0:4]),int(l[4:6]),int(l[6:8])).toordinal())
        except ValueError: pass
    G=[]
    for g,r in rows.items():
        r.sort(); s=[r[0]]
        for a in r[1:]:
            if a[1]-s[-1][1]>15: G.append((g,s)); s=[]
            s.append(a)
        G.append((g,s))
    out=[dict(id=g,d0=s[0][1],d1=s[-1][1],t0=s[0][0],t1=s[-1][0],lat0=s[0][2],lat1=s[-1][2],c0=s[0][3],c1=s[-1][3],amax=max(x[4] for x in s)) for g,s in G]
    out.sort(key=lambda a:a["t0"])
    return out,days,miss
BORDER=float(os.environ.get("BORDER",0)); SHIFT=float(os.environ.get("SHIFT",0))   # to move the settings
MINIMA=[1878.96,1889.8,1901.6,1913.6,1923.6,1933.7,1944.1,1954.3,1964.8,1976.2,1986.7,1996.6,2008.9]
def yr(day): 
    d=D.date.fromordinal(int(day)); return d.year+(d.timetuple().tm_yday-.5)/365.25
def family(day,lat):
    """0 = old family, 1 = new; only within 1.5 years of a minimum. The border follows the valley between
    the two humps of latitude (latitudes.txt): 15 degrees at the minimum, 5 less each year."""
    y=yr(day); m=min(MINIMA,key=lambda q:abs(q-y)); dt=y-m
    if abs(dt)>1.5: return None
    return int(abs(lat)>15+BORDER-5*(dt-SHIFT))
