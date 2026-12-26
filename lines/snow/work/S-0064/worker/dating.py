# The strongest rival, planted: names shuffled (so no habit at all), then a share of trees is misdated by one year. What do the measures say?
import sys,glob,numpy as np
sys.path.insert(0,sys.argv[2]); from rings import *
rng=np.random.default_rng()
S=[s for s in(stand(f)[0] for f in sorted(glob.glob(sys.argv[1]+"/practice/*.rwl"))) if s]
w=np.array([s[1].shape[1] for s in S],float)
for share in(0,.02,.05,.1):
    A=[]
    for r in range(4):
        a=[]
        for y,R in S:
            Q=R.copy()
            for t in range(len(Q)):
                k=np.where(np.isfinite(Q[t]))[0]; Q[t,k]=Q[t,rng.permutation(k)]
            for j in np.where(rng.random(Q.shape[1])<share)[0]: Q[1:,j]=Q[:-1,j].copy()
            B,G,O=classes(Q); Z,K=scores(Q)
            a.append([pairmean(Z,K,y,p,q) for p,q in((B,B),(G,G),(B,G),(O,O))])
        A.append((np.array(a)*w[:,None]).sum(0)/w.sum())
    m=np.mean(A,0); d=(m[0]-m[3])*(m[1]-m[3]); print(f"misdated {share:4.2f}: bad-bad {m[0]:.4f} good-good {m[1]:.4f} bad-good {m[2]:.4f} ordinary {m[3]:.4f}  price {-(m[2]-m[3])/np.sqrt(d) if d>0 and m[0]>m[3] else float('nan'):.2f}",flush=True)
