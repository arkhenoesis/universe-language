"""Law learned from the film. Same worker program, two starts: 'blind' (as in learned.py) and 'true' (round 1 learns with the true path in it; after that the
truth is taken away). Which end leaves less in the nine? 'corner' = share of moments with the found path outside the grid of the search."""
from tools36 import *
rng=np.random.default_rng(int(args[0]) if args else 3602); B=int(args[1]) if len(args)>1 else 4
print('kind | start | per film: place error mm / b / leftover of the nine middle, rms mm/s^2 / corner')
for name,a in (('body',dict()),('glider',dict(b=0.)),('glider, weak trap',dict(b=0.,w=.7))):
    X,_=film(B,rng,pair=.1,**a); better=0
    for st in ('blind','true'):
        o=[]
        for j in range(B):
            Y=X[:,j]; P=Y[:,:-1]+np.random.default_rng(j).normal(0,.003,Y[:,:-1].shape); h=Y[:,-1].copy() if st=='true' else None
            for q in range(4 if st=='true' else 3):
                R,c=learn(P,h); push=lambda e,c=c:sum(x*g for x,g in zip(c,basis(e))); k.push=push; h=k.find(P,rng,R); l,b=k.judge(Y,h,P); m=misfit(P,R,h,push)
            k.push=true; o.append('%.2f/%+.2f/%.0f,%.0f/%.2f'%(np.median(np.hypot(*(h-Y[:,-1]).T)),b,*m,(np.abs(h).max(1)>3.2).mean()))
        print('%-18s| %-5s | %s'%(name,st,'  '.join(o)),flush=True)
