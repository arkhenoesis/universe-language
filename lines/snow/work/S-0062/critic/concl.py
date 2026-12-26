"""Attack on the conclusion, step 2. Reads the small files of concl_read.py. usage: concl.py DIR ../worker/stars.txt
Parts: 1 the main number again; 2 planted arrows; 3 windows; 4 weak against silent stars, and the inside of the silences; 6 other measures. All splits made after the result: looks."""
import sys,os,glob
import numpy as np
from scipy import stats
N=stats.norm; L=.2
Z={os.path.basename(f)[:-4]:dict(np.load(f)) for f in sorted(glob.glob(sys.argv[1]+'/*.npz'))}
W=[l.split() for l in open(sys.argv[2]).read().splitlines()[1:]]; WA={r[0]:float(r[3]) for r in W}
def runs(x): k=np.flatnonzero(np.diff(np.r_[0,x.astype(int),0])); return list(zip(k[::2],k[1::2]))
def sil(e,k=2): ok=np.nan_to_num(e,nan=-9)>=L; return [(i,j) for i,j in runs(np.nan_to_num(e,nan=9)<L) if i>=k and j+k<=e.size and ok[i-k:i].all() and ok[j:j+k].all()]
def d(e,r,a=0,b=2): return np.array([e[j+a:j+b].mean()-e[i-b:i-a].mean() for i,j in r])
def inside(e,s,r): x=np.concatenate([e[i:j] for i,j in r]).mean(); return x+s*N.pdf(L/s)/N.cdf(L/s)
def kind(e,s):
    r=sil(e); u=s<.16 and len(r)>=8; return r,u,bool(u and abs(inside(e,s,r))<=.05)
def iv(x,q=.99): x=np.asarray(list(x),float);x=x[np.isfinite(x)];h=stats.t.ppf(.5+q/2,x.size-1)*x.std(ddof=1)/x.size**.5; return x.mean(),x.mean()-h,x.mean()+h,x.size
def show(t,x,q=.99): x=np.asarray(list(x),float);x=x[np.isfinite(x)];m,a,b,n=iv(x,q); print(f'{t:58s} {m:+.3f} ({a:+.3f} to {b:+.3f}) {n} stars, {(x>0).sum()} above 0, p {stats.ttest_1samp(x,0).pvalue:.3g}'); return m,a,b
def base(ek='e',sk='s'):
    T,U={}, {}
    for n,z in Z.items():
        r,u,t=kind(z[ek],float(z[sk]))
        if u: U[n]=d(z[ek],r).mean()
        if t: T[n]=U[n]
    return T,U
print('1 AGAIN'); T,U=base(); print('noise under .16:',sum(z['s']<.16 for z in Z.values()),'usable',len(U),'truly silent',len(T),'| same stars as worker:',set(T)==set(WA),'| largest difference of A %.4f'%max(abs(T[n]-WA[n]) for n in T if n in WA)); show('M',T.values())
print('\n2 PLANTED (borders found anew after planting; word: found = 99 percent interval above 0)')
def plant(f,only=None,part=1.):
    A=[];AU=[];lost=0; same=[]
    for k,(n,z) in enumerate(Z.items()):
        e=z['e'].copy(); s=float(z['s'])
        if only is None or n in only: f(e,z,runs(np.nan_to_num(z['e'],nan=9)<L))
        g=np.nanmean(e); r,u,t=kind(e/g,s/g)
        if u: AU.append(d(e/g,r).mean())
        if t: A.append(d(e/g,r).mean())
        if n in T: same.append(d(e/g,r).mean() if len(r) else np.nan); lost+=not t
    return A,AU,lost,same
def off(v):                       # v[k] = light lost by pulse k+1 before a silence
    def f(e,z,R):
        for i,j in R:
            for k,x in enumerate(v):
                if i-k-1<0 or not z['e'][i-k-1]>=L: break
                e[i-k-1]-=x
    return f
def on(v):
    def f(e,z,R):
        for i,j in R:
            for k,x in enumerate(v):
                if j+k>=e.size or not z['e'][j+k]>=L: break
                e[j+k]+=x
    return f
def times(v,part=''):             # pulse k+1 before a silence keeps the share v[k] of its light (in the early half of the window only, if part)
    def f(e,z,R):
        for i,j in R:
            for k,x in enumerate(v):
                if i-k-1<0 or not z['e'][i-k-1]>=L: break
                e[i-k-1]-=(1-x)*(z[part][i-k-1] if part else z['e'][i-k-1])
    return f
P=[('nothing',off([])),('last 2 lose 0.1',off([.1]*2)),('last 2 lose 0.2',off([.2]*2)),('first 2 gain 0.2',on([.2]*2)),('last 2 GAIN 0.2 (reverse)',off([-.2]*2)),('last 1 loses 0.2',off([.2])),('fade over 5: lose .20 .16 .12 .08 .04',off([.2,.16,.12,.08,.04])),('fade over 5: keep .2 .36 .52 .68 .84',times([.2,.36,.52,.68,.84])),('fade over 5 to nothing: keep 0 .2 .4 .6 .8',times([0,.2,.4,.6,.8])),
   ('print size: last 2 keep 1/2.8, whole pulse',times([1/2.8]*2)),('print size: last 2 keep 1/2.8, early half only',times([1/2.8]*2,'early')),('print size: last 5 keep 1/2.8, early half only',times([1/2.8]*5,'early'))]
