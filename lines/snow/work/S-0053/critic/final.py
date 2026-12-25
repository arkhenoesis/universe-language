"""The changed second forecast (sizes divided by the mean size after the same wait) beside the old one. Fresh worlds, 23 years, finder A at 100 nT.
Border set before this run: difference over 4 errors and outside/inside under 0.25, both finders. INVENTED data."""
import sys, numpy as np, worlds as W, second as Z
from multiprocessing import Pool
KS=['memory 2 h, luck','memory 4 h, luck','memory 4 h, saturating, luck','memory 4 h, wind jumps','memory 4 h, index starts it','memory 4 h, big dips last longer','memory 4 h, tired after an event','share 0.5','floor, luck','floor, northward turn','floor, weak measure']
def one(a):
    k,seed=a; d=W.make(k,seed,23); out=[KS.index(k)]
    for ev in (W.ruleA(d['b'],100),W.ruleB(d['b'])):
        _,f=Z.first(d['Q'],d['bad'],ev); out.append(f[1]-f[0]+f[3]-f[2])
        for e in (False,True): r=Z.reset(d['Q'],d['bad'],ev,d['b'],even=e); out+=[r[0],r[2]/r[0],r[4]/r[5],r[2]/r[3]]
    return out
if __name__=='__main__':
    with Pool(4) as p: o=np.array(p.map(one,[(k,s) for s in range(8000,8012) for k in KS],chunksize=1))
    np.save(sys.argv[1],o); q=lambda a:' '.join(f'{v:+.2f}' for v in np.percentile(a,[10,50,90]))
    print('floor by first forecast, both finders | second passed old, new | both passed old, new | new ratio A, B 10,50,90 % | "memory" (ratio over 0.5 and outside over 3 errors, both finders)')
    for i,k in enumerate(KS):
        x=o[o[:,0]==i]; fl=(x[:,1]<-.24)&(x[:,10]<-.24); P=[]
        for c in (2,6): P.append(np.all([(x[:,c+j]>0)&(x[:,c+j+1]<.25)&(x[:,c+j+2]>4) for j in (0,9)],0))
        me=np.all([(x[:,6+j+1]>.5)&(x[:,6+j+3]>3) for j in (0,9)],0)
        print(f'{k:34s} {fl.mean():.2f} | {P[0].mean():.2f} {P[1].mean():.2f} | {(fl&P[0]).mean():.2f} {(fl&P[1]).mean():.2f} | {q(x[:,7])} , {q(x[:,16])} | {me.mean():.2f}')
