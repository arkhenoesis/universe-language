"""S-0036: can the next step end either way? The same invented films; now the law of the nine that the finder uses gets worse and worse.
Trial rule: answer b at least 0.25 -> 'body'; at most 0.10 -> 'no answer'; between -> 'open'.  Usage: both_ways.py FILMS"""
import sys; import kill_step as k, numpy as np
rng=np.random.default_rng(37); films={x:k.film(x,rng) for x in('body','heavy','glider','wander')}
print('fault of each pair push | kind | place error mm | own law left mm/s^2 | b: median (smallest to largest) | body / open / no answer')
for fault in(.1,.2,.4):
    k.FAULT=fault
    for x,F in films.items():
        r=[]
        for b in range(k.B):
            X=F[:,b]; P=X[:,:-1]+rng.normal(0,.003,X[:,:-1].shape); h=k.find(P,rng); l,a=k.judge(X,h,P); r.append((np.median(np.hypot(*(h-X[:,-1]).T)),l,a))
        r=np.array(r); a=r[:,2]; print('%.0f%% | %-7s| %.2f | %.0f | %+.2f (%+.2f to %+.2f) | %d / %d / %d'%(100*fault,x,np.median(r[:,0]),np.median(r[:,1]),np.median(a),a.min(),a.max(),(a>=.25).sum(),((a>.1)&(a<.25)).sum(),(a<=.1).sum()),flush=True)
