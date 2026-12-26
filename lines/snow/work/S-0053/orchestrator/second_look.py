"""The lead's second look: own reader, own finders A and B from the words of the plan, own sums. The worker's files are not imported.
After the main numbers: looks (not tests) at the odd sign of the link with the supply BEFORE.  Use: second_look.py FOLDER_WITH_YEARLY_GZ"""
import sys,gzip,numpy as np
from scipy.signal import find_peaks
from scipy.stats import rankdata
from concurrent.futures import ProcessPoolExecutor
F=sys.argv[1]; YEARS=[y for y in range(1998,2021) if y not in(2002,2009)]; ST=80.
def year(y):
    # columns counted from 0: 13 field size, 17 By GSM, 18 Bz GSM, 21 speed, 38 AL
    a=np.loadtxt(gzip.open(f'{F}/omni_5min{y}.asc.gz','rt'),usecols=(13,17,18,21,38))
    b,by,bz,v,al=a.T; bad=(b>9999)|(by>9999)|(bz>9999)|(v>99999); al=np.where(al>=99999,np.nan,al)
    th=np.arctan2(np.abs(by),bz); q=np.where(bad,np.nan,v*b*b*np.sin(th/2)**4)
    one=np.isnan(q[1:-1])&~np.isnan(q[:-2])&~np.isnan(q[2:]); k=np.where(one)[0]+1; q[k]=(q[k-1]+q[k+1])/2
    return y,q,-al                       # -AL: a dip becomes a hill
def findA(h):
    out=[];last=-99
    for i in np.where(h[3:]-h[:-3]>ST)[0]:
        if i-last<12 or i+24>=len(h): continue
        if h[i+3:i+9].mean()-h[i]<.8*ST: continue
        out.append((i,h[i:i+18].max()-h[i])); last=i
    return np.array(out)
def findB(h):
    g=np.convolve(h,np.ones(5)/5,'same'); pk,pr=find_peaks(g,prominence=ST,wlen=145); out=[]
    for p,lo in zip(pk,pr['left_bases']):
        seg=g[lo:p+1]; base=seg.min(); on=lo+np.where(seg<base+.15*(g[p]-base))[0][-1]; out.append((on,g[p]-base))
    return np.array(out)
R=lambda v:rankdata(v)/len(v)
def partial(x,y,C):
    X=np.column_stack([np.ones(len(x))]+C); f=lambda v:v-X@np.linalg.lstsq(X,v,rcond=None)[0]; a,b=f(x),f(y); return a@b/np.sqrt((a@a)*(b@b))
def rows(q,h,ev,W2):
    c=np.r_[0,np.cumsum(np.nan_to_num(q)/12)]; bad=np.r_[0,np.cumsum(np.isnan(q)|np.isnan(h))]; t=ev[:,0].astype(int); s=ev[:,1]
    a,m,z=t[:-2],t[1:-1],t[2:]; w=(m-a>12+W2+3)&(z-m>12+W2+3)&(m-a<144)&(z-m<144)&(bad[z]==bad[a]); a,m,z=a[w],m[w],z[w]
    return np.column_stack([s[1:-1][w],c[m-12]-c[a+W2],c[z-12]-c[m+W2],c[m]-c[m-12],c[m+W2]-c[m],(m-a)/12.,h[m],m//(288*10),s[:-2][w],m%288])
def number(r):
    x=[R(r[:,k]) for k in range(5)]; b=partial(x[0],x[1],[x[3],x[4],x[2]]); a=partial(x[0],x[2],[x[3],x[4],x[1]]); return b,a
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: D=list(ex.map(year,YEARS))
    for name,find in(('A',findA),('B',findB)):
        P={12:[],24:[]}; n=0
        for y,q,h in D:
            hh=np.interp(np.arange(len(h)),np.where(~np.isnan(h))[0],h[~np.isnan(h)]); ev=find(hh); n+=len(ev)
            for W2 in P:
                r=rows(q,h,ev,W2); P[W2].append(np.column_stack([r,np.full(len(r),y)]))
        P={k:np.vstack(v) for k,v in P.items()}; res={k:number(v) for k,v in P.items()}; tot=sum(a-b for b,a in res.values())
        g={k:v[:,-1]*100+v[:,7] for k,v in P.items()}; u=np.unique(np.r_[g[12],g[24]]); rg=np.random.default_rng(5); bs=[]
        ix={k:[np.where(g[k]==x)[0] for x in u] for k in P}
        for _ in range(200):
            pick=rg.integers(0,len(u),len(u)); bs.append(sum((lambda t:t[1]-t[0])(number(P[k][np.concatenate([ix[k][j] for j in pick])])) for k in P))
        print(f"finder {name}: {n/len(YEARS):.0f} events a year; pairs {len(P[12])}, {len(P[24])}; before/after cut 1h {res[12][0]:+.3f} {res[12][1]:+.3f}; cut 2h {res[24][0]:+.3f} {res[24][1]:+.3f}; SUM {tot:+.3f} +- {np.std(bs):.3f}")
        r=P[24]; x={k:R(r[:,i]) for i,k in enumerate(['size','before','after','p0','p1','wait','start','_','last'])}; C=[x['p0'],x['p1'],x['after']]
        z=lambda a,b,c:partial(x[a],x[b],c)
        print(f"  looks, cut 2 h: size and supply before, nothing held {z('size','before',[]):+.3f}; the last hour held {z('size','before',[x['p0']]):+.3f}; last hour and hours after held {z('size','before',[x['p0'],x['p1']]):+.3f}")
        print(f"  as in the plan {z('size','before',C):+.3f}; and the depth at the start held {z('size','before',C+[x['start']]):+.3f}; and the size of the last event held {z('size','before',C+[x['last']]):+.3f}")
        print(f"  size and WAIT before, plan's things held {z('size','wait',C):+.3f}; size and mean supply per hour before {partial(x['size'],R(r[:,1]/(r[:,5]-3)),C):+.3f}; before given the wait {z('size','before',C+[x['wait']]):+.3f}")
        hr=[np.where((r[:,9]//72)==k)[0] for k in range(4)]; print("  by quarter of the day (before):",' '.join(f"{number(r[i])[0]:+.2f}" for i in hr))
        deep=r[:,0]+r[:,6]; print(f"  deepest value instead of size: before {partial(R(deep),x['before'],C):+.3f}",flush=True)
