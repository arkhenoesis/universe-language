"""One hand, two instruments. Practice stations only (rule_stations.md).
For each year border: how much does the last-digit pattern change between the 4 years before and the 4 years after?
Rain: last digit of hundredths of an inch, days with 0.10 to 1.99 inch. Temperature: last digit of whole degrees F.
Question: do both change at the same border more often at one station than between two stations?"""
import sys,os,gzip,hashlib,urllib.request,collections,numpy as np
from concurrent.futures import ThreadPoolExecutor
M=sys.argv[1];N=int(sys.argv[2]);os.makedirs(M+'/ghcn',exist_ok=True)
e=collections.defaultdict(dict);pos={}
for l in open(M+'/ghcnd-inventory.txt'):
    if l[:3]=='USC' and l[31:35] in('TMAX','TMIN','PRCP'):
        e[l[:11]][l[31:35]]=(int(l[36:40]),int(l[41:45]));pos[l[:11]]=(float(l[12:20]),float(l[21:30]))
ok=[i for i,v in e.items() if len(v)==3 and all(a<=1950 and b>=2000 for a,b in v.values())]
h=lambda i:hashlib.sha256(i.encode()).hexdigest()
pr=sorted((i for i in ok if h(i)[0] in '0123'),key=h);print('stations by rule',len(ok),'practice',len(pr),'test',len(ok)-len(pr))
def get(i):
    f=f'{M}/ghcn/{i}.csv.gz'
    if not os.path.exists(f):
        r=urllib.request.Request(f'https://noaa-ghcn-pds.s3.amazonaws.com/csv.gz/by_station/{i}.csv.gz',headers={'User-Agent':'research script'})
        open(f,'wb').write(urllib.request.urlopen(r,timeout=40).read())
    return f
with ThreadPoolExecutor(8) as ex: fs=list(ex.map(get,pr[:N]))
Y0=1950;NY=61
def load(f):
    P=np.zeros((NY,10));T=np.zeros((NY,10));bad=[0,0]
    for l in gzip.open(f,'rt'):
        p=l.split(',')
        if p[2] not in('TMAX','TMIN','PRCP') or p[5]: continue
        y=int(p[1][:4])-Y0
        if not 0<=y<NY: continue
        v=int(p[3])
        if p[2]=='PRCP':
            u=round(v/2.54)
            if 10<=u<200: P[y,u%10]+=1
        else:
            F=v*.18+32;u=round(F);bad[1]+=1;bad[0]+=abs(F-u)>.1;T[y,u%10]+=1
    return P,T,bad[0]/max(1,bad[1])
def prof(C,mn,W=4):
    """G statistic (10 digits) for a change at each border, minus its expectation 9; nan if too few"""
    o=np.full(NY,np.nan)
    for y in range(W,NY-W+1):
        a=C[y-W:y].sum(0);b=C[y:y+W].sum(0);na,nb=a.sum(),b.sum()
        if min(na,nb)<mn: continue
        t=(a+b)/(na+nb)
        with np.errstate(divide='ignore',invalid='ignore'):
            g=2*(np.where(a>0,a*np.log(a/(na*t)),0).sum()+np.where(b>0,b*np.log(b/(nb*t)),0).sum())
        o[y]=g-9
    return o
if __name__=='__main__':
    R=[];ids=pr[:N]
    for i,f in zip(ids,fs):
        P,T,b=load(f);R.append((prof(P,100),prof(T,1500),b))
    GP=np.array([r[0] for r in R]);GT=np.array([r[1] for r in R]);print('files',len(R),'share of temperatures that are not whole F (middle station)',round(np.median([r[2] for r in R]),4))
    print('G-9 quartiles and 90th: rain',np.round(np.nanpercentile(GP,[25,50,75,90]),1),'temperature',np.round(np.nanpercentile(GT,[25,50,75,90]),1),'(no change: about -3, -1, 2, 6)')
    # peaks: the largest border of a station's temperature profile; is the rain profile high there?
    def rank(gp,y):
        if np.isnan(gp[y]): return np.nan
        g=gp[~np.isnan(gp)];return (g<gp[y]).mean() if len(g)>=20 else np.nan
    own=[];oth=[];big=[];co=np.zeros((2,2));rng=np.random.default_rng(1)
    def cor(a,b):
        m=~np.isnan(a)&~np.isnan(b)
        if m.sum()<25: return np.nan
        ra=a[m].argsort().argsort();rb=b[m].argsort().argsort();return np.corrcoef(ra,rb)[0,1]
    C=np.array([[cor(GT[i],GP[j]) for j in range(len(R))] for i in range(len(R))])
    dg=np.diag(C);off=C[~np.eye(len(R),dtype=bool)]
    print('rank correlation of the two profiles: same station',round(np.nanmean(dg),3),'+-',round(np.nanstd(dg)/np.sqrt((~np.isnan(dg)).sum()),3),'n',(~np.isnan(dg)).sum(),'| different stations',round(np.nanmean(off),3))
    for i in range(len(R)):
        if np.all(np.isnan(GT[i])): continue
        y=int(np.nanargmax(GT[i]));own.append(rank(GP[i],y))
        oth+= [rank(GP[j],y) for j in range(len(R)) if j!=i]
    own=np.array(own);oth=np.array(oth)
    print('rain profile at the strongest temperature border: in its top tenth, same station',round(np.nanmean(own[~np.isnan(own)]>=.9),3),'of',(~np.isnan(own)).sum(),'| other stations',round(np.nanmean(oth[~np.isnan(oth)]>=.9),3))
    def hit(i,j):
        a=np.where(np.isnan(GT[i]),-99,GT[i]);b=np.where(np.isnan(GP[j]),-99,GP[j])
        return abs(int(a.argmax())-int(b.argmax()))<=1 if a.max()>-99 and b.max()>-99 else None
    s=[hit(i,i) for i in range(len(R))];o=[hit(i,j) for i in range(len(R)) for j in range(len(R)) if i!=j]
    s=[x for x in s if x is not None];o=[x for x in o if x is not None]
    print('strongest borders of both within one year: same station',sum(s),'of',len(s),'=',round(np.mean(s),3),'| different stations',round(np.mean(o),4))
