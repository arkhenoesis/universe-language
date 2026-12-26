"""Practice storms only. When does the strongest wind come at stations that kept reporting, against the last word of
those that fell silent? What would a cut at the times of the silent ones hide at the others? Naive path guess."""
import sys,os,json,math,gzip,csv,datetime as D,numpy as np,runpy,io,contextlib
M=sys.argv[1];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): F=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),'frame.py'))
st,J,S,H0=F['st'],F['J'],F['S'],D.datetime(1990,1,1);rng=np.random.default_rng(1)
sta={}
for i,u,w,la,lo in csv.reader(open(M+'/stations.csv')): sta.setdefault(i,{})[(float(la),float(lo))]=(u,w)
def wind(u,w,y):
    o={}
    for l in gzip.open(f'{M}/lite/{u}-{w}-{y}.gz','rt'):
        v=int(l[37:43])
        if v>=0: o[int((D.datetime(int(l[:4]),int(l[5:7]),int(l[8:10]),int(l[11:13]))-H0).total_seconds()//3600)]=v/10
    return o
alive=[];dead=[];hod=[]
for i,z in st.items():
    k=0
    for la,lo,x in J[i]['rows']:
        if x is None: continue
        r=z['a'][k];k+=1
        if abs(r[3])>100: continue
        u,w=sta[i][(la,lo)];W=wind(u,w,S[i]['year']);t0=J[i]['t0'];p=r[4]
        a=[(t-t0-p,W[t]) for t in W if -24<=t-t0-p<=12]
        if x:
            dead.append((i,r[2]-p));hod.append(x[0]%24)
        elif len(a)>=33: alive.append((i,sorted(a)))
pk=[(i,max(a,key=lambda q:q[1])[0]) for i,a in alive]
ids=sorted(st);d=np.array([q[1] for q in dead]);k=np.array([q[1] for q in pk])
print('within 100 km: silent',len(d),'in storms',len({q[0] for q in dead}),'kept on',len(k))
print('last word minus closest pass, h: quartiles',np.round(np.percentile(d,[25,50,75]),1),'| peak wind of the others',np.round(np.percentile(k,[25,50,75]),1))
def stat(I):
    a=np.concatenate([[q[1] for q in dead if q[0]==i] for i in I]);b=np.concatenate([[q[1] for q in pk if q[0]==i] for i in I])
    P=(a[:,None]<b[None,:]).mean() if len(a) and len(b) else np.nan
    return P,(np.median(b)-np.median(a)) if len(a) and len(b) else np.nan
print('chance that a last word comes before a peak of another station, and middle lead in h',np.round(stat(ids),2))
B=np.array([stat(rng.choice(ids,len(ids))) for _ in range(1000)]);print('95 of 100, storms drawn',np.round(np.nanpercentile(B,[2.5,97.5],axis=0),2).tolist())
rt=[];pr=[]
for i,a in alive:
    m=max(q[1] for q in a)
    if m<=0: continue
    for c in d:
        b=[q[1] for q in a if q[0]<=c]
        if b: rt.append(max(b)/m);pr.append(max(b)<m)
print('others cut at the times of the silent: peak hidden in',round(np.mean(pr),2),'of cases; seen maximum over true, quartiles',np.round(np.percentile(rt,[25,50,75]),2))
print('last word by UTC hour, 4 blocks of 6 h',np.histogram(hod,[0,6,12,18,24])[0],'exactly hour 23 or 0:',sum(h in(23,0) for h in hod))
print('naive path (due north, 20 km/h, through the middle of the window), miss km:',end=' ')
for i,z in st.items():
    if (~np.isnan(z['a'][:,2])).sum()<6: continue
    m=np.abs(z['g'])<=12;print(z['name'],round(np.hypot(z['X'][m],z['Y'][m]-20*z['g'][m]).mean()),end='; ')
print()
from storms import storms
a=[s for s in storms(M+'/hurdat2.txt')];print('test storms (count only):',sum(s['year']%2==0 for s in a),'practice',len(st))
