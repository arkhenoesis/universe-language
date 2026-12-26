"""S-0053: the locked analysis on OMNI. Finders, cuts, first forecast, BACK and AHEAD are imported from the critic's programs.
python3 run.py prove              two invented worlds: this program against the critic's second.py
python3 run.py practice           1997, 2002, 2009: counts of events and gaps ONLY
python3 run.py test OUT.npz       1998 to 2020 without 2002 and 2009
OMNI_DIR = folder of the data (outside the repository). STEP = nT for both finders: 100 in the first plan (practice.txt), 80 by plan_change.md.
BRIDGE=1 (default): single missing steps of the supply are bridged; BRIDGE=0: not."""
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,os.path.join(HERE,'..','critic')]
import numpy as np, worlds as W, second as Z, omni as O
from multiprocessing import Pool
w=W.w; R=Z.R; BRIDGE=os.environ.get('BRIDGE','1')=='1'; STEP=float(os.environ.get('STEP',80));  PRACTICE=(1997,2002,2009); TEST=tuple(y for y in range(1998,2021) if y not in (2002,2009))
FIND={'A':lambda b:W.ruleA(b,STEP),'B':lambda b:W.ruleB(b,STEP)}
def triples(bad,ev,W2):
    """neighbours a, m, z of the first forecast: (all, those with waits of allowed length, those without a gap)"""
    h=np.r_[0,np.cumsum(bad)]; t=np.array([e[0] for e in ev]); a,m,z=t[:-2],t[1:-1],t[2:]
    ok=(m-a>12+W2+3)&(z-m>12+W2+3)&(m-a<144)&(z-m<144); return a,m,z,ok,ok&(h[z]-h[a]==0)
def number(c,a,m,z,s,W2):
    C=[R(c[m]-c[m-12]),R(c[m+W2]-c[m])]; B=R(c[m-12]-c[a+W2]); A=R(c[z-12]-c[m+W2]); return w.pr(R(s),B,C+[A]),w.pr(R(s),A,C+[B])
