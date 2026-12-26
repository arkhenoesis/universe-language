"""Attack on the conclusion, step 3: stars with an arrow of their own, counted over ALL usable stars; then the two odd ones closely. usage: concl_odd.py DIR
Swap test: before and after swapped by a coin, silence by silence (p1), or whole bursts turned round by a coin, burst by burst (p2, needs no silence to stand alone); 200,000 draws."""
import sys,os,glob
import numpy as np
from scipy import stats
sys.argv=[sys.argv[0],sys.argv[1]]; N=stats.norm;L=.2
Z={os.path.basename(f)[:-4]:dict(np.load(f)) for f in sorted(glob.glob(sys.argv[1]+'/*.npz'))}
def runs(x): k=np.flatnonzero(np.diff(np.r_[0,x.astype(int),0])); return list(zip(k[::2],k[1::2]))
def sil(e,k=2): ok=np.nan_to_num(e,nan=-9)>=L; return [(i,j) for i,j in runs(np.nan_to_num(e,nan=9)<L) if i>=k and j+k<=e.size and ok[i-k:i].all() and ok[j:j+k].all()]
def d(e,r,a=0,b=2): return np.array([e[j+a:j+b].mean()-e[i-b:i-a].mean() for i,j in r])
def burst(e,k=3): return np.array([e[i:i+2].mean()-e[j-2:j].mean() for i,j in runs(np.nan_to_num(e,nan=-9)>=L) if j-i>=k and i>0 and j<e.size])
def flip(x,n=200000,seed=7):
    g=np.random.default_rng(seed); c=0;t=abs(x.sum())-1e-9
    for _ in range(n//10000): c+=(abs((g.integers(0,2,(10000,x.size),dtype='i1')*2.-1)@x)>=t).sum()
    return (c+1)/(n+1)
R=[]
for n,z in Z.items():
    e=z['e'];s=float(z['s']);r=sil(e)
    if s>=.16 or len(r)<8: continue
    x=d(e,r);b=burst(e);ins=np.concatenate([e[i:j] for i,j in r]).mean()+s*N.pdf(L/s)/N.cdf(L/s); R.append((n,len(r),x.mean(),x.std(ddof=1)/len(r)**.5,2*stats.t.sf(abs(x.mean())/(x.std(ddof=1)/len(r)**.5),len(r)-1),flip(x),b.mean() if b.size else np.nan,b.size,flip(b) if b.size>5 else 1.,abs(ins)<=.05,ins))
m=len(R); print(m,'usable stars'); R.sort(key=lambda r:r[5]); print('star, silences, A, error, p t test, p swap, burst start minus end, bursts, p bursts turned, truly silent, light inside; times',m)
for r in R[:14]: print(r[0],r[1],'%+.3f %.3f | %.2g %.2g | %+.3f %d %.2g |'%r[2:9],r[9],'%.3f'%r[10],'| p swap times %d: %.2g'%(m,min(1,m*r[5])))
for nm,k in(('t test',4),('swap',5),('bursts',8)): p=np.array([r[k] for r in R]);q=np.array([r[k] for r in R if r[9]]); print(nm,'p under .05: %d, under .01: %d, under .001: %d of %d (chance %.1f, %.1f, %.2f); truly silent under .01: %d of %d'%((p<.05).sum(),(p<.01).sum(),(p<.001).sum(),m,.05*m,.01*m,.001*m,(q<.01).sum(),q.size),'| chance of so many under .01: %.2g'%stats.binom.sf((p<.01).sum()-1,m,.01))
for G,nm in((R,'usable'),([r for r in R if r[9]],'truly silent')):
    a=np.array([r[2] for r in G]);s=np.array([r[3] for r in G]);w=s**-2;print(nm,'chi2 of A over error %.0f for %d'%((w*(a-(w*a).sum()/w.sum())**2).sum(),a.size-1),'; without the two %.0f'%sum(((r[2])/r[3])**2 for r in G if r[0] not in('J1646-6831','J1741-0840')))
for n in('J1646-6831','J1741-0840','J1903+0135','J0758-1528','J1001-5559'):
    z=Z[n];e=z['e'];r=sil(e); print('\n==',n,'pulses',e.size,'missing',int(z['bad'].sum()),'noise %.3f'%z['s'],'silences',len(r),'share silent %.2f'%np.nanmean(e<L),'burst length middle %.0f'%np.median([j-i for i,j in runs(e>=L)]),'silence length mean %.1f'%np.mean([j-i for i,j in r]))
    for k in('e2','e','e10','e20'): q=sil(z[k]);x=d(z[k],q);print('  window',k,len(q),'silences A %+.3f +- %.3f'%(x.mean(),x.std(ddof=1)/x.size**.5),end=';')
    x=d(e,r);ln=np.array([j-i for i,j in r]);print('\n  early half %+.3f, late half %+.3f'%(d(z['early'],r).mean(),d(z['late'],r).mean()),'| silences brighter after: %d of %d; middle %+.3f; without the 3 largest %+.3f'%((x>0).sum(),x.size,np.median(x),np.sort(x*np.sign(x.mean()))[:-3].mean()*np.sign(x.mean())))
    print('  quarters of the record:',[('%+.2f'%c.mean(),c.size) for c in np.array_split(x,4)],'| quiet part %+.3f +- %.3f'%(d(z['q'],r).mean(),d(z['q'],r).std(ddof=1)/len(r)**.5),'| silences of 1: %s; 2+: %s'%tuple('%+.2f (%d)'%(x[k].mean(),k.sum()) for k in(ln==1,ln>1)))
    B=lambda c:np.nanmean([e[i-c] if i-c>=0 and (e[i-c:i]>=L).all() else np.nan for i,j in r]);F=lambda c:np.nanmean([e[j+c-1] if j+c<=e.size and (e[j:j+c]>=L).all() else np.nan for i,j in r])
    print('  after, pulse 1..8 (while the burst lasts):',np.round([F(c) for c in range(1,9)],2),'| before, pulse 8..1:',np.round([B(c) for c in range(8,0,-1)],2))
    y=np.nan_to_num(e,nan=1.);f=abs(np.fft.rfft(y-y.mean()))**2;k=f[8:].argmax()+8;print('  strongest rhythm of energy: %.1f pulses, %.0f times the middle'%(y.size/k,f[k]/np.median(f[1:])))
    if z['turn'].size:
        t=z['turn'];a,b=(int(v) for v in z['on128']);b=max(b,a+3);bf=np.mean([t[i-2:i].mean(0) for i,j in r],0)[a-1:b+2];af=np.mean([t[j:j+2].mean(0) for i,j in r],0)[a-1:b+2];print('  shape in the window, mean :',np.round(np.nanmean(t[~z['bad']],0)[a-1:b+2],2),'\n                     before:',np.round(bf,2),'\n                     after :',np.round(af,2)); bg=np.r_[0:a-6,b+7:128];x=np.array([t[j:j+2].mean(0)-t[i-2:i].mean(0) for i,j in r])[:,bg].sum(1);print('  the whole rest of the turn, after minus before: %+.3f +- %.3f'%(x.mean(),x.std(ddof=1)/x.size**.5))
