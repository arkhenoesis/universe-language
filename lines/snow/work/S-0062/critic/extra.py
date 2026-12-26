"""1. Cut pulse: what A would each practice star's own mean pulse shape give if EVERY switch fell inside the pulse window (worst case)?  Shape only, no silence is looked at.
2. Dips (control): how many, error (records turned by coin). 3. Truly silent at noise limits .1 .15 .2. 4. File sizes, and which lists give silent stars. usage: extra.py OUTDIR menu.json RAWDIR"""
import sys,os,glob,json
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy as np,hashlib
from counts import runs,sil,D
def cut(p,L=.2):
    F=np.cumsum(p)-p/2; b=F[F>=L]; a=(1-F)[1-F>=L]          # piece left before a silence, piece left after it; a piece under L counts as silent, then its full neighbour is next
    B=np.where(F>=L,F,1).mean(); A=np.where(1-F>=L,1-F,1).mean(); return (A-B)/2
def cut2(p,y,m=100000,L=.2):
    """better cut number: the star's own full pulses y (order not used), each cut at a random place of the window; a piece under L counts as silent and a full pulse stands next"""
    g=np.random.default_rng(1);F=np.cumsum(p)-p/2;F=F[g.integers(0,F.size,m)];y=y[y>=L];a,b,c,d=(y[g.integers(0,y.size,m)] for _ in range(4))
    B=np.where(a*F>=L,a*F,b);A=np.where(c*(1-F)>=L,c*(1-F),d);return (A.mean()-B.mean())/2
def dips(e):
    x=np.nan_to_num(e,nan=-9);out=[]
    for i,j in runs(x<.7):
        if i>=5 and j+5<=e.size and x[i:j].min()>=.3 and (x[i-2:i]>=.7).all() and (x[j:j+2]>=.7).all() and (x[i-5:i]>=.2).all() and (x[j:j+5]>=.2).all(): out.append((i,j))
    return out
if __name__=='__main__':
    o=json.load(open(sys.argv[2])); per={p['name']:p['info'].get('period') for p in o['pulsars']}; o=o['obs']; C=[];S=[]
    print('star | silences, energy inside | dips n, error of dip arrow | noise | signal, period, noise expected')
    for f in sorted(glob.glob(sys.argv[1]+'/*.npz')):
        z=np.load(f);e=z['e'];s=float(z['s']);n=os.path.basename(f)[:-4];r=sil(e);C.append(cut2(z['p'],e[np.isfinite(e)]));d=dips(e)
        x=np.concatenate([e[i:j] for i,j in r]).mean() if r else 9
        t=len(r)>=8 and abs(x)<.05; dd=D(e,d); S.append((n,s,len(r),x,float(o[n][0]['snr']),float(per[n]),os.path.getsize(sys.argv[3]+'/'+n+'.npz'),int(o[n][0]['np'])))
        print(n,len(r),'%.3f'%x,'|',len(d),'%.3f'%(dd.std(ddof=1)/np.sqrt(dd.size)) if dd.size>2 else '-','| %.3f |'%s,o[n][0]['snr'],per[n],'TRULY' if t and s<.15 else '')
    C=np.array(C);print('cut pulse, worst case, A over 31 shapes: mean %.3f, spread %.3f, smallest %.3f, largest %.3f'%(C.mean(),C.std(ddof=1),C.min(),C.max()))
    for nl in(.1,.15,.2,.25): print('noise under',nl,': usable',sum(s<nl and r>=8 for _,s,r,*_ in S),' energy inside within 0.05:',sum(s<nl and r>=8 and abs(x)<.05 for _,s,r,x,*_ in S),' within 0.1:',sum(s<nl and r>=8 and abs(x)<.1 for _,s,r,x,*_ in S))
    print('real bytes / (pulses x 16384): %.2f'%(sum(q[6] for q in S)/sum(q[7]*16384 for q in S)))
    pr=lambda p:int(hashlib.sha256(p.encode()).hexdigest(),16)%10<2
    X='J0034-0721 J0820-4114 J1502-5653 J1709-1640 J1727-2739 J1741-0840 J1946+1805'.split()
    fac=sum(q[6] for q in S)/sum(q[7]*16384 for q in S)
    print('list rule | test stars, GB as listed, GB by practice factor | practice opened, usable, truly silent (noise<.15) | silent stars expected, per GB')
    for ms in(10,12,15,20,25,30):
        for mp in(0,.3,.5,.7,1):
            T=[p for p,v in o.items() if not pr(p) and p not in X and float(v[0]['snr'] or 0)>=ms and float(per.get(p) or 0)>=mp]
            Q=[q for q in S if q[4]>=ms and q[5]>=mp]; u=sum(q[1]<.15 and q[2]>=8 for q in Q);t=sum(q[1]<.15 and q[2]>=8 and abs(q[3])<.05 for q in Q)
            g=sum(int(o[p][0]['np']) for p in T)*16384/1e9; ex=len(T)*t/max(len(Q),1)
            print(f'signal>={ms} period>={mp} | {len(T)} {g:.1f} {g*fac:.1f} | {len(Q)} {u} {t} | {ex:.0f} {ex/(g*fac):.1f}')
