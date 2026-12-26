"""Packs the few columns the rule needs: rain, maximum, minimum, their quality and source flags, hour of reading; days 1950 to 2010.
  python3 fetch_test.py MATERIAL practice    packs the 811 practice files that are on disk (loads nothing)
  python3 fetch_test.py MATERIAL test        loads the test stations from the open bucket noaa-ghcn-pds, 4 at a time, two tries, keeps the packs only"""
import sys,os,io,gzip,time,json,hashlib,datetime,collections,urllib.request,numpy as np
from multiprocessing import Pool
D0=datetime.date(1950,1,1).toordinal();ND=datetime.date(2011,1,1).toordinal()-D0;EL={b'PRCP':0,b'TMAX':1,b'TMIN':2};NO=-32768
def stations(M,test):
    e=collections.defaultdict(dict)
    for l in open(M+'/ghcnd-inventory.txt'):
        if l[:3]=='USC' and l[31:35] in('TMAX','TMIN','PRCP'): e[l[:11]][l[31:35]]=(int(l[36:40]),int(l[41:45]))
    return sorted(k for k,v in e.items() if len(v)==3 and all(a<=1950 and b>=2000 for a,b in v.values()) and (hashlib.sha256(k.encode()).hexdigest()[0] not in '0123')==test)
def pack(b,i):
    """bytes of one packed station file -> value, quality flag, source flag, hour (3 x days)"""
    V=np.full((3,ND),NO,np.int16);Q=np.zeros((3,ND),np.uint8);S=np.zeros((3,ND),np.uint8);H=np.full((3,ND),-1,np.int16);day={};n=0;twice=0;cut=0
    for l in io.BytesIO(gzip.decompress(b)):
        if l[21:25] not in EL or not b'1950'<=l[12:16]<=b'2010': continue
        p=l.rstrip(b'\r\n').split(b',');d=p[1]
        if p[0].decode()!=i: raise ValueError('other station')
        if d not in day: day[d]=datetime.date(int(d[:4]),int(d[4:6]),int(d[6:8])).toordinal()-D0
        t=day[d];k=EL[p[2]];v=int(p[3]);n+=1
        if V[k,t]!=NO: twice+=1
        if not -32000<v<32000: cut+=1;continue
        V[k,t]=v;Q[k,t]=p[5][0] if p[5] else 0;S[k,t]=p[6][0] if p[6] else 0;H[k,t]=int(p[7]) if p[7] else -1
    return dict(V=V,Q=Q,S=S,H=H),(n,twice,cut)
def save(f,d):
    with open(f+'.part','wb') as g: np.savez_compressed(g,**d)
    os.replace(f+'.part',f)
def job(a):
    M,i,test,out=a;f=f'{out}/{i}.npz'
    if os.path.exists(f): return i,'had',0,(0,0,0)
    if not test:
        d,c=pack(open(f'{M}/ghcn/{i}.csv.gz','rb').read(),i);save(f,d);return i,'ok',0,c
    why=[]
    for k in range(2):
        try:
            time.sleep(.2+2*k)
            r=urllib.request.Request(f'https://noaa-ghcn-pds.s3.amazonaws.com/csv.gz/by_station/{i}.csv.gz',headers={'User-Agent':'research script'})
            with urllib.request.urlopen(r,timeout=60) as u: b=u.read()
            d,c=pack(b,i);save(f,d);return i,'ok' if k==0 else 'ok at the second try',len(b),c
        except Exception as x: why.append(f'{type(x).__name__} {getattr(x,"code","")}'.strip())
    return i,'failed: '+'; '.join(why),0,(0,0,0)
if __name__=='__main__':
    M,which=sys.argv[1:3];test=which=='test';out=f'{M}/{which}/pack';os.makedirs(out,exist_ok=True);L=stations(M,test);assert len(L)==(2431 if test else 811)
    log=f'{M}/{which}/log.json';old=json.load(open(log)) if os.path.exists(log) else {}
    gone={i for i,r in old.items() if r[0].startswith('failed')} # two tries were used: not asked again
    with Pool(4) as p:
        for n,(i,s,b,c) in enumerate(p.imap_unordered(job,[(M,i,test,out) for i in L if i not in gone]),1):
            if s!='had': old[i]=[s,b,c]
            if n%50==0 or n==len(L)-len(gone): json.dump(old,open(log,'w'));print(n,flush=True) if n%200==0 else None
    json.dump(old,open(log,'w'));c=collections.Counter(r[0] for r in old.values())
    print(which,'stations by the rule',len(L),'| packs',len(os.listdir(out)),'|',dict(c),'| MB passed through',round(sum(r[1] for r in old.values())/1e6),'| MB kept',round(sum(os.path.getsize(f'{out}/{x}') for x in os.listdir(out))/1e6))
    print('rows used',sum(r[2][0] for r in old.values()),'| a day given twice',sum(r[2][1] for r in old.values()),'| values too large to keep',sum(r[2][2] for r in old.values()))
    print('failed:',sorted(i for i,r in old.items() if r[0].startswith('failed')) or 'none')
