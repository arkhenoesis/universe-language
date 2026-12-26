"""Attack on the conclusion, step 4 (looks): how much of a planted loss comes back; do the stars keep their own arrow from one half of the record to the other;
is the test by whole bursts sound; how many stars could hide an arrow of the size in print; next pulse and cut pulse in all usable stars.
usage: concl_more.py DIR ../worker/stars.txt   (runs concl.py's functions, its prints hidden)"""
import sys,os,io,contextlib
import numpy as np
from scipy import stats
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'concl.py')).read().split("print('\\n2 PLANTED")[0])
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'concl.py')).read(); exec('def plant'+src.split('def plant')[1].split("P=[(")[0])
TWO=('J1646-6831','J1741-0840')
print('A PLANTED LOSS in the last 2 pulses / GAIN in the first 2: M, interval')
for v in(.05,.1,.12,.15,.2,.3):
    for nm,f in(('loss',off([v]*2)),('gain',on([v]*2))): m,a,b,n=iv(plant(f)[0]); print(f'  {nm} {v:.2f}: {m:+.3f} ({a:+.3f} to {b:+.3f}) {n}',end=' |')
    print()
def bur(e,k=3): return [(i,j) for i,j in runs(np.nan_to_num(e,nan=-9)>=L) if j-i>=k and i>0 and j<e.size]
def bd(e,k=3): return np.array([e[i:i+2].mean()-e[j-2:j].mean() for i,j in bur(e,k)])
def flip(x,n=20000,seed=3): g=np.random.default_rng(seed); s=(g.integers(0,2,(n,x.size))*2.-1)@x; return (1+(abs(s)>=abs(x.sum())-1e-9).sum())/(n+1)
print('\nBURSTS: start minus end of each burst of 3 or more'); G={'truly silent':list(T),'weak':[n for n in U if n not in T],'all usable':list(U)}
for nm,g in G.items(): show('burst start minus end, '+nm,[bd(Z[n]['e']).mean() for n in g])
for nm,g in G.items():
    for lab,h in(('',g),(' without the two',[n for n in g if n not in TWO])):
        for w,fn in(('silences',lambda n:d(Z[n]['e'],sil(Z[n]['e']))),('bursts',lambda n:bd(Z[n]['e']))):
            H=[np.array_split(fn(n),2) for n in h if fn(n).size>=8]; a=np.array([x[0].mean() for x in H]); b=np.array([x[1].mean() for x in H]); c=stats.spearmanr(a,b); print(f'  first half against second half of the record, {nm}{lab}, {w}: {a.size} stars, rank correlation {c.statistic:+.2f} p {c.pvalue:.3f}; same sign {(a*b>0).sum()}')
print('  neighbour bursts alike? mean lag-1 correlation of burst arrows: %+.3f +- %.3f'%((lambda v:(v.mean(),v.std(ddof=1)/v.size**.5))(np.array([np.corrcoef(x[:-1],x[1:])[0,1] for n in U if (x:=bd(Z[n]['e'])).size>=12]))))
for B in(1,2,4):
    P=[]
    for n in U:
        x=bd(Z[n]['e'])
        if x.size>=8*B: P.append((n,flip(np.array([c.sum() for c in np.array_split(x,x.size//B)])),x.mean()))
    s=[q for q in P if q[1]<.01]; print(f'  blocks of {B} burst(s) turned together: {len(P)} stars, p under .01: {len(s)} (chance {len(P)/100:.1f}), up {sum(q[2]>0 for q in s)}, down {sum(q[2]<0 for q in s)}; truly silent among them {sum(q[0] in T for q in s)}:',' '.join('%s%+.2f'%(q[0],q[2]) for q in s))
g=np.random.default_rng(11); C=[]
for _ in range(20):                # sound? turn whole records' bursts by coins: how many stars then pass
    C.append(sum(flip((x:=bd(Z[n]['e']))*(g.integers(0,2,x.size)*2-1),2000)<.01 for n in U if bd(Z[n]['e']).size>=8))
print('  after turning bursts by coins, stars under .01 in 20 rounds: mean %.2f, most %d'%(np.mean(C),max(C)))
print('\nHOW MANY COULD HIDE A PRINTED-SIZE ARROW (0.29, the planted early-half case)?')
for nm,g_ in G.items():
    A=np.array([U[n] for n in g_]);x=[d(Z[n]['e'],sil(Z[n]['e'])) for n in g_];E=np.array([v.std(ddof=1)/v.size**.5 for v in x]);t=np.array([stats.t.ppf(.975,v.size-1) for v in x]); print(f'  {nm}: A at +0.29 or more {(A>=.29).sum()}, own 95 percent range reaches +0.29: {(A+t*E>=.29).sum()} of {A.size}; clearly above 0 (95) {(A-t*E>0).sum()}, clearly below {(A+t*E<0).sum()}')
print('\nCUT PULSE, all usable (shape cut at a random place)')
def cut(p,y,m=50000):
    g=np.random.default_rng(1);F=(np.cumsum(p)-p/2)[g.integers(0,p.size,m)];y=y[np.isfinite(y)];y=y[y>=L];a,b,c,e=(y[g.integers(0,y.size,m)] for _ in range(4)); return np.where(c*(1-F)>=L,c*(1-F),e).mean()-np.where(a*F>=L,a*F,b).mean()
for nm,g_ in G.items(): c=np.array([cut(Z[n]['p'],Z[n]['e']) for n in g_]);o=np.array([d(Z[n]['e'],sil(Z[n]['e']),0,1).mean() for n in g_]);show('next pulse only, '+nm,o);show('   cut number for one pulse',c);show('   next pulse minus cut number',o-c)
