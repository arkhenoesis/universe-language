"""Counts only; reads no brightness. Usage: count.py DATADIR"""
import sys,glob,os,collections,numpy as np
from common import *
D=sys.argv[1]; z=dict(np.load(D+'/orbits.npz')); closed,one=lists(); key=collections.Counter()
N=sorted(int(os.path.basename(f)[:-4]) for f in glob.glob(D+'/obs/*.npz')); print('comets loaded',len(N))
best={}
for eye in (True,False):
    print('=== by eye' if eye else '=== camera'); tab={}
    for n in N:
        v=[v for v in visits(D,n,z,eye=eye) if len(v['good'])>=2]; tab[n]=v
        if v: print(n,'practice' if n in closed else 'test','(one)' if n in one else '',len(v),'| year:shells:estimates:observers:geometry',' '.join(f"{(x['T']-2451545)/365.25+2000:.1f}:{len(x['good'])}:{len(x['day'])}:{len(set(x['ob']))}:{geo(x):+.1f}" for x in v))
    for w,c in (('practice',[n for n in N if n in closed]),('test',[n for n in N if n not in closed])):
        m=[n for n in c if len(tab[n])>=2]; np_=op=0; oc=set()
        for n in m:
            G=[geo(x) for x in tab[n]]
            for i in range(len(G)):
                for j in range(i):
                    np_+=1; o=G[i]*G[j]<0 and abs(G[i]-G[j])>.6; op+=o; oc|={n} if o else set()
        print('SUM',w,'comets with 2+ usable visits',len(m),m,'pairs',np_,'other side',op,'in comets',len(oc))
        best.setdefault(w,set()).update(m)
print('either way:',{k:(len(v),sorted(v)) for k,v in best.items()})
