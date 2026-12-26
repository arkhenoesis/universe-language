"""Critic, attack on the conclusion of S-0061. Own reader: packs -> counts by station and year. Use: concl_load.py MATERIAL OUT"""
import sys,os,datetime as T,numpy as np
from multiprocessing import Pool
M,OUT=sys.argv[1:3];P=M+'/test/pack/';D0=T.date(1950,1,1).toordinal();N=T.date(2011,1,1).toordinal()-D0
dd=[T.date.fromordinal(D0+i) for i in range(N)];Y=np.array([d.year-1950 for d in dd]);MI=Y*12+np.array([d.month-1 for d in dd])
POSS=np.zeros(3000,bool)
for h in range(1100): POSS[int(h*2.54+.5)]=True          # tenths of a millimetre that a whole hundredth of an inch can give
def one(i):
    z=np.load(P+i+'.npz');V,Q,S,H=z['V'].astype(int),z['Q'],z['S'],z['H'];ok=(V!=-32768)&(Q==0);v=V[0]
    h=np.floor(v/2.54+.5).astype(int);use=ok[0]&(h>=10)&(h<=199)
    dig=np.bincount(Y[use]*10+h[use]%10,minlength=610).reshape(61,10)
    odd=np.bincount(Y[use],~POSS[np.clip(v[use],0,2999)],61)                 # values no hundredth of an inch gives
    seen=np.bincount(Y[ok[0]],minlength=61)                                   # days with any rain report, zero too
    mt=np.full((2,61,12),np.nan);nd=np.zeros((2,61),int)
    for k in(1,2):
        n=np.bincount(MI[ok[k]],minlength=732);s=np.bincount(MI[ok[k]],V[k][ok[k]]/10,732)
        mt[k-1]=np.where(n>=20,s/np.maximum(n,1),np.nan).reshape(61,12);nd[k-1]=n.reshape(61,12).sum(1)
    hr=np.zeros((3,61,25),int);sf=np.zeros((2,61),int)
    for k in range(3):
        g=np.where(H[k]<0,24,H[k]//100%24);hr[k]=np.bincount(Y[ok[k]]*25+g[ok[k]],minlength=1525).reshape(61,25)
    for k in(0,1): sf[k]=np.bincount(Y[ok[k]],S[k][ok[k]]!=48,61)             # days whose source flag is not 0
    return dig,odd,seen,mt,nd,hr,sf
if __name__=='__main__':
    ids=sorted(f[:-4] for f in os.listdir(P))
    with Pool(4) as p: R=p.map(one,ids,chunksize=30)
    np.savez_compressed(OUT,ids=np.array(ids),**{k:np.array([r[j] for r in R]) for j,k in enumerate(('dig','odd','seen','mt','nd','hr','sf'))});print('stations',len(ids))
