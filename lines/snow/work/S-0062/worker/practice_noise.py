"""Practice stars: how many silences, how large is the noise of the arrow? THE ARROW ITSELF IS NOT PRINTED.
Arrow A of a star = mean over its silences of (mean energy of the first 3 pulses after - mean energy of the last 3 before),
in units of the mean pulse energy of that star. Every choice below is the same when the record is played backwards.
Blind: each star's record is turned round by a coin from os.urandom, not stored; only counts and errors are printed.
usage: practice_noise.py DIR"""
import sys,os
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy as np,glob
LEV=0.3      # silent pulse: energy below 0.3 of the star's mean pulse energy
MINRUN=2     # a silence: at least 2 silent pulses in a row
K=3          # pulses compared on each side, all of them not silent
def series(f):
    d=np.load(f,allow_pickle=False)['dat'][:,0,:].astype(float)
    ok=np.isfinite(d).all(1)&(d.std(1)>0); d[~ok]=0
    prof=d[ok].mean(0); n=prof.size
    # on window: shortest stretch round the peak, widened while the smoothed mean profile is over 5 percent of its peak
    lo=np.array([np.roll(prof,-s)[:n//4].var() for s in range(0,n,16)]); s0=int(np.argmin(lo))*16
    offi=(s0+np.arange(n//4))%n; base=prof[offi].mean(); p=np.convolve(np.r_[prof[-4:],prof,prof[:4]]-base,np.ones(9)/9,'same')[4:-4]
    pk=int(np.argmax(p)); a=b=pk
    while (pk-a)<n//4 and p[(a-1)%n]>0.05*p[pk]: a-=1
    while (b-pk)<n//4 and p[(b+1)%n]>0.05*p[pk]: b+=1
    on=np.arange(a,b+1)%n; w=on.size
    e=(d[:,on].mean(1)-d[:,offi].mean(1)); 
    sg=np.std(d[ok][:,offi[:min(w,n//8)]].mean(1)-d[ok][:,offi[-min(w,n//8):]].mean(1))/np.sqrt(2)
    m=e[ok].mean(); e[~ok]=np.nan
    return e/m, sg*np.sqrt(1.0)/m, ok.mean()
def silences(e):
    q=e<LEV; bad=np.isnan(e); q[bad]=False; out=[];i=0;N=e.size
    while i<N:
        if q[i]:
            j=i
            while j<N and q[j]: j+=1
            if j-i>=MINRUN and i>=K and j+K<=N and not (q[i-K:i].any() or q[j:j+K].any() or bad[i-K:i].any() or bad[j:j+K].any()): out.append((i,j))
            i=j
        else: i+=1
    return out
if __name__=='__main__':
    print('star noise(1 pulse) silent% silences_used mean_energy_in_silence error_of_A')
    use=[]
    for f in sorted(glob.glob(sys.argv[1]+'/*.npz')):
        e,sg,ok=series(f)
        if os.urandom(1)[0]&1: e=e[::-1]
        r=silences(e); d=np.array([e[j:j+K].mean()-e[i-K:i].mean() for i,j in r])
        z=np.mean([e[i:j].mean() for i,j in r]) if r else np.nan
        se=d.std(ddof=1)/np.sqrt(d.size) if d.size>2 else np.nan
        good=sg<0.1 and d.size>=10; 
        if good: use.append((se,abs(z)<0.05))
        print(f"{os.path.basename(f)[:-4]:11s} {sg:.3f} {100*np.nanmean(e<LEV):5.1f} {len(r):4d} {z:6.3f} {se:.3f} {'USE' if good else '-'} ok={ok:.2f}")
    s=np.array([u[0] for u in use]); print('usable',len(use),'of',len(glob.glob(sys.argv[1]+'/*.npz')),'; truly silent (mean energy in silence under 0.05):',sum(u[1] for u in use)); print('error of A: median %.3f, range %.3f to %.3f'%(np.median(s),s.min(),s.max()))
