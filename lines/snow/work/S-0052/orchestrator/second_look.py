"""Second look at S-0052, written by the lead from the raw lists alone (SonotaCo SNMv3), without opening the worker's programs.
usage: second_look.py FOLDER_WITH_CSV"""
import csv,sys,glob,os,numpy as np
from datetime import datetime,timezone
R=6371.
def xyz(lon,lat,h):
    a,b=np.radians(lon),np.radians(lat); r=R+h; return np.stack([r*np.cos(b)*np.cos(a),r*np.cos(b)*np.sin(a),r*np.sin(b)],-1)
def load(p):
    out=[]
    with open(p,encoding='latin1') as f:
        r=csv.reader(f); h=[c.split('(')[0].strip() for c in next(r)]; ix={(c[:-1] if c in ('lng1m','lat1m','lng2m','lat2m') else c):i for i,c in enumerate(h)}   # the name changes with the year
        keys=['mjd','ra','de','vg','amag','dur','lng1','lat1','H1','lng2','lat2','H2','Ncam']
        for x in r:
            try: out.append([float(x[ix[k]]) for k in keys]+[x[ix['Shower']].strip()])
            except (ValueError,IndexError): pass
    out.sort(key=lambda z:z[0]); num=np.array([z[:-1] for z in out]); return num,np.array([z[-1] for z in out])
def track_distance(d,i,j):
    """distance of the two tracks at the same height (middle of the common part, else middle of all), lines made longer"""
    top=np.minimum(d[i,8],d[j,8]); bot=np.maximum(d[i,11],d[j,11]); z=np.where(top>bot,(top+bot)/2,(d[i,8]+d[i,11]+d[j,8]+d[j,11])/4)
    P=[]
    for k in (i,j):
        A=xyz(d[k,6],d[k,7],d[k,8]); B=xyz(d[k,9],d[k,10],d[k,11]); f=(z-d[k,8])/np.where(d[k,11]==d[k,8],1e-9,d[k,11]-d[k,8]); f=np.clip(f,-3,4)
        P.append(A+(B-A)*f[:,None])
    return np.linalg.norm(P[0]-P[1],axis=1)
def pairs(t,tmax,shift=0.):
    I=[];J=[]
    if shift:
        lo=np.searchsorted(t,t+shift-tmax); hi=np.searchsorted(t,t+shift+tmax)
    else: lo=np.arange(len(t))+1; hi=np.maximum(lo,np.searchsorted(t,t+tmax,side='right'))
    for k in range(int((hi-lo).max())):
        a=np.nonzero(lo+k<hi)[0]; I.append(a); J.append(lo[a]+k)
    return np.concatenate(I),np.concatenate(J)
def angle(d,i,j):
    a,b=np.radians(d[:,1]),np.radians(d[:,2]); c=np.sin(b[i])*np.sin(b[j])+np.cos(b[i])*np.cos(b[j])*np.cos(a[i]-a[j]); return np.degrees(np.arccos(np.clip(c,-1,1)))
edges=np.array([0,.5,1,2,5,10,20,50,100,200,400]); tb=np.array([0,.25,.5,1,2,4,8])
if __name__=="__main__":
    H=np.zeros(len(edges)-1); H0=H.copy(); T=np.zeros((len(tb)-1,)); T0=T.copy(); Tq=T.copy(); T0q=T.copy(); n=0; same=[]; allpairs=0; store={}
    for p in sorted(glob.glob(os.path.join(sys.argv[1],'0*.csv'))):
        d,s=load(p); t=(d[:,0]-d[0,0])*86400; n+=len(t); store[os.path.basename(p)[:3]]=(d,s,t)
        i,j=pairs(t,2.); D=track_distance(d,i,j); H+=np.histogram(D,edges)[0]; k=D<5
        same.append(np.c_[np.abs(t[i]-t[j])[k],angle(d,i,j)[k],np.abs(d[i,3]-d[j,3])[k],np.abs(d[i,4]-d[j,4])[k],D[k],np.abs(d[i,8]-d[j,8])[k]])
        for sh in (60,-60,120,-120):
            a,b=pairs(t,2.,sh); H0+=np.histogram(track_distance(d,a,b),edges)[0]/8      # a shifted clock looks to both sides
        # similar direction and speed, 20 to 200 km apart: how are they spread in time?
        for sh in (0,60,-60,120,-120):
            a,b=pairs(t,8.,sh); q=(track_distance(d,a,b)>20)&(track_distance(d,a,b)<200)
            sim=q&(angle(d,a,b)<4)&(np.abs(d[a,3]-d[b,3])<3); dt=np.abs(t[b]-t[a]-sh)
            if sh==0: T+=np.histogram(dt[q],tb)[0]; Tq+=np.histogram(dt[sim],tb)[0]
            else: T0+=np.histogram(dt[q],tb)[0]/8; T0q+=np.histogram(dt[sim],tb)[0]/8
    print("entries",n); print("pairs within 2 s, by distance of the tracks at the same height")
    for k in range(len(H)): print("  %5.1f to %5.1f km: seen %6d  by chance %8.1f"%(edges[k],edges[k+1],H[k],H0[k]))
    S=np.concatenate(same); print("pairs below 5 km: %d = %.0f per 10,000 entries"%(len(S),len(S)/n*1e4))
    print("  medians: time %.2f s, direction %.2f deg, speed %.2f km/s, brightness %.2f mag, distance %.2f km, begin height %.2f km"%tuple(np.median(S,0)))
    print("pairs 20 to 200 km apart, by time difference (all / similar direction and speed): seen, chance")
    for k in range(len(T)): print("  %4.2f to %4.2f s: %6d %8.1f   /  %5d %7.1f"%(tb[k],tb[k+1],T[k],T0[k],Tq[k],T0q[k]))
    rows=[(1,'007','2007-10-20 17:34'),(3,'009','2009-10-21 18:40'),(4,'009','2009-12-22 18:54'),(5,'012','2012-12-13 16:19'),(6,'012','2012-12-13 16:38'),(9,'017','2017-12-13 18:08'),(10,'018','2018-04-21 18:27'),(11,'019','2019-07-30 18:56'),(12,'019','2019-09-13 19:07'),(13,'019','2019-12-14 16:24'),(15,'020','2020-10-27 19:27'),(17,'022','2022-12-14 16:26'),(18,'022','2022-12-14 17:35')]
    want={1:4,3:4,4:5,5:4,6:5,9:7,10:4,11:5,12:4,13:6,15:4,17:4,18:4}
    print("the groups: entries of the densest 11 s in that minute (or the next), time, begin and end height, speed, brightness, distance to the first entry")
    for r,y,w in rows:
        d,s,t=store[y]; m=(datetime.fromisoformat(w).replace(tzinfo=timezone.utc).timestamp()/86400+40587-d[0,0])*86400
        c=np.nonzero((t>m-6)&(t<m+66))[0]; best=max(((np.sum((t[c]>=t[k])&(t[c]<t[k]+11)),-k) for k in c)); k=-best[1]; g=c[(t[c]>=t[k])&(t[c]<t[k]+11)]
        D=track_distance(d,np.full(len(g),g[0]),g); print(" row %d, printed %d entries, here %d"%(r,want[r],len(g)))
        for q,e in zip(g,D): print("    +%5.2f s  %5.1f %5.1f km  %5.1f km/s  %4.1f mag  %6.1f km  %s cameras %d"%(t[q]-t[g[0]],d[q,8],d[q,11],d[q,3],d[q,4],e,s[q],d[q,12]))
