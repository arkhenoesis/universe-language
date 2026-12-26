"""Attack on the conclusion, step 5 (a look, found after the result): does a star keep its own arrow from the first half of its record to the second? With controls that must give zero.
usage: concl_half.py DIR ../worker/stars.txt"""
import sys,os,io,contextlib
import numpy as np
from scipy import stats
H=os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()): exec(open(os.path.join(H,'concl.py')).read().split("print('\\n2 PLANTED")[0])
TWO=('J1646-6831','J1741-0840')
def halves(t,g,fn):
    a=[];b=[]
    for n in g:
        x=fn(n)
        if x is None or len(x)<8: continue
        u,v=np.array_split(x,2); s=x.std(ddof=1)/x.size**.5; a.append(u.mean()/s); b.append(v.mean()/s)        # each half over the star's own error
    a=np.array(a);b=np.array(b); c=stats.spearmanr(a,b); k=int((a*b>0).sum()); print(f'{t:62s} {a.size} stars, rank correlation {c.statistic:+.2f} (p {c.pvalue:.2g}); same sign {k} (p {stats.binomtest(k,a.size).pvalue:.2g})')
def fake(n,g):                     # made-up borders far from silences: two full pulses on each side of a gap of one pulse, no silent pulse within 3
    e=Z[n]['e']; ok=np.nan_to_num(e,nan=-9)>=L; P=[i for i in range(3,e.size-4) if ok[i-3:i+4].all()]; m=len(sil(e)); 
    if len(P)<m: return None
    return d(e,[(i,i+1) for i in sorted(g.choice(P,m,replace=False))])
for nm,G in(('truly silent',list(T)),('weak',[n for n in U if n not in T]),('all usable',list(U))):
    A=lambda n,k='e':d(Z[n][k],sil(Z[n]['e'])); G2=[n for n in G if n not in TWO]; print(nm)
    halves('  A at silences',G,A); halves('  without the two odd stars',G2,A)
    if nm!='weak': 
        for k in('e2','e10','e20'): halves(f'  window {k}, its own silences, without the two',G2,lambda n:d(Z[n][k],sil(Z[n][k])))
        halves('  odd against even silences, without the two',G2,lambda n:(lambda x:np.r_[x[::2],x[1::2]])(A(n)))
        halves('  only silences 2 apart from each other used, without the two',G2,lambda n:A(n)[::2])
    halves('  CONTROL quiet part',G,lambda n:A(n,'q')); r=[]
    for s in range(20):
        g=np.random.default_rng(s); a=[];b=[]
        for n in G:
            x=fake(n,g)
            if x is None or len(x)<8: continue
            u,v=np.array_split(x,2);a.append(u.mean());b.append(v.mean())
        r.append(stats.spearmanr(a,b).statistic)
    print(f'  CONTROL made-up borders inside bursts, 20 rounds, {len(a)} stars: rank correlation mean {np.mean(r):+.2f}, from {min(r):+.2f} to {max(r):+.2f}')
def cut(p,y,m=50000):
    g=np.random.default_rng(1);F=(np.cumsum(p)-p/2)[g.integers(0,p.size,m)];y=y[np.isfinite(y)];y=y[y>=L];a,b,c,e=(y[g.integers(0,y.size,m)] for _ in range(4)); return (np.where(c*(1-F)>=L,c*(1-F),e).mean()-np.where(a*F>=L,a*F,b).mean())/2
c=np.array([cut(Z[n]['p'],Z[n]['e']) for n in U]);print('A against cut number, all usable: rank %.2f p %.2f; cut number from %.3f to %.3f'%(*stats.spearmanr(list(U.values()),c),c.min(),c.max()))

print('\nodd against even BURSTS of 3 or more (start minus end inside one burst: no pulse is used twice), without the two')
def bd(e): return np.array([e[i:i+2].mean()-e[j-2:j].mean() for i,j in runs(np.nan_to_num(e,nan=-9)>=L) if j-i>=3 and i>0 and j<e.size])
for nm,G in(('truly silent',list(T)),('all usable',list(U))):
    G=[n for n in G if n not in TWO]; halves('  odd, even: '+nm,G,lambda n:(lambda x:np.r_[x[::2],x[1::2]])(bd(Z[n]['e']))); halves('  first half, second half: '+nm,G,lambda n:bd(Z[n]['e']))
    r=[]
    for s in range(300):
        g=np.random.default_rng(s);a=[];b=[]
        for n in G:
            x=bd(Z[n]['e'])
            if x.size<8: continue
            x=x*(g.integers(0,2,x.size)*2-1);a.append(x[::2].mean()/x.std());b.append(x[1::2].mean()/x.std())
        r.append(stats.spearmanr(a,b).statistic)
    print('     bursts turned by coins, 300 rounds: mean %+.2f, 99 percent of them under %+.2f'%(np.mean(r),np.quantile(r,.99)))
