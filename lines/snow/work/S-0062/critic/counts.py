"""Practice counts with the critic's own rules. Only counts, energies inside silences and errors. usage: counts.py OUTDIR"""
import sys,os,glob
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy as np
def runs(q):
    x=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])); return list(zip(x[::2],x[1::2]))
def sil(e,L=.2,K=2,skip=0):
    """silences (i,j): e[i:j] silent, K+skip pulses on each side in the record, real and not silent"""
    N=e.size;k=K+skip; return [(i,j) for i,j in runs(np.nan_to_num(e,nan=9)<L) if i>=k and j+k<=N and (e[i-k:i]>=L).all() and (e[j:j+k]>=L).all()]
def bursts(e,L=.2,n=4):
    """full bursts of n or more, with a silence at both ends"""
    return [(i,j) for i,j in runs(np.nan_to_num(e,nan=-9)>=L) if j-i>=n and i>0 and j<e.size and np.isfinite(e[i-1]) and np.isfinite(e[j])]
def D(e,r,skip=0): return np.array([e[j+skip:j+skip+2].mean()-e[i-skip-2:i-skip].mean() for i,j in r])
if __name__=='__main__':
    print('star noise window(turns) | silences, energy inside, error of A | with bursts>=4 on both sides: n, error | skip next pulse: n, error | whole bursts>=4: n, error | middle of profile, share of silent pulses, share within 0.1 of 0 / share 0.1-0.3')
    T=np.zeros(8,int)
    for f in sorted(glob.glob(sys.argv[1]+'/*.npz')):
        z=np.load(f);e=z['e'];s=float(z['s']);r=sil(e);
        if len(r)<4: continue
        se=lambda d:d.std(ddof=1)/np.sqrt(d.size) if d.size>3 else np.nan
        x=np.concatenate([e[i:j] for i,j in r]); 
        r4=sil(e,K=4);r3=sil(e,skip=1);b=bursts(e);db=np.array([e[i:i+2].mean()-e[j-2:j].mean() for i,j in b])
        p=z['p'];c=(np.arange(p.size)+.5)@p/p.size
        ok=s<.1 and len(r)>=8
        T+= [ok,ok and x.mean()<.1,ok and x.mean()<.05,s<.1 and len(r3)>=8,s<.1 and len(r4)>=8,s<.1 and len(b)>=8,s<.1 and len(r4)>=8 and x.mean()<.1,s<.1 and len(b)>=8 and x.mean()<.1]
        print(f"{os.path.basename(f)[:-4]} {s:.3f} {float(z['w']):.2f} | {len(r)} {x.mean():.3f} {se(D(e,r)):.3f} | {len(r4)} {se(D(e,r4)):.3f} | {len(r3)} {se(D(e,r3,1)):.3f} | {len(b)} {se(db):.3f} | {c:.2f} {np.nanmean(e<.2):.2f} {np.nanmean(abs(e)<.1):.2f}/{np.nanmean((e>.1)&(e<.3)):.2f} {'USE' if ok else ''}")
    print('usable; and silent<0.1; <0.05; skip rule; bursts>=4 both sides; whole bursts; the last two and silent<0.1:',*T)
