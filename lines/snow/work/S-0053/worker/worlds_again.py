"""The critic's INVENTED worlds again, 21 years each, with a new step for both finders. Two kinds of gaps: the critic's own,
and the true pattern of missing 5-minute steps of the practice years, repeated (nothing else is taken from the data).
python3 worlds_again.py STEP FIRSTSEED LASTSEED OUT.npy   |   python3 worlds_again.py show FILES..."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, run as U
from multiprocessing import Pool
W=U.W; K=list(W.KINDS); Y=21; MASK=None; STEP=None
def one(a):
    k,seed=a; d=W.make(k,seed,Y); m=np.resize(MASK,len(d['b'])); out=[K.index(k),seed]
    for ev in (W.ruleA(d['b'],STEP),W.ruleB(d['b'],STEP)):
        for bad in (d['bad'],m): out+=[len(ev)/Y,*U.core(d['Q'],bad,d['b'],ev)]
    return out
def names(x,g):
    """g=0 the critic's gaps, 1 the true pattern; 20 numbers for each finder and pattern"""
    P=[x[:,2+20*(2*f+g):22+20*(2*f+g)] for f in (0,1)]; S=[p[:,3]-p[:,2]+p[:,5]-p[:,4] for p in P]
    bk=np.all([(p[:,6]>0)&(p[:,10]/p[:,11]>4)&(p[:,8]/p[:,6]<.25) for p in P],0); p=P[1]
    ah=(p[:,12]>0)&(p[:,16]/p[:,17]>3)&(p[:,14]/p[:,12]<.35)&(p[:,18]>.08)&(p[:,18]>.75*p[:,19])
    return P,S,(S[0]>.24)&(S[1]>.24),(S[0]<-.24)&(S[1]<-.24),bk,ah,((S[0]>.24)&(S[1]<-.24))|((S[0]<-.24)&(S[1]>.24))
def show(files):
    o=np.concatenate([np.load(f) for f in files]); q=lambda a:' '.join(f'{v:+.2f}' for v in np.percentile(a,[10,50,90]))
    for g,t in enumerate(("the critic's gaps",'the true pattern of gaps')):
        print(f'\n{t}. cases | events a year A, B | pairs a year used, cut 2 h, A, B | sum A 10,50,90 % | sum B | ceiling / none / floor | floor and BACK, ceiling and AHEAD | BACK alone, AHEAD alone | opposite names')
        for lab in [*K,*'NMSLKCF']:
            x=o[[K[int(i)]==lab or W.KINDS[K[int(i)]]==lab for i in o[:,0]]]
            if not len(x): continue
            P,S,ce,fl,bk,ah,op=names(x,g); lab=lab if len(lab)>1 else 'ALL OF KIND '+lab
            print(f'{lab:44s} {len(x):3d} | {np.median(P[0][:,0]):4.0f} {np.median(P[1][:,0]):4.0f} | {np.median(P[0][:,1])/Y:3.0f} {np.median(P[1][:,1])/Y:3.0f} | {q(S[0])} | {q(S[1])} | {ce.mean():.2f} / {1-ce.mean()-fl.mean():.2f} / {fl.mean():.2f} | {(fl&bk).mean():.2f} {(ce&ah).mean():.2f} | {bk.mean():.2f} {ah.mean():.2f} | {op.mean():.2f}')
if __name__=='__main__':
    if sys.argv[1]=='show': show(sys.argv[2:]); sys.exit()
    STEP=float(sys.argv[1]); MASK=np.concatenate([np.isnan(q)|np.isnan(b) for q,b in map(U.O.year,U.PRACTICE)]).astype(float)
    with Pool(3) as p: o=np.array(p.map(one,[(k,s) for s in range(int(sys.argv[2]),int(sys.argv[3])) for k in K],chunksize=1))
    np.save(sys.argv[4],o)
