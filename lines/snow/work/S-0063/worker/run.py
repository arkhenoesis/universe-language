"""S-0063, the test. Does a comet keep its habit? Rule: ../critic/plan_attack.md, "For the lock", with the changes of ../orchestrator/plan_locked.md.
Usage: run.py DATADIR worlds | practice | test          (one program; the part says which visits go in)
A of a visit: magnitude before minus after at day 50; above 0: brighter after.
Readings settled before any two visits were compared (the critic's programs decide):
 - observers are numbered within one comet; middle value = median; the method with more shells wins, then the one with more estimates in
   days 0 to 180, then the eye (thin.py, season40.py);
 - a comet left out: its two parts leave the sums, the common middle stays (words.py); the fresh comets alone and the season H get their own middle (words.py);
 - range: 2.5 to 97.5 percent of 10,000 draws of comets, common middle fixed (worlds.py);
 - season: critic's five things and strengths. His table is after minus before of a fainter-making thing; here it is turned round (before minus after),
   so that it stands in the same sense as A, as in his worlds. The other sense is printed too, without a word;
 - forecasts for users: no cap, no middle taken out (words.py); "others": mean of the means of all other comets, later visits too."""
import sys,json,os,numpy as np
from multiprocessing import Pool
D=sys.argv[1]; CAP=2.5; SH=(20,60,100,140); W=np.pi/180
FRESH=[4,8,24,37,63,66,68,116,118,123,126,144,154,155,185,217]; APART=[21,26,41,49,62,71,240]; PRACTICE=[2,6,10,19,22,45,67,81,88,103]
BOTHSIDES=[4,24,37,63,68,71,118]                                # worker/noise.txt, found before the lock from days and distances only
KIND=[[ord(c) for c in 'SMBIEO'],[ord(c) for c in 'CZVk']]; LIK=np.array([.9,.3,.5,.5,.3])
NOW=2461400.5                                                   # the loading day, 26 December 2026
z=dict(np.load(D+'/orbits.npz')); num=list(z['num'])
# ---------- season things (as critic/season.py)
pos=dict(np.load(D+'/critic/pos.npz')) if os.path.exists(D+'/critic/pos.npz') else None; pn=list(pos['num']) if pos else []
ec=23.4393*W; ROT=np.array([[1,0,0],[0,np.cos(ec),-np.sin(ec)],[0,np.sin(ec),np.cos(ec)]]); HA=np.linspace(0,2*np.pi,73)[:-1]
def best(lat,X,E):
    def hgt(v):
        v=v@ROT.T; ra=np.arctan2(v[:,1],v[:,0]); de=np.arcsin(v[:,2]/np.linalg.norm(v,axis=1))
        return np.arcsin(np.clip(np.sin(lat)*np.sin(de)[:,None]+np.cos(lat)*np.cos(de)[:,None]*np.cos(HA[None]-ra[:,None]),-1,1))
    return np.where(hgt(-E)<-12*W,hgt(X-E)/W,-90).max(1)
def things(n,t):
    i=pn.index(n); X=np.stack([np.interp(t,pos['t'],pos['X'][:,i,k]) for k in range(3)],1); E=np.stack([np.interp(t,pos['t'],pos['E'][:,k]) for k in range(3)],1)
    d=np.linalg.norm(X-E,axis=1); r=np.linalg.norm(X,axis=1); R=np.linalg.norm(E,axis=1)
    ph=np.arccos(np.clip((r*r+d*d-R*R)/(2*r*d),-1,1))/W; el=np.arccos(np.clip((R*R+d*d-r*r)/(2*R*d),-1,1))/W
    n_,s=best(45*W,X,E),best(-30*W,X,E); wn=.85*np.clip((n_-5)/20,0,1)+1e-6; ws=.15*np.clip((s-5)/20,0,1)+1e-6; h=(wn*np.maximum(n_,5)+ws*np.maximum(s,5))/(wn+ws)
    return np.stack([ph/30,-5*np.log10(d),np.clip((40-h)/30,0,1),np.clip((60-el)/30,0,1),ws/(wn+ws)],1)
