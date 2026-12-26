"""S-0061, the locked rule (../critic/plan_attack.md, section 8, with ../orchestrator/plan_locked.md).
  python3 run.py MATERIAL practice|test count      packs -> counts per station and year
  python3 run.py MATERIAL practice|test check      number of stations, shuffled years, neighbour check (no K shown)
  python3 run.py MATERIAL practice|test K          K, the rest, the word, the second number
  python3 run.py MATERIAL practice|test looks      the looks named in the plan, without a word
  python3 run.py MATERIAL practice|test after      added after the result was seen: why is the neighbour check a little over 1? Nothing above was changed."""
import sys,os,json,datetime,warnings,numpy as np
from multiprocessing import Pool
warnings.simplefilter('ignore');NY=61;W=4;GAP=8;NEED=5;SEED=61;YEARS=np.arange(NY);NO=-32768
# ---------- counts
D=[datetime.date.fromordinal(datetime.date(1950,1,1).toordinal()+k) for k in range((datetime.date(2011,1,1)-datetime.date(1950,1,1)).days)]
DY=np.array([d.year-1950 for d in D]);DM=np.array([d.month-1 for d in D])
def count(f):
    z=np.load(f);ok=(z['V']!=NO)&(z['Q']==0);V=z['V'].astype(int);H=z['H']
    u=np.floor(V[0]/2.54+.5).astype(int);r=ok[0]&(u>=10)&(u<=199)
    P=np.bincount(DY[r]*10+u[r]%10,minlength=NY*10).reshape(NY,10)
    S=np.zeros((2,NY,12));C=np.zeros((2,NY,12),int);HR=np.zeros((2,NY,25),int)
    for k in(0,1):
        m=ok[k+1];c=DY[m]*12+DM[m];S[k]=np.bincount(c,V[k+1][m]/10,NY*12).reshape(NY,12);C[k]=np.bincount(c,minlength=NY*12).reshape(NY,12)
        h=np.where(H[k]<0,24,H[k]//100%24);m=ok[k];HR[k]=np.bincount(DY[m]*25+h[m],minlength=NY*25).reshape(NY,25) # 0 rain, 1 maximum
    return P,S,C,HR
# ---------- the rule
def places(M,ids):
    p={l[:11]:(float(l[12:20]),float(l[21:30])) for l in open(M+'/ghcnd-inventory.txt') if l[:3]=='USC' and l[31:35]=='TMAX'};return np.array([p[i] for i in ids])
def nearest(xy,k):
    a,b=np.radians(xy).T;h=np.sin((a[:,None]-a)/2)**2+np.cos(a[:,None])*np.cos(a)*np.sin((b[:,None]-b)/2)**2;d=12742*np.arcsin(np.sqrt(h));np.fill_diagonal(d,np.inf)
    n=np.argsort(d,1,kind='stable')[:,:k];return n,np.take_along_axis(d,n,1)
def yearly(S,C):
    m=np.where(C>=20,S/np.maximum(C,1),np.nan);a=m-np.nanmean(m,2,keepdims=True);return np.where((~np.isnan(a)).sum(3)>=9,np.nanmean(a,3),np.nan)
def jumps(d):
    """d ... x year: mean of 4 years from the border on, minus mean of the 4 before; 3 years needed on each side"""
    o=np.full(d.shape,np.nan)
    for y in range(W,NY-W+1):
        b,a=d[...,y-W:y],d[...,y:y+W];ok=((~np.isnan(b)).sum(-1)>=3)&((~np.isnan(a)).sum(-1)>=3);o[...,y]=np.where(ok,np.nanmean(a,-1)-np.nanmean(b,-1),np.nan)
    return o
def digits(P):
    """G - 9 for each station and border; 100 days needed on each side"""
    P=P.astype(float);o=np.full(P.shape[:2],np.nan);xlog=lambda x,e:np.where(x>0,x*np.log(np.where(x>0,x,1)/np.where(e>0,e,1)),0).sum(1)
    for y in range(W,NY-W+1):
        a,b=P[:,y-W:y].sum(1),P[:,y:y+W].sum(1);na,nb=a.sum(1,keepdims=True),b.sum(1,keepdims=True);n=np.maximum(na+nb,1);g=2*(xlog(a,na*(a+b)/n)+xlog(b,nb*(a+b)/n))
        o[:,y]=np.where((na[:,0]>=100)&(nb[:,0]>=100),g-9,np.nan)
    return o
def marks(G,cut):
    g=np.where(np.isnan(G),-np.inf,G);y=g.argmax(1);i=np.where(g.max(1)>=cut)[0];return i,y[i] # argmax takes the earlier of two equal borders
def pairs(V,i,y,at=0):
    """value at the mark (or `at` years beside it); mean at the station's borders 8 or more years from the mark, 5 needed; which marks can be used"""
    v=V[i];t=np.clip(y+at,0,NY-1);a=np.where((y+at>=0)&(y+at<NY),v[np.arange(len(i)),t],np.nan);m=(abs(YEARS-y[:,None])>=GAP)&~np.isnan(v);n=m.sum(1)
    o=np.where(m,v,0).sum(1)/np.maximum(n,1);k=~np.isnan(a)&(n>=NEED);return a[k],o[k],k
def limits(a,b,xy,f=lambda a,b:a/b,seed=SEED):
    """1,000 draws of squares of 5 and of 10 degrees; the wider pair of limits is given first"""
    r=[]
    for s in(5,10):
        c=np.unique(np.floor(xy/s),axis=0,return_inverse=True)[1].ravel();n=c.max()+1;w=np.random.default_rng(seed).multinomial(n,np.ones(n)/n,1000)
        r.append((*np.percentile(f(w@np.bincount(c,a),w@np.bincount(c,b)) if f is not DIFF else f(w@np.bincount(c,a),w@np.bincount(c,b),w@np.bincount(c)),[2.5,97.5]),s,n))
    return sorted(r,key=lambda q:q[0]-q[1])
DIFF=lambda a,b,n:100*(a-b)/n
def moved(HR):
    """share of days that went to another hour over the border; nan if the hour is given for 70 percent of days or fewer on a side"""
    o=np.full(HR.shape[:2],np.nan)
    for y in range(W,NY-W+1):
        p,q=HR[:,y-W:y].sum(1),HR[:,y:y+W].sum(1);kp,kq=p[:,:24].sum(1),q[:,:24].sum(1);ok=(kp>.7*p.sum(1))&(kq>.7*q.sum(1))
        o[:,y]=np.where(ok,abs(p[:,:24]/np.maximum(kp,1)[:,None]-q[:,:24]/np.maximum(kq,1)[:,None]).sum(1)/2,np.nan)
    return o
def word(lo,hi,rlo): return 'does not' if hi<1.15 else 'cannot tell' if lo<=1.05 else 'only with known changes' if rlo<=1 else 'knows' if lo>1.15 else 'knows a little'
class Data:
    def __init__(s,M,w):
        z=np.load(f'{M}/{w}/counts.npz');s.ids=z['ids'];s.have=z['have'];s.xy=places(M,s.ids);s.P=z['P'];s.HR=z['HR'];s.A=yearly(z['S'],z['C']);s.nb,s.km=nearest(s.xy,7)
        J=abs(jumps(s.A-np.nanmean(s.A[s.nb[:,:6]],1)));s.V=np.nanmean(J,1);s.X=np.nanmax(J,1);s.G=digits(s.P);s.i,s.y=marks(s.G,25)
        i,y=s.i,s.y;s.N=s.P.sum(2);s.hm=moved(s.HR[:,1])[i,y];s.hb=np.fmax(moved(s.HR[:,0])[i,y],s.hm)
        s.full=np.array([s.N[a,t-W:t+W].min()>=.5*np.median(s.N[a][s.N[a]>0]) for a,t in zip(i,y)]);s.new=(y>=34)&(y<=39);s.rest=(s.hm<.1)&s.full&~s.new
    def show(s,name,m=None,i=None,y=None,at=0):
        if i is None: i,y=s.i,s.y
        if m is not None: i,y=i[m],y[m]
        a,b,k=pairs(s.V,i,y,at)
        if len(a)<20: print(f'{name}: marked {len(i)}, usable {len(a)}, too few');return
        w,n=limits(a,b,s.xy[i[k]]);print(f'{name}: marked {len(i)}, usable {len(a)}, K {a.mean()/b.mean():.3f} ({w[0]:.3f} to {w[1]:.3f}; squares of {w[2]} degrees, {w[3]} of them; the other size {n[0]:.3f} to {n[1]:.3f})');return a.mean()/b.mean(),w[0],w[1]
    def more(s,c,i=None,y=None):
        if i is None: i,y=s.i,s.y
        a,b,k=pairs(np.where(np.isnan(s.X),np.nan,(s.X>c)*1.),i,y);w,n=limits(a,b,s.xy[i[k]],DIFF)
        print(f'jump over {c} C, per 100: marked {100*a.mean():.1f} ({int(a.sum())} of {len(a)}), other years {100*b.mean():.1f}, more by {100*(a-b).mean():.2f} ({w[0]:.2f} to {w[1]:.2f}; squares of {w[2]} degrees; the other size {n[0]:.2f} to {n[1]:.2f})')
def main(M,w,what):
    if what=='count':
        from fetch_test import stations
        L=stations(M,w=='test');F=[f'{M}/{w}/pack/{i}.npz' for i in L];h=[os.path.exists(f) for f in F]
        with Pool(4) as p: R=iter(p.map(count,[f for f,k in zip(F,h) if k],chunksize=8))
        e=(np.zeros((NY,10),int),np.zeros((2,NY,12)),np.zeros((2,NY,12),int),np.zeros((2,NY,25),int));R=[next(R) if k else e for k in h]
        np.savez_compressed(f'{M}/{w}/counts.npz',ids=np.array(L),have=np.array(h),**{k:np.array([r[j] for r in R]) for j,k in enumerate(('P','S','C','HR'))});print(w,'stations',len(L),'with a file',sum(h));return
    s=Data(M,w);n=len(s.ids);i,y=s.i,s.y;rng=np.random.default_rng(SEED)
    if what=='check':
        _,_,k=pairs(s.V,i,y);print(w,'| stations',n,'| files missing',int((~s.have).sum()),f'= {100*np.mean(~s.have):.2f} percent | marked',len(i),'| usable',int(k.sum()),'| middle distance of the 6 neighbours, km',round(np.median(s.km[:,:6])))
        r=[]
        for _ in range(1000): a,b,_k=pairs(s.V,i,rng.permutation(y));r.append(a.mean()/b.mean())
        print(f'years shuffled between marked stations, 1,000 times: mean {np.mean(r):.3f}, spread {np.std(r):.3f}, highest {max(r):.3f}')
        q=s.nb[i,:3].ravel();me=np.repeat(i,3);u=np.array([[x for x in s.nb[a] if x!=b][:6] for a,b in zip(q,me)]);v=np.nanmean(abs(jumps(s.A[q]-np.nanmean(s.A[u],1))),1)
        a,b,k=pairs(v,np.arange(len(q)),np.repeat(y,3));z,o=limits(a,b,s.xy[me[k]]);print(f'neighbour check: {len(a)} neighbours, K {a.mean()/b.mean():.3f} ({z[0]:.3f} to {z[1]:.3f}; squares of {z[2]} degrees; the other size {o[0]:.3f} to {o[1]:.3f})')
        bad=[t for t,c in(('files',np.mean(~s.have)>.05),('usable stations',len(pairs(s.V,i,y)[0])<500),('shuffled years',not .95<=np.mean(r)<=1.05),('neighbours',z[0]>1.05)) if c];print('worthless by the rule:',bad or 'no',"(500 stations are asked of the test only)" if w!='test' else '')
    if what=='K':
        k,lo,hi=s.show('K');_,rl,_=s.show('the rest',s.rest);print('word:',word(lo,hi,rl));s.more(1)
    if what=='looks':
        c=marks(s.G,40);s.show('cut 40',None,*c)
        for a,b in((0,33),(34,39),(40,60)): s.show(f'{a+1950} to {b+1950}',(y>=a)&(y<=b))
        s.show('hour moved (over 30 percent of days, rain or maximum)',s.hb>.3);s.show('hour the same (under 10 percent, both)',s.hb<.1);s.show('hour not known',np.isnan(s.hb))
        s.show('the rest, if the hour of the rain must be the same too',(s.hb<.1)&s.full&~s.new)
        c=np.stack([[s.P[a,t-W:t].sum(0),s.P[a,t:t+W].sum(0)] for a,t in zip(i,y)]);z=(c[:,:,0]/c.sum(2)).max(1);s.show('tenths (digit 0 on over half the days before or after)',z>.5);s.show('not tenths',z<=.5)
        s.more(.5)
        pk=[(a,t) for a in range(n) for t in range(NY) if s.X[a,t]>1 and s.X[a,t]>=np.nanmax(s.X[a,max(0,t-4):t+5])]
        def found(i,y): m=np.zeros((n,NY+2),bool);m[i,y]=m[i,y+1]=m[i,y-1]=True;return 100*np.mean([m[p] for p in pk])
        print(f'large jumps (over 1 C, largest within 4 years): {len(pk)}; with a mark within a year {found(i,y):.1f} percent; by chance {np.mean([found(i,rng.permutation(y)) for _ in range(50)]):.1f}')
        print('beside the mark, by years from it:')
        for k in range(-6,7): s.show(f' {k:+d}',at=k)
    if what=='after':
        q=s.nb[i,:3].ravel();me=np.repeat(i,3);yy=np.repeat(y,3);u=np.array([[x for x in s.nb[a] if x!=b][:6] for a,b in zip(q,me)]);J=abs(jumps(s.A[q]-np.nanmean(s.A[u],1)));v=np.nanmean(J,1)
        def line(name,v,m):
            a,b,k=pairs(v[m],np.arange(m.sum()),yy[m]);z,_o=limits(a,b,s.xy[me[m][k]]);print(f'{name}: {len(a)} neighbours, K {a.mean()/b.mean():.3f} ({z[0]:.3f} to {z[1]:.3f})')
        new=(yy>=34)&(yy<=39);line('neighbour check, all',v,yy>0);line(' marks 1984 to 1989',v,new);line(' all other marks',v,~new)
        cal=np.nanmean(s.V,0);line(' each jump over the mean of all stations in that year',v/cal,yy>0)
        own=dict(zip(i,y));same=np.array([a in own and abs(own[a]-t)<=1 for a,t in zip(q,yy)]);print(' neighbours that carry their own mark within a year:',int(same.sum()),'of',len(q));line(' without these',v,~same)
        keep=s.V;s.V=keep/cal;s.show('K, each jump over the mean of all stations in that year');s.show('the rest, the same way',s.rest);s.V=keep
if __name__=='__main__': main(*sys.argv[1:4])
