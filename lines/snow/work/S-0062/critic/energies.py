"""Critic's own reader (written without the worker's functions). Makes one small file per practice star, TURNED ROUND BY A COIN that is
not stored, with the energy of each pulse. Nothing about before and after is printed. usage: energies.py DIR OUTDIR"""
import sys,os,glob
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy as np
def window(prof,frac):
    n=prof.size; s=max(1,n//100)
    c=np.fft.rfft(prof); f=np.arange(c.size); sm=np.fft.irfft(c*np.exp(-2*(np.pi*f*s/2/n)**2),n)      # smoothed by about 1 percent of the turn
    cs=np.cumsum(np.r_[sm,sm]); q=n//4; m=[cs[i+q]-cs[i] for i in range(n)]; a=int(np.argmin(m))+1            # quiet part: the quarter turn with the least light
    off=np.arange(a,a+q)%n; sm=sm-sm[off].mean(); pk=int(np.argmax(sm)); lim=max(frac*sm[pk],3*np.std(prof[off])/np.sqrt(s))
    l=r=0
    while l<n//4 and sm[(pk-l-1)%n]>lim: l+=1
    while r<n//4 and sm[(pk+r+1)%n]>lim: r+=1
    return np.arange(pk-l,pk+r+1)%n,off
def read(f,frac=.05):
    d=np.load(f,allow_pickle=False)['dat'][:,0].astype(float)
    bad=~np.isfinite(d).all(1)|(d.std(1)==0); d[bad]=0; prof=d[~bad].mean(0); on,off=window(prof,frac); n=prof.size;w=on.size
    b=d[:,off].mean(1); e=d[:,on].mean(1)-b
    h=min(w,off.size//2); quiet=d[:,off[:h]].mean(1)-d[:,off[-h:]].mean(1)       # the same sum in the quiet part
    m=e[~bad].mean(); e[bad]=np.nan
    sig=1.4826*np.median(np.abs(quiet[~bad]-np.median(quiet[~bad])))/np.sqrt(2)*np.sqrt(h/w)*np.sqrt(1+w/off.size)/abs(m)
    p=prof[on]-prof[off].mean(); p=np.clip(p,0,None);p/=p.sum()
    return e/m,quiet/m,sig,w/n,p
if __name__=='__main__':
    for f in sorted(glob.glob(sys.argv[1]+'/*.npz')):
        e,q,s,w,p=read(f)
        if os.urandom(1)[0]&1: e=e[::-1];q=q[::-1]
        np.savez(os.path.join(sys.argv[2],os.path.basename(f)),e=e,q=q,s=s,w=w,p=p)