# ---------- from estimates to arrows
def passages(n,days=None):
    "list of (day used, day of our own sum)"
    i=num.index(n); P=[p for p in z['T'][i] if p==p]
    if z['T0'][i]>0 and all(abs(z['T0'][i]-p)>300 for p in P): P.append(z['T0'][i])
    out=[]
    for p in sorted(P):
        near=[q for q in (days or {}).get(str(n),[]) if abs(q-p)<40]; out.append((min(near,key=lambda q:abs(q-p)) if near else p,p))
    return out
def side(o,y): return np.median([np.median(y[o==k],0) for k in np.unique(o)],0)
def a50(S): t=np.array(sorted(S)); a=np.array([S[k] for k in t]); return 50*(t@a)/(t@t)
def visit(n,a,T,own,season):
    "every method of one passage: dict(k,n,S shells,X season shells)"
    i=num.index(n); out=[]
    for k,S in enumerate(KIND):
        b=a[np.isin(a[:,1],S)&(abs(a[:,0]-T)<=180)]
        if len(b)<4: continue
        d=b[:,0]-T; y=b[:,6]-5*np.log10(np.interp(b[:,0],z['t'],z['d'][:,i]))-10*np.log10(np.interp(b[:,0]-(T-own),z['t'],z['r'][:,i])); U=things(n,b[:,0]) if season else None; s={}; x={}
        for lo in SH:
            A=(d>lo)&(d<=lo+40); B=(d<-lo)&(d>=-lo-40)
            if min(A.sum(),B.sum())<2 or T+lo+40>NOW: continue
            s[lo+20.]=side(b[B,2],y[B])-side(b[A,2],y[A])
            if season: x[lo+20.]=side(b[B,2],U[B])-side(b[A,2],U[A])
        if s: out.append(dict(k=k,n=len(b),S=s,X=x))
    return out
def table(L,get,days=None,shift=0.,season=False):
    "list of visits (comet, day, chosen method, all methods); comets with one visit fall out"
    V=[]
    for n in L:
        a=get(n)
        if a is None: continue
        a=a[(a[:,3]==0)&(a[:,4]==0)&np.isfinite(a[:,6])]; v=[]
        for T,own in passages(n,days):
            m=visit(n,a,T+shift,own,season)
            if m: v.append((n,T,max(m,key=lambda q:(len(q['S']),q['n'])),m))
        if len(v)>=2: V+=v
    return V
def CA(V): return np.array([v[0] for v in V]),np.array([a50(v[2]['S']) for v in V])
# ---------- H, coin, range, season, words
def parts(C,A,cap=CAP):
    u,g=np.unique(C,return_inverse=True); Z=np.eye(len(u))[g]; k=Z.sum(0); m=np.median(Z.T@A/k); x=A-m
    return u,Z,k,(np.clip(x,-cap,cap) if cap else x),m
def H(C,A,cap=CAP,per=False):
    u,Z,k,x,m=parts(C,A,cap); q=Z.T@x**2; n=((Z.T@x)**2-q)/(k*(k-1)); d=q/k
    return (n.sum()/d.sum(),n,d) if per else n.sum()/d.sum()
def coin(C,A,rng,B=10000):
    u,Z,k,x,m=parts(C,A); q=Z.T@x**2; f=lambda s:(((s@Z)**2-q)/(k*(k-1))).sum(-1); o=f(x)
    return (1+(f((rng.integers(0,2,(B,len(x)))*2-1)*x)>=o-1e-9).sum())/(B+1)
def boot(n,d,rng,B=10000): i=rng.integers(len(n),size=(B,len(n))); return np.quantile(n[i].sum(1)/d[i].sum(1),[.025,.975])
def season(C,X,A):
    h=[H(C,A-s*LIK[j]*X[:,j]) for j in range(5) for s in (1,-1)]; g=[H(C,A-X@(LIK*np.array([1,a,1,1,b]))) for a in (1,-1) for b in (1,-1)]; return min(h),min(g)
