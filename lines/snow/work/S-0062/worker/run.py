"""S-0062, the locked rule, in one program. Written before any test star was loaded.
usage: run.py self                          made-up stars: does a planted arrow come back with its sign?
       run.py practice DIR                  records turned by a coin that is not stored; NO arrow is printed
       run.py known FILE                    the known star
       run.py test DIR LOADLOG MENU TABLE   once, after LOADLOG says 'end'; writes one line per truly silent star to TABLE
Reading, cut number and dips follow the critic's energies.py and extra.py."""
import sys,os,glob,json
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy as np
from scipy import stats
LEVEL,SIDE,MAXNOISE,MINSIL,INSIDE=.2,2,.16,8,.05

# ---------- reading
def window(prof,frac=.05):
    n=prof.size; s=max(1,n//100); c=np.fft.rfft(prof); f=np.arange(c.size)
    sm=np.fft.irfft(c*np.exp(-2*(np.pi*f*s/2/n)**2),n)
    cs=np.cumsum(np.r_[sm,sm]); q=n//4; a=int(np.argmin([cs[i+q]-cs[i] for i in range(n)]))+1
    off=np.arange(a,a+q)%n; sm=sm-sm[off].mean(); pk=int(np.argmax(sm)); lim=max(frac*sm[pk],3*np.std(prof[off])/np.sqrt(s)); l=r=0
    while l<n//4 and sm[(pk-l-1)%n]>lim: l+=1
    while r<n//4 and sm[(pk+r+1)%n]>lim: r+=1
    return np.arange(pk-l,pk+r+1)%n,off
def energies(d):
    d=d.astype(float); bad=~np.isfinite(d).all(1); d[bad]=0; bad|=d.std(1)==0; d[bad]=0
    prof=d[~bad].mean(0); on,off=window(prof); w=on.size; b=d[:,off].mean(1); e=d[:,on].mean(1)-b
    h=min(w,off.size//2); quiet=d[:,off[:h]].mean(1)-d[:,off[-h:]].mean(1); m=e[~bad].mean(); e[bad]=np.nan
    s=1.4826*np.median(np.abs(quiet[~bad]-np.median(quiet[~bad])))/np.sqrt(2)*np.sqrt(h/w)*np.sqrt(1+w/off.size)/abs(m)
    p=np.clip(prof[on]-prof[off].mean(),0,None)
    return dict(e=e/m,q=quiet/m,s=s,w=w/prof.size,p=p/p.sum(),bad=int(bad.sum()))
def read(f): return energies(np.load(f,allow_pickle=False)['dat'][:,0])          # first of the four: total light

# ---------- silences, dips, arrow
def runs(x): k=np.flatnonzero(np.diff(np.r_[0,x.astype(int),0])); return list(zip(k[::2],k[1::2]))
def silences(e,side=SIDE):
    ok=np.nan_to_num(e,nan=-9)>=LEVEL                      # real and not silent
    return [(i,j) for i,j in runs(np.nan_to_num(e,nan=9)<LEVEL) if i>=side and j+side<=e.size and ok[i-side:i].all() and ok[j:j+side].all()]
def dips(e):
    x=np.nan_to_num(e,nan=-9)
    return [(i,j) for i,j in runs(x<.7) if i>=5 and j+5<=e.size and x[i:j].min()>=.3 and (x[i-2:i]>=.7).all() and (x[j:j+2]>=.7).all() and (x[i-5:i]>=LEVEL).all() and (x[j:j+5]>=LEVEL).all()]
def arrow(e,r,skip=0): return np.array([e[j+skip:j+skip+2].mean()-e[i-skip-2:i-skip].mean() for i,j in r])   # after minus before
def cutnumber(p,y,m=100000,L=LEVEL):
    g=np.random.default_rng(1); F=np.cumsum(p)-p/2; F=F[g.integers(0,F.size,m)]; y=y[np.isfinite(y)]; y=y[y>=L]; a,b,c,d=(y[g.integers(0,y.size,m)] for _ in range(4))
    return (np.where(c*(1-F)>=L,c*(1-F),d).mean()-np.where(a*F>=L,a*F,b).mean())/2
def star(z):
    e,s=z['e'],z['s']; r=silences(e); o=dict(noise=s,n=len(r),bad=z['bad'],pulses=e.size,share=float(np.nanmean(e<LEVEL)),usable=False,silent=False)
    if not r: return o
    x=np.concatenate([e[i:j] for i,j in r]).mean(); o['inside_raw']=x; o['inside']=x+s*stats.norm.pdf(LEVEL/s)/stats.norm.cdf(LEVEL/s)
    o['usable']=bool(s<MAXNOISE and len(r)>=MINSIL); o['silent']=bool(o['usable'] and abs(o['inside'])<=INSIDE); o['length']=float(np.mean([j-i for i,j in r]))
    d=arrow(e,r); o['A']=d.mean(); o['quiet']=arrow(z['q'],r).mean()
    if len(r)>2: o['err']=d.std(ddof=1)/np.sqrt(d.size); o['p']=2*stats.t.sf(abs(o['A']/o['err']),d.size-1)
    o['C']=cutnumber(z['p'],e); D=dips(e); o['ndip']=len(D); o['Q']=arrow(e,D).mean() if len(D)>=5 else np.nan
    r3,r4=silences(e,3),silences(e,4); o['skip']=arrow(e,r3,1).mean() if len(r3)>=MINSIL else np.nan; o['long4']=arrow(e,r4).mean() if len(r4)>=MINSIL else np.nan
    ln=np.array([j-i for i,j in r])
    for nm,k in (('one',ln==1),('three',ln>=3)): o[nm]=d[k].mean() if k.sum()>=5 else np.nan
    return o

# ---------- over the stars
def iv(x,q=.99):
    x=np.asarray(x,float); x=x[np.isfinite(x)]
    if x.size<2: return np.nan,-9.,9.,x.size
    h=stats.t.ppf(.5+q/2,x.size-1)*x.std(ddof=1)/np.sqrt(x.size); return x.mean(),x.mean()-h,x.mean()+h,x.size
def show(t,x,q=.99): m,a,b,n=iv(x,q); print(f'{t}: {m:+.3f} ({100*q:.0f} percent: {a:+.3f} to {b:+.3f}), {n} stars')
def word(T):
    g=lambda k:np.array([t[k] for t in T],float); A,Qv,C,U,P=(g(k) for k in('A','Q','C','quiet','p')); n=A.size
    if n>1:
        _,a,b,_=iv(U)
        if a>0 or b<0: return 'WORTHLESS (arrow in the quiet part)'
    if n<15: return 'TOO FEW'
    own=stats.binom.sf((P<.01).sum()-1,n,.01)<.01; _,lo,hi,_=iv(A)
    if lo>0 or hi<0:
        f=1 if lo>0 else -1; nm='FADE AND BANG' if f>0 else 'REVERSE'; back='' if f>0 else ' (reverse)'
        if iv(f*(A-C))[1]<=0: return 'ARROW, CUT PULSE NOT EXCLUDED'+back
        k=np.isfinite(Qv)
        if k.sum()<8: return 'ARROW, DIPS OPEN'+back
        if iv(f*Qv,.95)[1]>0: return 'ARROW AT EVERY DIP'+back
        if iv(f*(A-Qv),.95)[1]>0: return nm+(' in most stars' if (f*A>0).mean()>=.6 else ', not in most stars')
        return 'ARROW, DIPS OPEN'+back
    if lo>-.1 and hi<.1: return 'NO COMMON ARROW OF 0.1 OR MORE'+(' and EACH STAR ITS OWN' if own else '')
    return 'EACH STAR ITS OWN (common direction open)' if own else 'CANNOT TELL'

# ---------- the four uses
def fake(a,g,N=1030):
    q=np.zeros(N,bool); i=0
    while i<N: k=int(g.exponential(12))+1; q[i:i+k]=1; i+=k+int(g.exponential(3))+1
    e=np.exp(.3*g.standard_normal(N))*q; L=silences(np.where(q,1.,0.))
    for i,j in L: e[j:j+2]*=1+a/2; e[i-2:i]*=1-a/2
    x=(np.arange(1024)-500)/12; return e[:,None]*np.exp(-x*x/2)+g.normal(0,.35,(N,1024))
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='self':
        g=np.random.default_rng(3)
        for a in(.4,0,-.4):
            T=[star(energies(fake(a,g))) for _ in range(20)]; T=[t for t in T if t['silent']]; print('planted',a,'| silent',len(T),'of 20 | mean A %.3f, quiet %.3f, noise %.3f, inside %.3f'%tuple(np.mean([t[k] for t in T]) for k in('A','quiet','noise','inside')),'|',word(T))
    if mode=='practice':
        print('star | noise | silences | energy inside, raw | noise taken out | error of A | dips | cut number'); S=[]
        for f in sorted(glob.glob(sys.argv[2]+'/*.npz')):
            z=read(f)
            if os.urandom(1)[0]&1: z['e']=z['e'][::-1]; z['q']=z['q'][::-1]
            t=star(z); S.append(t); v=lambda k:'%.3f'%t[k] if k in t else '-'
            print(os.path.basename(f)[:-4],v('noise'),t['n'],v('inside_raw'),v('inside'),v('err'),t.get('ndip','-'),v('C'),'missing %d'%t['bad'],'TRULY SILENT' if t['silent'] else 'usable' if t['usable'] else '',sep=' | ')
        print('stars',len(S),'; usable at noise under 0.1:',sum(t['noise']<.1 and t['n']>=8 for t in S),'; usable at noise under 0.16:',sum(t['usable'] for t in S),'; truly silent:',sum(t['silent'] for t in S))
    if mode=='known':
        t=star(read(sys.argv[2])); print({k:(round(float(v),4) if isinstance(v,(float,np.floating)) else v) for k,v in t.items()})
        if 'err' in t: x=t['A']/t['err']; print('A %.3f, error %.3f, A over error %.1f'%(t['A'],t['err'],x),'STOP: below 0 by 2 errors' if x<=-2 else 'clearly above 0' if x>=2 else 'unclear')
    if mode=='test':
        log=open(sys.argv[3]).read().splitlines(); assert log[-1].startswith('end'),'loading not finished'
        per={p['name']:float(p['info'].get('period') or 0) for p in json.load(open(sys.argv[4]))['pulsars']}; S=[]
        for l in log:
            c=l.split()
            if len(c)<2 or c[1]!='ok': continue
            try: t=star(read(os.path.join(sys.argv[2],c[0]+'.npz')))
            except Exception as x: print('cannot be read:',c[0],type(x).__name__,x); continue
            t['name']=c[0]; t['period']=per[c[0]]; S.append(t)
        T=[t for t in S if t['silent']]; U=[t for t in S if t['usable']]; g=lambda k,V=T:np.array([t.get(k,np.nan) for t in V],float)
        print('stars read',len(S),'| noise under 0.16:',sum(t['noise']<MAXNOISE for t in S),'| usable',len(U),'| truly silent',len(T))
        with open(sys.argv[5],'w') as h:
            print('name silences noise A error',file=h)
            for t in T: print(t['name'],t['n'],'%.3f %+.3f %.3f'%(t['noise'],t['A'],t['err']),file=h)
        show('quiet part',g('quiet')); show('M',g('A')); print('WORD:',word(T)); A=g('A')
        print('stars above 0: %d of %d; spread of A %.3f; median error of one star %.3f'%((A>0).sum(),A.size,A.std(ddof=1),np.median(g('err'))))
        show('cut number C',g('C')); show('A minus C',A-g('C')); show('dips Q',g('Q'),.95); show('A minus Q',A-g('Q'),.95)
        P=g('p'); k=int((P<.01).sum()); print('own arrows, p under 0.01: %d of %d (up %d, down %d); chance of so many: %.2g'%(k,P.size,((P<.01)&(A>0)).sum(),((P<.01)&(A<0)).sum(),stats.binom.sf(k-1,P.size,.01)))
        print('\nLOOKS'); show('next pulse skipped',g('skip')); show('bursts of 4 or more on both sides',g('long4')); w=stats.wilcoxon(A); print('ranks (signed ranks over stars): p %.3g, median A %+.3f'%(w.pvalue,np.median(A)))
        show('all usable stars',g('A',U)); show('usable, not truly silent',[t['A'] for t in U if not t['silent']])
        show('silences of 1 pulse',g('one')); show('silences of 3 pulses or more',g('three'))
        for k in('period','share','length','noise'): c=stats.spearmanr(g(k),A); print(f'A against {k}: rank correlation {c.statistic:+.2f}, p {c.pvalue:.2g}')
