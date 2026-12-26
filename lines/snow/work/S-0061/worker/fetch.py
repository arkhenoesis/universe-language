"""Loads hourly 'lite' files for stations within 400 km of a practice landfall. Practice storms only."""
import sys,csv,gzip,io,os,math,urllib.request,calendar
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from storms import storms
M=sys.argv[1];os.makedirs(M+'/lite',exist_ok=True)
def km(a,b,c,d):
    p=math.pi/180;h=math.sin((c-a)*p/2)**2+math.cos(a*p)*math.cos(c*p)*math.sin((d-b)*p/2)**2
    return 12742*math.asin(math.sqrt(h))
hist={}
for r in csv.DictReader(open(M+'/isd-history.csv')):
    try: hist[r['USAF'],r['WBAN']]=(float(r['LAT']),float(r['LON']))
    except ValueError: pass
S=[s for s in storms(M+'/hurdat2.txt') if s['year']%2]
inv={}
yrs={str(s['year']) for s in S}
for r in csv.DictReader(io.TextIOWrapper(gzip.open(M+'/inv.csv.z'))):
    if r['YEAR'] in yrs: inv.setdefault(r['YEAR'],{})[r['USAF'],r['WBAN']]=[int(r[m]) for m in 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()]
jobs=set();out=[]
for s in S:
    y=s['year'];m=int(s['land'][0][4:6]);la,lo=s['land'][3:5];c=[]
    for k,v in inv[str(y)].items():
        if k not in hist or hist[k]==(0,0): continue
        d=km(la,lo,*hist[k])
        if d<=400 and v[m-2]>=0.9*24*calendar.monthrange(y,m-1)[1]: c.append((k,hist[k]))
    # one file per place: within 3 km keep the one with more reports in the month before
    c.sort(key=lambda t:-inv[str(y)][t[0]][m-2]);keep=[]
    for k,p in c:
        if all(km(*p,*q)>3 for _,q in keep): keep.append((k,p))
    for k,p in keep:
        out.append((s['id'],k[0],k[1],p[0],p[1]));jobs.add((y,k))
    print(s['id'],s['name'],s['land'][0],len(keep))
csv.writer(open(M+'/stations.csv','w')).writerows(out)
print('files',len(jobs))
def get(j):
    y,k=j;f=f'{M}/lite/{k[0]}-{k[1]}-{y}.gz'
    if os.path.exists(f): return os.path.getsize(f)
    try:
        r=urllib.request.Request(f'https://noaa-isd-pds.s3.amazonaws.com/isd-lite/data/{y}/{k[0]}-{k[1]}-{y}.gz',headers={'User-Agent':'research script'})
        b=urllib.request.urlopen(r,timeout=30).read();open(f,'wb').write(b);return len(b)
    except Exception as e: return -1
if len(sys.argv)>2:
    with ThreadPoolExecutor(8) as ex: z=list(ex.map(get,sorted(jobs)))
    print('loaded',sum(x>0 for x in z),'missing',sum(x<0 for x in z),'MB',round(sum(x for x in z if x>0)/1e6,1))
