"""The lead's second look at S-0062: own program from the raw files; nothing of worker or critic imported.   Use: second_look.py DATA_FOLDER worker/stars.txt
Different on purpose: the pulse window is the smallest stretch that holds 95 percent of the light over the quiet level; the noise comes from pieces of the quiet part as wide as the window;
the chance of each star is found by swapping 'before' and 'after' at random silence by silence (10,000 times), without any bell curve;
and a second measure without any border: the lean of the steps from pulse to pulse, mean(step^3)/mean(step^2)^1.5: above 0 = rises are sudden and falls slow."""
import sys,os,re,numpy as np
from multiprocessing import Pool
def star(f):
    d=np.load(f,allow_pickle=False)['dat'][:,0].astype(float); bad=~np.isfinite(d).all(1)|(d.std(1)==0); d[bad]=0; p=d[~bad].mean(0); n=p.size
    k=np.ones(max(3,n//64))/max(3,n//64); s=np.convolve(np.r_[p[-n//4:],p,p[:n//4]],k,'same')[n//4:n//4+n] if n%4==0 else p
    r=np.roll(p,n//2-int(s.argmax())); D=np.roll(d,n//2-int(s.argmax()),1); q=np.r_[0:n//5,n-n//5:n]; base=np.median(r[q]); L=np.clip(r-base,0,None); L[abs(np.arange(n)-n//2)>n//4]=0
    sm=np.convolve(L,k,'same'); c=np.cumsum(sm)/sm.sum(); best=(n,0,0)
    for a in range(n):
        lo=c[a-1] if a else 0; b=np.searchsorted(c,lo+.95)
        if b>=n: break
        if b-a<best[0]: best=(b-a,a,b)
    _,a,b=best; w=b-a+1; bl=D[:,q].mean(1); e=(D[:,a:b+1]-bl[:,None]).mean(1); m=e[~bad].mean()
    m1=min(w,n//5); qa=D[:,:m1].mean(1); qb=D[:,n-m1:].mean(1); quiet=(qa-qb)/m; e=e/m; sig=np.std(quiet[~bad])/2**.5*(m1/w)**.5; e[bad]=np.nan
    x=np.nan_to_num(e,nan=9.); lowp=x<.2; i=0; S=[]; ins=[]; Qt=[]
    while i<x.size:
        if not lowp[i]: i+=1; continue
        j=i
        while j<x.size and lowp[j]: j+=1
        if i>=2 and j+2<=x.size and not lowp[i-2:i].any() and not lowp[j:j+2].any() and not (bad[i-2:i].any() or bad[j:j+2].any()): S.append((e[j:j+2].mean()-e[i-2:i].mean(),i,j)); ins+=list(e[i:j]); Qt.append(quiet[j:j+2].mean()-quiet[i-2:i].mean())
        i=j
    st=np.diff(e); st=st[np.isfinite(st)]; lean=(st**3).mean()/(st**2).mean()**1.5
    if len(S)<8: return os.path.basename(f)[:-4],len(S),sig,9.,np.nan,np.nan,1.,np.nan,lean,np.nan
    A=np.array([s[0] for s in S]); t=.2/sig if sig else 9; from math import erf,exp,pi,sqrt
    inside=np.mean(ins)+sig*(exp(-t*t/2)/sqrt(2*pi))/(.5*(1+erf(t/sqrt(2)))); g=np.random.default_rng(5); z=(g.choice([-1,1],(10000,A.size))*A).mean(1); pv=(1+(abs(z)>=abs(A.mean())-1e-12).sum())/10001
    h=A.size//2; return os.path.basename(f)[:-4],len(S),sig,inside,A.mean(),A.std(ddof=1)/A.size**.5,pv,np.mean(Qt),lean,A[:h].mean()-A[h:].mean()
if __name__=='__main__':
    os.environ['OMP_NUM_THREADS']='1'; F=sorted(sys.argv[1]+'/'+f for f in os.listdir(sys.argv[1]) if f.endswith('.npz'))
    with Pool(4) as p: R=p.map(star,F,chunksize=4)
    T={int(k):v for k,v in zip((36,35,34,33,32,31,30,29,28,27,26,25,24,23,22,21,20,40,45,50,60,80),(2.719,2.724,2.728,2.733,2.738,2.744,2.750,2.756,2.763,2.771,2.779,2.787,2.797,2.807,2.819,2.831,2.845,2.704,2.690,2.678,2.660,2.639))}
    tq=lambda n:T.get(n-1) or T[min(T,key=lambda k:abs(k-n+1))]
    def say(name,v): v=np.array(v); e=v.std(ddof=1)/v.size**.5*tq(v.size); print(f"{name:52s} stars {v.size:3d}  mean {v.mean():+.3f}  (99 %: {v.mean()-e:+.3f} to {v.mean()+e:+.3f})  above 0: {(v>0).sum()}  spread {v.std(ddof=1):.2f}")
    use=[r for r in R if r[2]<.16 and r[1]>=8]; tr=[r for r in use if abs(r[3])<.05]; print("files",len(R),"usable",len(use),"truly silent",len(tr))
    theirs=set(re.findall(r'J\d{4}[+-]\d{2,4}',open(sys.argv[2]).read())); by={r[0]:r for r in R}
    say("A, truly silent by my window",[r[4] for r in tr]); say("A, the worker's silent stars, my energies",[by[n][4] for n in theirs if n in by and np.isfinite(by[n][4])]); say("A, all usable stars",[r[4] for r in use]); say("quiet part, truly silent",[r[7] for r in tr]); say("lean of the steps, all usable (no border)",[r[8] for r in use])
    pv=np.array([r[6] for r in tr]); print("own arrows, swapping before and after: p under 0.01 at",(pv<.01).sum(),"of",len(pv),"(chance %.1f)"%(.01*len(pv))); z=np.array([r[4]/r[5] for r in tr]); print("spread of A over its error: chi2 %.0f for %d; without the two largest %.0f for %d"%((z**2).sum(),z.size,np.sort(z**2)[:-2].sum(),z.size-2))
    for n in ('J1646-6831','J1741-0840'):
        r=by.get(n); print(n,"silences %d noise %.3f inside %.3f A %+.3f +- %.3f p %.4f; first half minus second half %+.2f; lean %+.2f"%(r[1],r[2],r[3],r[4],r[5],r[6],r[9],r[8]) if r else 'not here')
