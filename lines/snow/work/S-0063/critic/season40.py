"""The same season arrows for the WIDER rule: shells of 40 days, days 20 to 180. No brightness; 8P, 21P, 41P not opened.
Usage: season40.py DATADIR -> DATADIR/critic/season40.npz"""
import sys,numpy as np
from season import *
L=[4,8,11,24,26,37,63,66,68,116,118,123,126,144,154,155,185,217,240, 21,41,49,62,71]; out=[]
for n in L:
    i=num.index(n); P=[p for p in z['T'][i] if p==p]
    if z['T0'][i]>0 and all(abs(z['T0'][i]-p)>300 for p in P): P.append(z['T0'][i])
    if n in SHUT:
        for y,k in SHUT[n]:
            p=min(P,key=lambda q:abs((q-2451545)/365.25+2000-y)); q=[j for j in range(4) if 20+40*j<20*k]; g=[20+40*j+np.linspace(2,38,10) for j in q]
            out.append((n,{j:things(i,p+x).mean(0)-things(i,p-x).mean(0) for j,x in zip(q,g)},99))
        continue
    a=np.load(f'{D}/obs/{n}.npz')['a'][:,:5]; a=a[(a[:,3]==0)&(a[:,4]==0)]
    for p in sorted(P):
        c=[]
        for S in (EYE,CAM):
            b=a[np.isin(a[:,1],S)&(abs(a[:,0]-p)<=180)]
            if len(b)<4: continue
            d=b[:,0]-p; T=things(i,b[:,0]); V={}; least=[]
            for j in range(4):
                A=(d>20+40*j)&(d<=60+40*j); B=(d<-20-40*j)&(d>=-60-40*j)
                if min(A.sum(),B.sum())>=2:
                    V[j]=np.subtract(*[np.median([np.median(T[x&(b[:,2]==o)],0) for o in set(b[x,2])],0) for x in (A,B)]); least.append(min(A.sum(),B.sum()))
            if V: c.append((len(V),len(b),V,max(least)))
        if c: q=max(c,key=lambda x:x[:2]); out.append((n,q[2],q[3]))
def a50(V): t=np.array([40*k+40. for k in V]); a=np.array(list(V.values())); return 50*(t@a)/(t@t)
C=np.array([o[0] for o in out]); X=np.array([a50(o[1]) for o in out]); nn=np.array([o[2] for o in out]); ns=np.array([len(o[1]) for o in out])
np.savez(D+'/critic/season40.npz',C=C,X=X,least=nn,ns=ns,names=NAMES)
f=~np.isin(C,[21,41,49,62,71]); print('without print: comets',len(set(C[f])),'visits',f.sum(),'visits with one shell only',(ns[f]==1).sum(),'visits whose best shell has 2 or 3 estimates on its thin side',(nn[f]<4).sum()); print('with the five in print: comets',len(set(C)),'visits',len(C))
