"""Point 5. Chance groups after double entries are merged; own merging, own counting. usage: chance_merged.py FOLDER_snm [runs]"""
import sys,math,numpy as np
from itertools import combinations
from own_load import *
F=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 300; rng=np.random.default_rng(13); CACHE={}
def merged(y,lab,tm=2.0):
    if (y,tm) not in CACHE:
        d=year(F,y); i,j=near(d['t'],tm+1); D,dt=gap(d,i,j); k=(D<5)&(np.minimum(abs(dt),abs(d['t'][j]-d['t'][i]))<tm); p=list(range(len(d['t'])))
        def f(x):
            while p[x]!=x: p[x]=p[p[x]]; x=p[x]
            return x
        for a,b in zip(i[k].tolist(),j[k].tolist()):
            a,b=f(a),f(b); p[max(a,b)]=min(a,b)
        keep=np.array([f(x)==x for x in range(len(p))]); CACHE[y,tm]=(d,keep)
    d,keep=CACHE[y,tm]; m=keep&(d['sh']==lab); return d['t'][m],d['vg'][m],d['u'][m]
def count(t,v,u,n,T,dv,th):
    """separate groups of n within T s with all speeds within dv and all directions within th"""
    c=2*np.sin(np.radians(th)/2); hi=np.searchsorted(t,t+T,'right'); c0=0; last=-1
    for a in np.nonzero(hi-np.arange(len(t))>=n)[0]:
        if a<=last: continue
        q=[b for b in range(a+1,hi[a]) if abs(v[b]-v[a])<=dv and np.linalg.norm(u[a]-u[b])<=c]
        if len(q)<n-1: continue
        for s in combinations(q,n-1):
            if np.ptp(v[[a,*s]])<=dv and all(np.linalg.norm(u[x]-u[z])<=c for x,z in combinations(s,2)): c0+=1; last=s[-1]; break
    return c0
def run(y,lab,n,T,dv,th,N=N,tm=2.0):
    t,v,u=merged(y,lab,tm); real=count(t,v,u,n,T,dv,th); x=[]
    for _ in range(N):
        s=t+rng.uniform(-900,900,len(t)); o=np.argsort(s); x.append(count(s[o],v[o],u[o],n,T,dv,th))
    return real,np.mean(x),np.std(x)/N**.5
print('A. the groups, double entries merged (printed limits of speed and direction)')
for g,y,l,n,T,dv,th in ((1,2007,'ORI_ja',4,6.74,1.93,1.55),(1,2007,'ORI_ja',3,6.74,1.93,1.55),(2,2007,'ORI_ja',4,10.51,1.87,4.43),(9,2017,'GEM_ja',4,8.01,1.62,4.45),(13,2019,'GEM_ja',5,4.28,2.2,2.2),(15,2020,'ORI_ja',3,7.54,2.71,3.82)):
    print('  group %2d as %d in %.2f s: in the list %d, by chance %.3f +- %.3f'%((g,n,T)+run(y,l,n,T,dv,th,N*5)),flush=True)
print('B. the kind of group 13 (5 Geminids within 4.28 s) in all 16 years: in the list, by chance')
for dv,th in ((2.2,2.2),(2.7,4.45)):
    r=[run(y,'GEM_ja',5,4.28,dv,th) for y in range(2007,2023)]; print('  speed within %.1f km/s, direction within %.2f deg: %d in the lists, %.2f by chance'%(dv,th,sum(x[0] for x in r),sum(x[1] for x in r)),flush=True)
print("C. all groups that pass the paper's own cut (its formula below 0.1, its rates), double entries merged, speed within 2.7 km/s and direction within 4.45 deg")
Z={'GEM_ja':(150,96),'PER_ja':(100,168),'ORI_ja':(20,168)}
def Ntot(n,T,z,h): k=3600/T; mu=z/k; return 3*h*k*mu**n/math.factorial(n)*math.exp(-mu)
for l,(z,h) in Z.items():
    tr=tc=0; txt=[]
    for n in (4,5,6,7):
        T=max([q*.864 for q in range(1,16) if Ntot(n,q*.864,z,h)<.1],default=0)
        if not T: continue
        r=[run(y,l,n,T+.4,2.7,4.45,max(40,N//5)) for y in range(2007,2023)]; a,b=sum(x[0] for x in r),sum(x[1] for x in r); txt.append('%d in %.2f s: seen %d, chance %.2f'%(n,T,a,b))
    print('  %s  %s'%(l,'; '.join(txt)),flush=True)
print("D. the paper's own formula for what is left after merging (cut: below 0.1)")
for g,n,T,l in ((1,4,6.048,'ORI_ja'),(1,3,6.048,'ORI_ja'),(2,4,10.368,'ORI_ja'),(9,4,7.776,'GEM_ja'),(13,5,4.32,'GEM_ja'),(15,3,6.912,'ORI_ja')): print('  group %2d as %d in %.2f s: %.3f'%(g,n,T,Ntot(n,T,*Z[l])))
print('E. group 13 by year: Geminids after merging, in the list, by chance (2.2 km/s, 2.2 deg)')
for y in range(2007,2023): print('  %d %5d  %d  %.2f'%((y,len(merged(y,'GEM_ja')[0]))+run(y,'GEM_ja',5,4.28,2.2,2.2,200)[:2]),flush=True)
print('F. Orionids, 4 in 11.23 s, entries below 5 km merged up to 4 s instead of 2 s')
r=[run(y,'ORI_ja',4,11.63,2.7,4.45,100,4.0) for y in range(2007,2023)]; print('  seen %d, chance %.2f'%(sum(x[0] for x in r),sum(x[1] for x in r)))
