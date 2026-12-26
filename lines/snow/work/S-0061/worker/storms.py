"""Storms by rule_storms.md. Prints practice storms; for test storms only the count."""
import sys
def storms(path):
    out=[];cur=None
    for l in open(path):
        p=[x.strip() for x in l.split(',')]
        if l[:2]=='AL': cur=dict(id=p[0],name=p[1],pts=[]);out.append(cur)
        elif cur and len(p)>7:
            lat=float(p[4][:-1])*(1 if p[4][-1]=='N' else -1);lon=float(p[5][:-1])*(1 if p[5][-1]=='E' else -1)
            cur['pts'].append((p[0]+p[1],p[2],p[3],lat,lon,int(p[6])))
    r=[]
    for s in out:
        y=int(s['id'][4:])
        if not 1996<=y<=2024: continue
        for q in s['pts']:
            if q[1]=='L' and q[2]=='HU' and 24.4<=q[3]<=45 and -98<=q[4]<=-66 and not (q[4]>-79.9 and q[3]<32) and not (q[4]<-97 and q[3]<25.9):
                s['land']=q;s['year']=y;r.append(s);break
    return r
if __name__=='__main__':
    a=storms(sys.argv[1]);p=[s for s in a if s['year']%2]
    print('practice',len(p),'test',len(a)-len(p))
    for s in p: print(s['id'],s['name'],s['land'])