def judge(C,X,A,fresh,rng,B=10000):
    h,n,d=H(C,A,per=True); q=boot(n,d,rng,B); p=coin(C,A,rng,B); loo=(n.sum()-n)/(d.sum()-d); k=np.isin(C,fresh); hf=H(C[k],A[k]); s=min(season(C,X,A)); nf=len(set(C[k]))
    both=h>=.4 and p<.05
    if nf<15: w='worthless'
    elif both and loo.min()<.2: w='rests on one comet'
    elif both and hf<.2: w='rests on the comets in print'
    elif both and s<.25: w='may be the season'
    elif both: w='keeps'
    elif q[1]<.5: w='no strong habit'
    else: w='cannot tell'
    return dict(H=h,lo=q[0],hi=q[1],coin=p,Hfresh=hf,nfresh=nf,loo_min=loo.min(),loo_max=loo.max(),season=s,word=w)
def misses(C,A):
    "per comet: miss of the last visit, of the mean of the other comets, of none"
    u=np.unique(C); cm={c:A[C==c].mean() for c in u}; L=[]
    for c in u: x=A[C==c]; o=np.mean([cm[k] for k in u if k!=c]); L.append((abs(np.diff(x)).mean(),abs(x[1:]-o).mean(),abs(x[1:]).mean()))
    return np.array(L)
def users(C,A,rng):
    M=misses(C,A); i=rng.integers(len(M),size=(10000,len(M))); R=M[i].mean(1); f=lambda x:'%.2f to %.2f'%tuple(np.quantile(x,[.025,.975]))
    for j,w in enumerate(('last visit','mean of the other comets','none (zero)')): print('  miss with %-26s %.2f (%s)'%(w,M[:,j].mean(),f(R[:,j])))
    for j,w in ((1,'others'),(2,'none')): print('  last visit minus %-6s %+.2f (%s); last visit better in %d of %d comets'%(w,(M[:,0]-M[:,j]).mean(),f(R[:,0]-R[:,j]),(M[:,0]<M[:,j]).sum(),len(M)))
# ---------- planted worlds
def noise(l,n): e=np.clip(.6*np.sqrt(3/np.minimum(l,60)),.15,.75); return np.where(n==1,e,e/2)
def lab():
    w=dict(np.load(D+'/critic/season40.npz')); k=w['C']!=11; return w['C'][k],w['X'][k],noise(w['least'],w['ns'])[k]
def world(S,rng,h=0.,scale=1.,lean=0.,one=False,c=None):
    P=np.load(D+'/critic/pool.npz')['s']; C,X,E=S; u,g=np.unique(C,return_inverse=True); n=len(C); sg=lambda k:rng.choice(P,k)*rng.choice([-1,1],k)
    A=np.sqrt(h)*sg(len(u))[g]+np.sqrt(1-h)*sg(n)
    if one: A=sg(n); j=rng.choice(np.nonzero(np.bincount(g)>=3)[0]); A[g==j]=rng.choice([-1,1])*4+rng.normal(size=(g==j).sum())*.5
    A=A*scale+lean+(X@np.asarray(c) if c is not None else 0); return A+rng.normal(size=n)*E
TRUE={'no habit':dict(h=0),'H .5':dict(h=.5),'H .7':dict(h=.7),'no habit, common lean 2':dict(h=0,lean=2.),'season only, 3 x likely, small arrows':dict(h=0,scale=.4,c=3*LIK),'one comet carries all':dict(h=0,one=True)}
def job(a):
    t,seed,m=a; rng=np.random.default_rng(seed); S=lab(); r=[]
    for _ in range(m): A=world(S,rng,**TRUE[t]); q=judge(S[0],S[1],A,FRESH,rng,400); r.append((q['H'],q['coin'],q['word'],*misses(S[0],A).mean(0)))
    return t,r