def first(Q,bad,ev,days=(10,30),boot=400,seed=1):
    """numbers before/after for both cuts, their sum, and errors: whole groups of days drawn again with replacement"""
    c=np.r_[0,np.cumsum(Q*W.DT)]; S=np.array([e[1] for e in ev])[1:-1]; P=[]; f=[]
    for W2 in (12,24):
        a,m,z,_,ok=triples(bad,ev,W2); P.append((a[ok],m[ok],z[ok],S[ok],W2)); f+=number(c,*P[-1])
    tot=lambda f:f[1]-f[0]+f[3]-f[2]; err=[]; r=np.random.default_rng(seed)
    for D in days:
        G=[p[1]//(288*D) for p in P]; u=np.unique(np.concatenate(G)); I=[{g:np.where(q==g)[0] for g in u} for q in G]; x=[]
        for _ in range(boot):
            pick=r.choice(u,len(u)); ff=[]
            for p,ix in zip(P,I):
                j=np.concatenate([ix[g] for g in pick]); ff+=number(c,*(v[j] for v in p[:4]),p[4])
            x.append([*ff,tot(ff)])
        err.append(np.std(x,0,ddof=1))
    return [len(p[1]) for p in P],f,tot(f),err
def counts(bad,ev,yr,years):
    """for each year: events, inner events with waits of allowed length (cut 2 h), lost to gaps, used; the same for cut 1 h"""
    t=np.array([e[0] for e in ev]); T=[]
    for y in years:
        row=[int((yr[t]==y).sum())]
        for W2 in (12,24): _,m,_,ok,use=triples(bad,ev,W2); k=yr[m]==y; row+=[int((ok&k).sum()),int((ok&~use&k).sum()),int((use&k).sum())]
        T.append(row)
    return np.array(T)
def table(T,years,name):
    print(f'finder {name}: year | events | cut 1 h: waits of allowed length, lost to gaps, used | cut 2 h: the same')
    for y,r in zip(years,T): print(f'  {y} | {r[0]:5d} | {r[1]:5d} {r[2]:5d} {r[3]:5d} | {r[4]:5d} {r[5]:5d} {r[6]:5d}')
    s=T.sum(0); print(f'  sum  | {s[0]:5d} | {s[1]:5d} {s[2]:5d} {s[3]:5d} | {s[4]:5d} {s[5]:5d} {s[6]:5d} ; events a year {s[0]/len(years):.0f}',flush=True)
def gaps(gq,gb,yr,years):
    for y in years: k=yr==y; print(f'  {y}: 5-minute steps {k.sum()}, supply missing {100*gq[k].mean():.1f} %, AL missing {100*gb[k].mean():.2f} %')
def core(Q,bad,b,ev):
    """exactly the list of one() in second.py, for one finder"""
    N,f=Z.first(Q,bad,ev); return [N,*f,*Z.reset(Q,bad,ev,b),*Z.ahead(Q,bad,ev,b),*Z.rest(Q,bad,ev,b)]
def job(a):
    """one set of years (everything else a gap), one finder"""
    name,F,Q,bad,b=a; ev=FIND[F](b); n,f,s,err=first(Q,bad,ev); x=core(Q,bad,b,ev)
    assert n[1]==x[0] and np.allclose(f,x[1:5],atol=1e-12); return name,F,n,f,s,err,x
def show(r):
    name,F,n,f,s,err,x=r; e=err[0]
    print(f'{name}, finder {F}: pairs {n[0]} (cut 1 h), {n[1]} (cut 2 h)')
    print(f'   cut 1 h before {f[0]:+.3f} ({e[0]:.3f}) after {f[1]:+.3f} ({e[1]:.3f}); cut 2 h before {f[2]:+.3f} ({e[2]:.3f}) after {f[3]:+.3f} ({e[3]:.3f})')
    print(f'   SUM {s:+.3f}, error {err[0][4]:.3f} (10 days), {err[1][4]:.3f} (30 days) -> {"ceiling" if s>.24 else "floor" if s<-.24 else "between"}')
    I,ei,Ou,eo,D,ed=x[5:11]; print(f'   BACK after the last event {I:+.4f} ({ei:.4f}), before it {Ou:+.4f} ({eo:.4f}); difference {D/ed:+.1f} errors, ratio {Ou/I:+.2f} -> {"passed" if I>0 and D/ed>4 and Ou/I<.25 else "not passed"}')
    I,ei,Ou,eo,D,ed,p,wt=x[11:19]; print(f'   AHEAD inside the wait {I:+.4f} ({ei:.4f}), beyond {Ou:+.4f} ({eo:.4f}); difference {D/ed:+.1f} errors, ratio {Ou/I:+.2f}; link with power {p:+.3f}, with the wait {wt:+.3f} -> {"passed" if I>0 and D/ed>3 and Ou/I<.35 and p>.08 and p>.75*wt else "not passed"}',flush=True)
def verdict(a,b):
    f=[x[4] for x in (a,b)]; bk=all(x[6][5]>0 and x[6][9]/x[6][10]>4 and x[6][7]/x[6][5]<.25 for x in (a,b))
    y=b[6]; ah=y[11]>0 and y[15]/y[16]>3 and y[13]/y[11]<.35 and y[17]>.08 and y[17]>.75*y[18]
    if min(f)>.24: return 'ceiling, AHEAD '+('passed' if ah else 'not passed')
    if max(f)<-.24: return 'floor, BACK '+('passed' if bk else 'not passed')
    if max(f)>.24 and min(f)<-.24: return 'worthless: opposite names'
    return f'between: no steadier end seen (BACK {"passed" if bk else "not passed"}, AHEAD {"passed" if ah else "not passed"})'
if __name__=='__main__':
    mode=sys.argv[1]; print('step',STEP,'nT; single missing steps of the supply bridged:',BRIDGE) if mode!='prove' else None
    if mode=='prove':
        A0,B0=W.ruleA,W.ruleB; W.ruleA=lambda b,step=STEP:A0(b,step); W.ruleB=lambda b,depth=STEP:B0(b,depth)
        for k,seed in (('ceiling, printed model',4242),('floor, luck',4243)):
            d=W.make(k,seed,5); theirs=np.array(Z.one((k,seed,5))[2:]); mine=[]
            for F in 'AB': ev=FIND[F](d['b']); r=job((k,F,d['Q'],d['bad'],d['b'])); mine+=[len(ev)/5,*r[6]]
            print(f'{k}: {len(theirs)} numbers of second.py, largest difference {np.abs(theirs-np.array(mine)).max():.1e}')
    if mode=='practice':
        Q,b,bad,gq,gb,yr=O.span(1997,2009,PRACTICE,BRIDGE); gaps(gq,gb,yr,PRACTICE)
        for F in 'AB': ev=FIND[F](b); table(counts(bad,ev,yr,PRACTICE),PRACTICE,F)
    if mode=='test':
        Q,b,bad,gq,gb,yr=O.span(1998,2020,TEST,BRIDGE); gaps(gq,gb,yr,TEST); ys=np.array(TEST)
        level=np.array([b[(yr==y)&~gb].mean() for y in TEST]); o=np.argsort(level); quiet,active=ys[o[:10]],ys[o[-10:]]
        print('years by mean depth of AL, quiet to active:',*ys[o]); sets={'all':ys,'odd':ys[ys%2==1],'even':ys[ys%2==0],'quiet':quiet,'active':active}
        for F in 'AB': table(counts(bad,FIND[F](b),yr,TEST),TEST,F)
        jobs=[(n,F,Q,np.where(np.isin(yr,s),bad,1.),b) for n,s in sets.items() for F in 'AB']
        with Pool(3) as p: res=p.map(job,jobs,chunksize=1)
        for r in res: show(r)
        for i in range(0,10,2): print('by the letter,',res[i][0],':',verdict(res[i],res[i+1]))
        np.savez(sys.argv[2],**{f'{r[0]}_{r[1]}':np.array([*r[2],r[4],*r[5][0],*r[5][1],*r[6]]) for r in res})