for nm,f in P:
    A,AU,lost,same=plant(f); m,a,b,n=iv(A); mu,au,bu,nu=iv(AU); ms=np.nanmean(same); print(f'{nm:50s} M {m:+.3f} ({a:+.3f} to {b:+.3f}) {n} stars; {lost} of the 37 no longer "truly silent"; the 37 alone {ms:+.3f} | all usable {mu:+.3f} ({au:+.3f} to {bu:+.3f}) {nu} |','FOUND' if a>0 or b<0 else 'none' if a>-.1 and b<.1 else 'cannot tell')
g=np.random.default_rng(1); names=np.array(list(T))
for share in(.25,.5,.75):
    F=[];C=[]
    for _ in range(40): A=plant(times([1/2.8]*2,'early'),set(g.choice(list(Z),int(share*len(Z)),replace=False)))[0]; m,a,b,n=iv(A); F.append(a>0); C.append(m)
    print(f'print size (early half) in {share:.0%} of the stars, 40 draws: mean M {np.mean(C):+.3f}, found in {100*np.mean(F):.0f} percent')
raw={}
for n,z in Z.items():
    r,u,t=kind(z['raw'],float(z['raws']))
    if t: raw[n]=d(z['raw'],r).mean()
show('planted in the RAW records, last 2 lose 0.2',raw.values())
x=np.array(list(T.values())); se=x.std(ddof=1)/x.size**.5; c=stats.t.ppf(.995,x.size-1)
print('a true common arrow of .05 .07 .1 .12 .15 is called "clear" in percent:',[round(100*stats.nct.sf(c,x.size-1,v/se)) for v in(.05,.07,.1,.12,.15)])
print('\n3 WINDOW'); 
for ek,sk,t in(('e2','s2','border 2 percent'),('e','s','border 5 percent (lock)'),('e10','s10','border 10 percent'),('e20','s20','border 20 percent')):
    a,u=base(ek,sk); show(t+', truly silent',a.values()); show(t+', all usable',u.values()); print('     same stars as the lock:',len(set(a)&set(T)))
for lim in(.03,.05,.08,.12,.2,1):
    a=[U[n] for n in U if abs(inside(Z[n]['e'],float(Z[n]['s']),sil(Z[n]['e'])))<=lim]; show(f'light inside silences within {lim}',a)
print('\n4 WEAK STARS'); X=[n for n in U if n not in T]; show('usable, not truly silent',[U[n] for n in X]); show('the same, 95',[U[n] for n in X],.95); show('all usable, 95',U.values(),.95)
print('Welch test silent against weak p %.3f'%stats.ttest_ind(list(T.values()),[U[n] for n in X],equal_var=False).pvalue); I=[inside(Z[n]['e'],float(Z[n]['s']),sil(Z[n]['e'])) for n in U]; c=stats.spearmanr(I,list(U.values())); print('light inside against A: rank %.2f p %.3f'%c)
for nm,G in(('truly silent',list(T)),('weak',X)):
    show(f'inside silences of 3+: last silent minus first silent, {nm}',[np.mean([Z[n]['e'][j-1]-Z[n]['e'][i] for i,j in r]) if len(r:=[(i,j) for i,j in sil(Z[n]['e']) if j-i>=3])>=5 else np.nan for n in G])
    show(f'quiet part, {nm}',[d(Z[n]['q'],sil(Z[n]['e'])).mean() for n in G])
print('\n6 OTHER MEASURES (truly silent; then all usable)')
def ratio(e,r): a=np.mean([e[j:j+2].mean() for i,j in r]);b=np.mean([e[i-2:i].mean() for i,j in r]); return np.log(a/b)
def each(f,k=2):
    for nm,G in(('silent',list(T)),('usable',list(U))): yield nm,[f(Z[n],r) if len(r:=sil(Z[n]['e'],k))>=8 else np.nan for n in G]
M=[('one pulse',lambda z,r:d(z['e'],r,0,1).mean(),2),('second pulse only',lambda z,r:d(z['e'],r,1,2).mean(),2),('three pulses',lambda z,r:d(z['e'],r,0,3).mean(),3),('five pulses',lambda z,r:d(z['e'],r,0,5).mean(),5),('pulses 2 and 3',lambda z,r:d(z['e'],r,1,3).mean(),3),('pulses 3 to 5',lambda z,r:d(z['e'],r,2,5).mean(),5),('log of ratio after/before',lambda z,r:ratio(z['e'],r),2),('early half of the window',lambda z,r:d(z['early'],r).mean(),2),('late half of the window',lambda z,r:d(z['late'],r).mean(),2),('middle silence, not mean',lambda z,r:np.median(d(z['e'],r)),2),('share of silences with brighter after, minus half',lambda z,r:(d(z['e'],r)>0).mean()-.5,2)]
for nm,f,k in M:
    for g_,v in each(f,k): show(f'{nm}, {g_}',v)
A=np.array([U[n] for n in T]);E=np.array([d(Z[n]['e'],sil(Z[n]['e'])).std(ddof=1)/len(sil(Z[n]['e']))**.5 for n in T]); w=1/(E**2+.108**2); print('weighted mean (errors and spread) %+.3f +- %.3f'%((w*A).sum()/w.sum(),w.sum()**-.5)); print('stars whose own 99 percent range allows +0.2 or more: %d of %d; -0.2 or less: %d'%((A+2.6*E>=.2).sum(),A.size,(A-2.6*E<=-.2).sum()))
x=np.delete(A,[list(T).index(n) for n in('J1646-6831','J1741-0840')]); show('without the two odd stars',x)
