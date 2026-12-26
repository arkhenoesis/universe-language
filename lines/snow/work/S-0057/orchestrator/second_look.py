"""The lead's second look at S-0057: own program, written from the words of the plan; nothing of the worker is imported.
Stations: every file whose name ends with ', UK' (the worker: a fixed list of 183). Days need 12 known hours of field.
Season: 27-day mean over the ring of the year. Chance: whole years of field swapped.   Use: second_look.py DATAFOLDER"""
import sys,glob,os,csv,calendar,datetime as T,numpy as np
from multiprocessing import Pool
R=sys.argv[1]; YE=list(range(1975,2025)); OLD=list(range(2001,2007)); NEW=[y for y in YE if y not in OLD]
def slot(d): return d.timetuple().tm_yday-1-(1 if calendar.isleap(d.year) and d.month>2 else 0)     # 29 February falls on 1 March's place and is left out
def station(f):
    seen=np.zeros(365); th=np.zeros(365); y=None
    with open(f) as h:
        for r in csv.DictReader(h):
            if not r['NAME'].endswith(', UK'): return None
            d=T.date.fromisoformat(r['DATE']); y=d.year
            if (d.month,d.day)==(2,29): continue
            seen[slot(d)]=1; th[slot(d)]=r['FRSHTT'].zfill(6)[4]=='1'
    return (y,os.path.basename(f),seen,th) if seen.sum()>=329 and th.sum()>=1 else None
def field(y):
    out=np.full(365,np.nan); s={}; f=R+'/omni/h/%d.dat'%y
    for l in open(f):
        w=l.split(); bx,by=float(w[12]),float(w[13])
        if bx<900 and by<900: s.setdefault(int(w[1]),[]).append(1 if bx>0 and by<0 else -1 if bx<0 and by>0 else 0)
    for n,v in s.items():
        d=T.date(y,1,1)+T.timedelta(n-1)
        if (d.month,d.day)!=(2,29) and len(v)>=12: m=np.mean(v); out[slot(d)]=1 if m>.3 else -1 if m<-.3 else 0
    return out
if __name__=='__main__':
    with Pool(4) as p: S=[s for s in p.map(station,sorted(glob.glob(R+'/gsod_open/*/*.csv')),chunksize=40) if s]; F=dict(zip(YE,p.map(field,YE)))
    six=set.intersection(*[{s[1] for s in S if s[0]==y} for y in OLD])
    print("stations that count in 1975, 2003, 2024:",[sum(s[0]==y for s in S) for y in (1975,2003,2024)],"; counting in all six years 2001-2006:",len(six))
    def run(name,years,keep=lambda s:True,days=np.arange(365),draws=4000):
        W=np.array([sum((s[2] for s in S if s[0]==y and keep(s)),np.zeros(365)) for y in years]); H=np.array([sum((s[3] for s in S if s[0]==y and keep(s)),np.zeros(365)) for y in years])
        m=(H.sum(1)/W.sum(1))[:,None]; c=(H/np.maximum(W,1)/m).mean(0); c=np.convolve(np.r_[c[-13:],c,c[:13]],np.ones(27)/27,'valid'); E=c*m*W
        H,E,W=H[:,days],E[:,days],W[:,days]; D=np.array([F[y][days] for y in years]); n=len(years)
        q=np.array([[[ (H[i]*(D[j]==1)).sum(),(E[i]*(D[j]==1)).sum(),(H[i]*(D[j]==-1)).sum(),(E[i]*(D[j]==-1)).sum()] for j in range(n)] for i in range(n)])
        f=lambda v:v[0]/v[1]/(v[2]/v[3]); r=f(sum(q[i,i] for i in range(n))); g=np.random.default_rng(57); z=[]
        while n>6 and len(z)<draws:
            p=g.permutation(n)
            if (p!=np.arange(n)).all(): z.append(f(q[np.arange(n),p].sum(0)))
        raw=(H*(D==1)).sum()/(W*(D==1)).sum()/((H*(D==-1)).sum()/(W*(D==-1)).sum())
        print(f"{name:44s} R {r:.3f}  raw {raw:.3f}  thunder {int(H.sum()):6d}"+(f"  swaps {np.quantile(z,.025):.2f} to {np.quantile(z,.975):.2f}, as high {np.mean(np.array(z)>=r):.2f}" if z else ''),flush=True)
    run("2001-2006, the paper's years, all UK stations",OLD); run("2001-2006, stations of all six years",OLD,lambda s:s[1] in six)
    run("44 new years, all UK stations",NEW); run("44 new years, stations of all six years",NEW,lambda s:s[1] in six)
    run("the same poles as the paper's years",[y for y in NEW if 1981<=y<=1989 or 2007<=y<=2012]); run("the other poles",[y for y in NEW if y<=1979 or 1991<=y<=1999 or 2015<=y<=2023])
    run("June to August only (a look)",NEW,days=np.arange(151,243))
