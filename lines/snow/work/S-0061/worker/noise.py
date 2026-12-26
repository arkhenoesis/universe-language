"""How many stations fall silent for G hours or more, in the 72 h around a practice landfall and in shifted windows
of the same stations and year. Only times of rows are used; no wind, no pressure."""
import sys,os,gzip,csv,datetime as D,statistics as st,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from storms import storms
M=sys.argv[1];H0=D.datetime(1990,1,1)
hr=lambda t:int((t-H0).total_seconds()//3600)
S=[s for s in storms(M+'/hurdat2.txt') if s['year']%2]
sta={}
for i,u,w,la,lo in csv.reader(open(M+'/stations.csv')): sta.setdefault(i,[]).append((u,w,float(la),float(lo)))
def hours(u,w,y):
    f=f'{M}/lite/{u}-{w}-{y}.gz'
    if not os.path.exists(f): return None
    return sorted({hr(D.datetime(int(l[:4]),int(l[5:7]),int(l[8:10]),int(l[11:13]))) for l in gzip.open(f,'rt')})
def silent(h,hs,t0,G,back=36,fwd=36):
    """None = not regular before; else (last hour, length) of the first gap of G h or more starting in the window, or False"""
    if sum((t in hs) for t in range(t0-back-120,t0-back))<108: return None
    last=None
    for t in range(t0-back,t0+fwd+1):
        if t in hs:
            if not any((x in hs) for x in range(t+1,t+G+1)):
                n=G
                while n<2000 and (t+n+1) not in hs: n+=1
                return (t,n)
    return False
if __name__=='__main__':
    out={};tot={g:[0,0,0,0] for g in (6,12,24)}
    print('id name year used | silent>=6h storm, controls mean | >=12h | >=24h')
    for s in S:
        t=s['land'][0];t0=hr(D.datetime(int(t[:4]),int(t[4:6]),int(t[6:8]),int(t[8:10])));rows=[]
        for u,w,la,lo in sta[s['id']]:
            h=hours(u,w,s['year'])
            if h: rows.append((la,lo,h,set(h)))
        line=[]
        for G in (6,12,24):
            r=[silent(h,hs,t0,G) for _,_,h,hs in rows];use=sum(x is not None for x in r);k=sum(bool(x) for x in r)
            c=[];cu=0
            for sh in (-35,-28,-21,-14,21,28,35):
                q=[silent(h,hs,t0+sh*24,G) for _,_,h,hs in rows]
                c.append(sum(bool(x) for x in q));cu+=sum(x is not None for x in q)
            tot[G][0]+=k;tot[G][1]+=use;tot[G][2]+=sum(c);tot[G][3]+=cu
            line.append(f'{k}/{use} {st.mean(c):.1f}')
            if G==12: out[s['id']]=dict(t0=t0,rows=[(la,lo,x if x is None else (list(x) if x else 0)) for (la,lo,_,_),x in zip(rows,r)])
        print(s['id'],s['name'],' | '.join(line))
    for G,v in tot.items(): print('gap',G,'storm',v[0],v[1],round(v[0]/v[1],4),'control',v[2],v[3],round(v[2]/v[3],4))
    json.dump(out,open(M+'/silence12.json','w'))