def chain(a):
    "whole way: planted arrows become single estimates on the real days, methods and observers of the 23 comets; no brightness is read"
    h,seed,m=a; rng=np.random.default_rng(seed); P=np.minimum(np.load(D+'/critic/pool.npz')['s'],3.5); r=[]
    raw={n:np.load(f'{D}/obs/{n}.npz')['a'][:,:5] for n in FRESH+APART}
    for _ in range(m):
        true={}
        def get(n):
            a=raw[n]; i=num.index(n); y=5*np.log10(np.interp(a[:,0],z['t'],z['d'][:,i]))+10*np.log10(np.interp(a[:,0],z['t'],z['r'][:,i]))+10
            own=rng.choice(P)*rng.choice([-1,1]); u,o=np.unique(a[:,2],return_inverse=True); y=y+rng.normal(size=len(u))[o]*.48+rng.normal(size=len(a))*.3
            for T,_ in passages(n):
                A=np.sqrt(h)*own+np.sqrt(1-h)*rng.choice(P)*rng.choice([-1,1]); true[n,T]=A; k=abs(a[:,0]-T)<=180; y[k]-=A*(a[k,0]-T)/100
            return np.column_stack([a,np.zeros(len(a)),y])
        V=table(FRESH+APART,get); C,A=CA(V); t=np.array([true[v[0],v[1]] for v in V]); r.append((H(C,A),H(C,t),coin(C,A,rng,400),np.median(abs(A-t)),np.corrcoef(A,t)[0,1],len(set(C)),len(C)))
    return h,r
def worlds():
    S=lab(); print('list: comets',len(set(S[0])),'visits',len(S[0])); W_=['keeps','no strong habit','rests on one comet','may be the season','rests on the comets in print','cannot tell']
    with Pool(4) as p:
        R={}
        for t,r in p.map(job,[(t,[63,i,j],100) for i,t in enumerate(TRUE) for j in range(4)],1): R.setdefault(t,[]).extend(r)
        print('arrows planted, 400 worlds each: middle H (5 to 95), coin under 1 in 20, then words in percent:',', '.join(W_))
        for t,r in R.items(): h=np.array([x[0] for x in r]); print('  %-38s %.2f (%.2f to %.2f)  %3.0f  |'%(t,np.median(h),*np.quantile(h,[.05,.95]),100*np.mean([x[1]<.05 for x in r])),' '.join('%3.0f'%(100*np.mean([x[2]==w for x in r])) for w in W_),'| misses last, others, none: %.2f %.2f %.2f'%tuple(np.mean([x[3:] for x in r],0)))
        R={}
        for h,r in p.map(chain,[(h,[64,i,j],10) for i,h in enumerate((0.,.5,.7,1.)) for j in range(4)],1): R.setdefault(h,[]).extend(r)
        print('single estimates planted, whole way, 40 worlds each: planted; middle H; middle H of the true arrows of the same worlds; coin under 1 in 20; middle miss of an arrow; correlation with the truth; comets, visits')
        for h,r in R.items(): r=np.array(r); print('  %.1f; %.2f; %.2f; %3.0f; %.2f; %.2f; %d, %d'%(h,np.median(r[:,0]),np.median(r[:,1]),100*np.mean(r[:,2]<.05),*np.median(r[:,3:],0)))
# ---------- checks and looks
def same(V):
    out=[]
    for n in sorted({v[0] for v in V}):
        L=[]
        for k in (0,1): q=[(v[0],v[1],m,v[3]) for v in V if v[0]==n for m in v[3] if m['k']==k]; L.append((len(q),sum(len(x[2]['S']) for x in q),-k,q))
        b=max(L,key=lambda x:x[:3])
        if b[0]>=2: out+=b[3]
    return out
def common(V):
    "pairs of visits, only shells both have; common middle of the main table"
    C,A=CA(V); m=parts(C,A)[4]; N=De=0; c=0
    for n in set(C):
        v=[x[2]['S'] for x in V if x[0]==n]; p=[]
        for i in range(len(v)):
            for j in range(i):
                s=set(v[i])&set(v[j])
                if s: a,b=[np.clip(a50({t:v[q][t] for t in s})-m,-CAP,CAP) for q in (i,j)]; p.append((a*b,(a*a+b*b)/2))
        if p: q=np.mean(p,0); N+=q[0]; De+=q[1]; c+=1
    return N/De,c
def gaps(C,A):
    u,Z,k,x,m=parts(C,A); r=[]
    for n in u:
        y=x[C==n]; K=len(y); p=[(i-j,y[i]*y[j]) for i in range(K) for j in range(i)]; r.append((np.mean([b for g,b in p if g==1]),np.mean([b for g,b in p if g>1]) if K>2 else np.nan,(y**2).mean()))
    r=np.array(r); q=r[:,1]==r[:,1]; return r[:,0].sum()/r[:,2].sum(),r[q,0].sum()/r[q,2].sum(),r[q,1].sum()/r[q,2].sum(),q.sum()
