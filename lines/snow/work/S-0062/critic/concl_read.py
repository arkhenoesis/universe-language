"""Attack on the conclusion, step 1: one small file per test star from the raw records. The rules of reading are written anew here (window, energy, noise as locked).
Kept for each star: energy e, quiet part q, noise s, shape p; energy with other windows (borders at 2, 10, 20 percent of the peak); early and late half of the window (by light);
the whole turn in 128 pieces; and e again after an arrow was PLANTED IN THE RAW RECORD (last two pulses before each silence lose 0.2 mean pulse), window and scale found anew.
usage: concl_read.py RAWDIR OUTDIR"""
import sys,os,glob
import numpy as np
from multiprocessing import Pool
def window(prof,frac):
    n=prof.size; s=max(1,n//100); f=np.arange(n//2+1); sm=np.fft.irfft(np.fft.rfft(prof)*np.exp(-2*(np.pi*f*s/2/n)**2),n); q=n//4
    a=int(np.argmin(np.convolve(np.r_[sm,sm[:q-1]],np.ones(q),'valid')[:n])); off=np.arange(a,a+q)%n; sm=sm-sm[off].mean(); pk=int(sm.argmax()); lim=max(frac*sm[pk],3*prof[off].std()/s**.5)
    low=sm<=lim; l=next((k for k in range(n//4) if low[(pk-k-1)%n]),n//4); r=next((k for k in range(n//4) if low[(pk+k+1)%n]),n//4); return np.arange(pk-l,pk+r+1)%n,off
def energy(d,bad,frac=.05):
    prof=d[~bad].mean(0); on,off=window(prof,frac); b=d[:,off].mean(1); e=d[:,on].mean(1)-b; w=on.size; h=min(w,off.size//2); q=d[:,off[:h]].mean(1)-d[:,off[-h:]].mean(1); m=e[~bad].mean(); g=q[~bad]
    s=1.4826*np.median(abs(g-np.median(g)))/2**.5*(h/w)**.5*(1+w/off.size)**.5/abs(m); e=e/m; e[bad]=np.nan; return e,q/m,s,on,off,m,b,prof
def runs(x): k=np.flatnonzero(np.diff(np.r_[0,x.astype(int),0])); return list(zip(k[::2],k[1::2]))
def one(a):
    f,out=a; d=np.load(f,allow_pickle=False)['dat'][:,0].astype(float); bad=~np.isfinite(d).all(1)|(d.std(1)==0); d[bad]=0
    e,q,s,on,off,m,b,prof=energy(d,bad); o=dict(e=e,q=q,s=s,w=on.size/prof.size,bad=bad); p=np.clip(prof[on]-prof[off].mean(),0,None); p/=p.sum(); o['p']=p
    for fr in(.02,.1,.2): x=energy(d,bad,fr); o['e%d'%round(100*fr)]=x[0]; o['s%d'%round(100*fr)]=x[2]
    h=int(np.searchsorted(np.cumsum(p),.5)); h=min(max(h,1),on.size-1)
    for nm,ix in(('early',on[:h]),('late',on[h:])): x=(d[:,ix]-b[:,None]).sum(1)/on.size/m; x[bad]=np.nan; o[nm]=x
    n=prof.size; r=np.roll(d,n//2-on[on.size//2],1)-b[:,None]; o['turn']=(r.reshape(d.shape[0],128,-1).mean(2)/m*n/on.size/128*1.).astype('f4') if n%128==0 else np.zeros((0,128))
    o['on128']=np.array([64-on.size/n*64,64+on.size/n*64])
    D=d.copy(); pp=prof-prof[off].mean()
    for i,j in runs(np.nan_to_num(e,nan=9)<.2):
        for k in(i-1,i-2):
            if k>=0 and e[k]>=.2: D[k]-=.2*pp
    x=energy(D,bad); o['raw']=x[0]; o['raws']=x[2]; np.savez(out+'/'+os.path.basename(f),**o)
if __name__=='__main__':
    with Pool(4) as P: P.map(one,[(f,sys.argv[2]) for f in sorted(glob.glob(sys.argv[1]+'/*.npz'))],chunksize=3)
    print('done',len(glob.glob(sys.argv[2]+'/*.npz')))
