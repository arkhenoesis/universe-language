"""A LOOK after the result, no test: which invented cases (with bridging) lie near the measured pair of sums (A, B)?
python3 near.py RESULT.npz FOLDER_OF_WORLD_PARTS"""
import os,sys,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, worlds_again as G
r=np.load(sys.argv[1]); o=np.concatenate([np.load(f) for f in sorted(glob.glob(os.path.join(sys.argv[2],'part*.npy')))])
T=[float(x[2]) for x in (r['all_A'],r['all_B'])]; print('measured sums',np.round(T,3)); kind=np.array([G.W.KINDS[G.K[int(i)]] for i in o[:,0]])
for g,t in enumerate(('80 nT','matched')):
    s=[(lambda p:p[:,3]-p[:,2]+p[:,5]-p[:,4])(o[:,2+20*(2*g+f):]) for f in (0,1)]
    for k in 'NMSLKCF':
        m=kind==k; n=(abs(s[0]-T[0])<.1)&(abs(s[1]-T[1])<.1)&m; up=(s[0]>=T[0])&(s[1]>=T[1])&m
        print(f'{t} {k}: cases {m.sum()}, both sums within 0.10 of the measured: {n.sum()}, both at least as high: {up.sum()}, highest A {s[0][m].max():+.2f}, highest B {s[1][m].max():+.2f}')
print('\nmiddle values of the four links (cut 1 h before, after; cut 2 h before, after) by world: 80 nT A | B | matched A | B')
show=lambda v:' '.join(f'{x:+.2f}' for x in v)
for i,k in enumerate(G.K): x=o[o[:,0]==i]; print(f'{k:44s}',*[show(np.median(x[:,4+20*(2*g+f):8+20*(2*g+f)],0))+' |' for g in (0,1) for f in (0,1)])
print(f'{"MEASURED":44s}',*[show(r['all_'+F][-18:-14])+' |' for F in 'AB'])