def report(V,L,get,days,rng,test):
    C,A=CA(V); print('comets',len(set(C)),'visits',len(C),'| visits by comet',{int(n):int((C==n).sum()) for n in sorted(set(C))}); print('visits by eye',sum(v[2]['k']==0 for v in V),'by camera',sum(v[2]['k']==1 for v in V),'| visits with one shell only',sum(len(v[2]['S'])==1 for v in V))
    X=np.array([a50(v[2]['X']) for v in V]); q=judge(C,X,A,FRESH if test else L,rng)
    if not test: q.pop('word')
    for k,x in q.items(): print('  %-9s'%k,x if isinstance(x,(str,int)) else '%.4f'%x if k=='coin' else '%.2f'%x)
    print('  season: one thing alone, lowest %.2f; all together, lowest %.2f | the other sense of the table, all together: %.2f'%(*season(C,X,A),season(C,-X,A)[1]))
    print('numbers for users (magnitudes, range by drawing comets)'); users(C,A,rng)
    print('middle size of an arrow %.2f; share of the squared arrows cut by the cap: visits %d'%(np.median(abs(A)),(abs(A-parts(C,A)[4])>CAP).sum()))
    if not test: return
    print('CHECKS'); c,a=CA(same(V)); print('  same method only: H %.2f, comets %d, visits %d'%(H(c,a),len(set(c)),len(c))); print('  shells common to both visits: H %.2f, comets %d'%common(V)); print('  no cap: H %.2f'%H(C,A,None))
    for s in (1.,-1.,3.,-3.): c,a=CA(table(L,get,days,s)); k=np.isin(c,FRESH); print('  days %+d: H %.2f, fresh alone %.2f, comets %d, visits %d'%(s,H(c,a),H(c[k],a[k]),len(set(c)),len(c)))
    if days: c,a=CA(table(L,get)); print('  days of our own sum: H %.2f, comets %d, visits %d'%(H(c,a),len(set(c)),len(c)))
    k=np.isin(C,APART); print('  the comets named apart, alone: H %.2f, comets %d'%(H(C[k],A[k]),len(set(C[k]))))
    print('LOOKS'); u,Z,n,x,m=parts(C,A); cm=Z.T@A/n; print('  common lean: middle of the comet means %+.2f; comets brighter after %d of %d; visits brighter after %d of %d'%(m,(cm>0).sum(),len(cm),(A>0).sum(),len(A)))
    print('  H next visit, all %.2f; comets with three or more visits: next %.2f, later %.2f, comets %d'%gaps(C,A)); k=np.isin(C,BOTHSIDES); print('  seen from both sides: H %.2f, with the common middle of all %.2f, comets %d'%(H(C[k],A[k]),(lambda h,n,d:n[np.isin(u,BOTHSIDES)].sum()/d[np.isin(u,BOTHSIDES)].sum())(*H(C,A,per=True)),len(set(C[k]))))
    np.savez(D+'/result_by_visit.npz',C=C,T=np.array([v[1] for v in V]),A=A,X=X,kind=np.array([v[2]['k'] for v in V]),shells=np.array([len(v[2]['S']) for v in V]))
if __name__=='__main__':
    what=sys.argv[2]; rng=np.random.default_rng(6363)
    if what=='worlds': worlds()
    if what=='practice':
        get=lambda n:np.load(f'{D}/obs/{n}.npz')['a']; V=table(PRACTICE,get,season=True); report(V,PRACTICE,get,None,rng,False)
    if what=='test':
        f=D+'/returns.json'; days=json.load(open(f)) if os.path.exists(f) else None; L=FRESH+APART
        def get(n): p=f'{D}/obs_test/{n}.npz'; return np.load(p)['a'] if os.path.exists(p) else None
        V=table(L,get,days,season=True); nf=len({v[0] for v in V if v[0] in FRESH}); print('fresh comets with two usable visits:',nf,'| missing',[n for n in L if n not in {v[0] for v in V}])
        if nf<15: print('WORTHLESS: fewer than 15'); sys.exit()
        if len(sys.argv)>3 and sys.argv[3]=='count': sys.exit()
        report(V,L,get,days,rng,True)
