"""S-0053: reader for NASA OMNI, 5 minutes (yearly files, 49 words a line, see hroformat.txt).
The files stay outside the repository; their folder is given in the variable OMNI_DIR.
Taken: field size B, By and Bz (GSM), speed V, index AL. Fill values are gaps.
supply = V * B^2 * sin^4(half of the angle between the field and north), as in worlds.py: angle = arctan2(|By|, Bz).
Times are taken as they stand (already shifted to the bow shock nose)."""
import os, gzip, calendar, numpy as np
COL=dict(year=0,day=1,hour=2,minute=3,B=13,By=17,Bz=18,V=21,AL=38)
FILL=dict(B=9999.99,By=9999.99,Bz=9999.99,V=99999.9,AL=99999)
def read(lines):
    a=np.loadtxt(lines,usecols=list(COL.values()),ndmin=2); d={k:a[:,i].copy() for i,k in enumerate(COL)}
    for k,f in FILL.items(): d[k][d[k]>=f-.02]=np.nan
    return d
def slot(d): return ((d['day']-1)*288+d['hour']*12+d['minute']/5)
def supply(d): return d['V']*d['B']**2*np.sin(np.arctan2(np.abs(d['By']),d['Bz'])/2)**4
def path(y): return os.path.join(os.environ['OMNI_DIR'],'raw',f'omni_5min{y}.asc.gz')
def year(y):
    """supply and dip (= -AL) of one year, NaN where missing"""
    with gzip.open(path(y),'rt') as f: d=read(f)
    n=(366 if calendar.isleap(y) else 365)*288; s=slot(d)
    assert len(s)==n and (d['year']==y).all() and (s==np.arange(n)).all(), f'{y}: a time is missing or out of order'
    return supply(d),-d['AL']
def bridge(Q):
    """plan_change.md, point 2: ONE missing step with a value on both sides gets the mean of the two neighbours; longer gaps stay"""
    g=np.isnan(Q); one=np.zeros(len(Q),bool); one[1:-1]=g[1:-1]&~g[:-2]&~g[2:]; i=np.where(one)[0]; Q=Q.copy(); Q[i]=(Q[i-1]+Q[i+1])/2
    return Q
def span(first,last,take,bridged=True):
    """one time axis from first to last year. A year not in `take` is one long gap and its file is not opened."""
    Q=[];b=[];yr=[]
    for y in range(first,last+1):
        n=(366 if calendar.isleap(y) else 365)*288
        q,x=year(y) if y in take else (np.full(n,np.nan),)*2
        Q.append(q);b.append(x);yr.append(np.full(n,y))
    Q=np.concatenate(Q); return series(bridge(Q) if bridged else Q,np.concatenate(b))+(np.concatenate(yr),)
def series(Q,b):
    """gaps: supply set to 0, dip filled by a straight line, both marked in bad; whatever touches a marked step is dropped later"""
    gq,gb=np.isnan(Q),np.isnan(b); Q=np.where(gq,0,Q); Q=Q/Q[~gq].mean(); t=np.arange(len(b)); b=np.interp(t,t[~gb],b[~gb])
    return Q,b,(gq|gb).astype(float),gq,gb
