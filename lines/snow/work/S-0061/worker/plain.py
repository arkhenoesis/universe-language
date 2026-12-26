"""A second program for K and the second number. Plain loops, no code shared with run.py or the critic; numpy only opens the packs.
  python3 plain.py MATERIAL practice|test"""
import sys,os,math,random,hashlib,calendar
from multiprocessing import Pool
from numpy import load
base,group=sys.argv[1],sys.argv[2]
calendar_days=[(y,m) for y in range(1950,2011) for m in range(1,13) for _ in range(calendar.monthrange(y,m)[1])]

def station_list():
    first,last,spot={},{},{}
    for row in open(os.path.join(base,'ghcnd-inventory.txt')):
        name,lat,lon,kind,a,b=row.split()
        if name.startswith('USC') and kind in('PRCP','TMAX','TMIN'):
            first[name,kind]=int(a);last[name,kind]=int(b);spot[name]=(float(lat),float(lon))
    chosen=[]
    for name in spot:
        if all(first.get((name,k),9999)<=1950 and last.get((name,k),0)>=2000 for k in('PRCP','TMAX','TMIN')):
            practice=int(hashlib.sha256(name.encode()).hexdigest()[0],16)<4
            if practice==(group=='practice'): chosen.append(name)
    return chosen,spot

def read(name):
    """digit counts by year, and for maximum and minimum the yearly departure"""
    path=os.path.join(base,group,'pack',name+'.npz')
    digit={y:[0]*10 for y in range(1950,2011)};temp=[{},{}]
    if not os.path.exists(path): return digit,temp
    box=load(path);value=box['V'].tolist();flag=box['Q'].tolist()
    for (y,m),v,f in zip(calendar_days,value[0],flag[0]):
        if v>0 and f==0:
            inch100=round(v*10/25.4)
            if 10<=inch100<=199: digit[y][inch100%10]+=1
    for k in(0,1):
        months={}
        for ym,v,f in zip(calendar_days,value[k+1],flag[k+1]):
            if v!=-32768 and f==0: months.setdefault(ym,[]).append(v)
        mean={ym:sum(x)/len(x)/10 for ym,x in months.items() if len(x)>=20}
        usual={}
        for m in range(1,13):
            x=[v for (y,mm),v in mean.items() if mm==m]
            if x: usual[m]=sum(x)/len(x)
        for y in range(1950,2011):
            x=[mean[y,m]-usual[m] for m in range(1,13) if (y,m) in mean]
            if len(x)>=9: temp[k][y]=sum(x)/len(x)
    return digit,temp

def xlnx(x): return x*math.log(x) if x>0 else 0.0
def best_border(digit):
    top=None
    for y in range(1954,2008):
        before=[sum(digit[t][k] for t in range(y-4,y)) for k in range(10)];after=[sum(digit[t][k] for t in range(y,y+4)) for k in range(10)]
        if sum(before)<100 or sum(after)<100: continue
        g=2*(sum(map(xlnx,before+after))-xlnx(sum(before))-xlnx(sum(after))-sum(xlnx(a+b) for a,b in zip(before,after))+xlnx(sum(before)+sum(after)))-9
        if top is None or g>top[0]+1e-9: top=(g,y)
    return top

def sizes(own,others):
    """year -> size of the jump for maximum and minimum"""
    out={}
    for k in(0,1):
        gap={}
        for y,v in own[k].items():
            x=[o[k][y] for o in others if y in o[k]]
            if x: gap[y]=v-sum(x)/len(x)
        for y in range(1954,2008):
            b=[gap[t] for t in range(y-4,y) if t in gap];a=[gap[t] for t in range(y,y+4) if t in gap]
            if len(a)>=3 and len(b)>=3: out.setdefault(y,[]).append(abs(sum(a)/len(a)-sum(b)/len(b)))
    return out

def spread(rows,figure):
    answer=[]
    for size in(5,10):
        group_of={}
        for r in rows: group_of.setdefault((math.floor(r[2][0]/size),math.floor(r[2][1]/size)),[]).append(r)
        part=[(sum(r[0] for r in g),sum(r[1] for r in g),len(g)) for g in group_of.values()];dice=random.Random(2026);got=[]
        for _ in range(1000):
            d=dice.choices(part,k=len(part));got.append(figure(sum(x[0] for x in d),sum(x[1] for x in d),sum(x[2] for x in d)))
        got.sort();answer.append((got[24],got[974],size))
    return max(answer,key=lambda x:x[1]-x[0])

if __name__=='__main__':
    names,spot=station_list()
    with Pool(4) as pool: record=dict(zip(names,pool.map(read,names,chunksize=16)))
    ball={}
    for n in names:
        a,b=(math.radians(x) for x in spot[n]);ball[n]=(math.cos(a)*math.cos(b),math.cos(a)*math.sin(b),math.sin(a))
    marked=0;first=[];second=[]
    for n in names:
        top=best_border(record[n][0])
        if top is None or top[0]<25: continue
        marked+=1;year=top[1]
        close=sorted((x for x in names if x!=n),key=lambda x:(math.dist(ball[n],ball[x]),x))[:6]
        s=sizes(record[n][1],[record[x][1] for x in close])
        far=[y for y in s if abs(y-year)>=8]
        if year not in s or len(far)<5: continue
        first.append((sum(s[year])/len(s[year]),sum(sum(s[y])/len(s[y]) for y in far)/len(far),spot[n]))
        second.append((float(max(s[year])>1),sum(max(s[y])>1 for y in far)/len(far),spot[n]))
    a=sum(r[0] for r in first)/sum(r[1] for r in first);l=spread(first,lambda x,y,m:x/y)
    b=100*sum(r[0]-r[1] for r in second)/len(second);m=spread(second,lambda x,y,m:100*(x-y)/m)
    print(f'{group}: stations {len(names)}, marked {marked}, usable {len(first)}, K {a:.4f} ({l[0]:.3f} to {l[1]:.3f}, squares of {l[2]} degrees); over 1 C, marked minus other years, per 100: {b:.3f} ({m[0]:.2f} to {m[1]:.2f}, squares of {m[2]} degrees)')
