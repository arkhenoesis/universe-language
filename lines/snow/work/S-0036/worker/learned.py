"""S-0036: the harder and fairer case. Nobody tells the finder the law of the nine: it is learned from the same film, with the unseen
thing in it. In the invented world each pair push is wrong by a fixed 10 percent. Round 1: law learned as if nobody were missing.
Rounds 2 and 3: law learned again with the found thing in it. The unseen thing is taken to push like the mean of the nine.
Trial rule as in both_ways.py: b >= 0.25 body, b <= 0.10 no answer, else open.  Usage: learned.py FILMS"""
import kill_step as k, numpy as np
k.PAIR=.1; rng=np.random.default_rng(38); LAM=(.4,.8,1.6); cut=lambda a:a-a.mean(1,keepdims=True)
def basis(e): R=np.sqrt((e**2).sum(-1)+.01); return [(np.exp(-R/l)/R)[...,None]*e for l in LAM]
def learn(P,h):
    n=P.shape[1]; s=np.arange(50,k.T-50,5); V=k.d(P,1); Y=k.d(P,2); off=~np.eye(n,dtype=bool)
    def cols(t):
        p=P[t]; F=[g*off[None,:,:,None] for g in basis(p[:,:,None]-p[:,None])]; C=[f[:,:,j] for j in range(n) for f in F]
        for a in(0,1):
            for b in(0,1): z=np.zeros_like(p); z[...,b]=p[...,a]; C.append(z)
        return C+[V[t],np.stack([V[t][...,1],-V[t][...,0]],-1)]
    C=cols(s); H=[] if h is None else basis(P[s]-h[s][:,None]); m=np.stack([cut(c).reshape(-1) for c in C+H],-1); w=np.sqrt((m**2).mean(0)); m=m/w; y=cut(Y[s]).reshape(-1)
    r=np.ones(len(y)); 
    for _ in range(5): p=np.linalg.solve((m*r[:,None]).T@m+1e-4*len(y)*np.eye(len(w)),(m*r[:,None]).T@y); q=y-m@p; r=1/(1+(q/(3*1.48*np.median(np.abs(q))))**2)      # large leftovers count less
    p=p/w; full=np.arange(k.T); R=Y-sum(a*c for a,c in zip(p,cols(full))); mean=p[:3*n].reshape(n,3).mean(0); return R,mean
films={x:k.film(x,rng) for x in('body','heavy','glider','wander')}; true=k.push
print('round | kind | place error mm | own law left mm/s^2 | b: median (smallest to largest) | body / open / no answer')
res={}
for x,F in films.items():
    for b in range(k.B):
        X=F[:,b]; P=X[:,:-1]+rng.normal(0,.003,X[:,:-1].shape); h=None
        for q in(1,2,3):
            R,c=learn(P,h); k.push=lambda e,c=c:sum(a*g for a,g in zip(c,basis(e))); h=k.find(P,rng,R); l,a=k.judge(X,h,P); res.setdefault((q,x),[]).append((np.median(np.hypot(*(h-X[:,-1]).T)),l,a))
        k.push=true
for q in(1,2,3):
    for x in films:
        r=np.array(res[q,x]); a=r[:,2]; print('%d | %-7s| %.2f | %.0f | %+.2f (%+.2f to %+.2f) | %d / %d / %d'%(q,x,np.median(r[:,0]),np.median(r[:,1]),np.median(a),a.min(),a.max(),(a>=.25).sum(),((a>.1)&(a<.25)).sum(),(a<=.1).sum()))
