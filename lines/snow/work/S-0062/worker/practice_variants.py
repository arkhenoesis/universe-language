"""Same as practice_noise.py for a few settings; prints only how many stars can be used and the size of the errors.
usage: practice_variants.py DIR"""
import sys,os
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'));sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,glob
import practice_noise as pn
S=[]
for f in sorted(glob.glob(sys.argv[1]+'/*.npz')):
    e,sg,ok=pn.series(f); S.append((os.path.basename(f)[:-4],e if os.urandom(1)[0]&1 else e[::-1],sg))
print('level minrun K maxnoise minsil | usable, of these silent (<0.1 of mean) | median error of A | stars')
for lev,mr,k,mx,ms in [(.3,2,3,.1,10),(.3,1,3,.15,8),(.3,1,2,.15,8),(.3,2,2,.2,8),(.3,1,1,.15,8),(.2,1,2,.1,8),(.3,1,2,.2,6)]:
    pn.LEV,pn.MINRUN,pn.K=lev,mr,k; se=[];q=0;nm=[]
    for n,e,sg in S:
        r=pn.silences(e)
        if sg>mx or len(r)<ms: continue
        d=np.array([e[j:j+k].mean()-e[i-k:i].mean() for i,j in r]); z=np.average([e[i:j].mean() for i,j in r],weights=[j-i for i,j in r])
        se.append(d.std(ddof=1)/np.sqrt(d.size)); q+=z<0.1; nm.append(f'{n}:{d.size}')
    print(lev,mr,k,mx,ms,'|',len(se),q,'| %.3f |'%(np.median(se) if se else np.nan),' '.join(nm))
