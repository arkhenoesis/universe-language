"""name_it.txt: made with the 2 h cut (W2=24 in power.py). name_it_first.txt: the same program with 1 h (W2=12).
How often is the right truth named, when we do not know the nuisances? INVENTED data only.
Each case: 4 years; the driven part, supply error, noise, size of the search step and a leak are drawn at random.
Rule fixed before the run: after-before > +0.15 ceiling; < -0.15 floor; between: no fixed end seen."""
import sys, numpy as np, power as w
from multiprocessing import Pool
KIND=w.KINDS+['no store, wind jumps start it']
def one(a):
    k,j=a; r=np.random.default_rng(50000+j*17+k); n=4*w.YR; P,z=w.wind(n,r)
    drv=r.uniform(.5,3); err=r.uniform(.2,.9); step=r.uniform(40,120); leak=r.uniform(0,.15); noise=r.uniform(15,60)
    q=np.maximum(P-leak,0)                       # a steady loss: the store sees less than we count
    if k<len(w.KINDS): ev=w.world(w.KINDS[k],q,z,r)
    else:
        d=np.zeros(n); d[6:]=P[6:]-P[:-6]; c=np.where((d>0.8)&(r.random(n)<.25))[0]; ev=[];l=-99
        for i in c:
            if i-l>=12: ev.append((i,1.2*P[i]*np.exp(.3*r.standard_normal()))); l=i
    b=w.bay(P,ev,r,drv)+noise*np.abs(w.ou(n,.4,r))
    rise=np.zeros(n); rise[:-3]=b[3:]-b[:-3]; f=[];l=-99
    for i in np.where(rise>step)[0]:
        if i-l<12 or i+24>=n: continue
        if b[i+3:i+9].mean()-b[i]<.8*step: continue
        f.append((i,b[i:i+18].max()-b[i])); l=i
    P2=P*np.exp(err*w.ou(n,1.5,r)); m=w.measure(P2,f,r)
    return k,m[0],m[3]
if __name__=='__main__':
    K=int(sys.argv[1])
    with Pool(4) as p: o=np.array(p.map(one,[(k,j) for k in range(len(KIND)) for j in range(K)]))
    print(f'{K} cases of 4 years for each truth; share named')
    print(f'{"truth":32s} used  ceiling none floor | after-before: 5%, middle, 95%')
    for k in range(len(KIND)):
        x=o[o[:,0]==k]; d=x[:,2]
        print(f'{KIND[k]:32s} {np.median(x[:,1]):5.0f} {np.mean(d>.15):6.2f} {np.mean(abs(d)<=.15):6.2f} {np.mean(d<-.15):6.2f} | '+' '.join(f'{v:+.2f}' for v in np.percentile(d,[5,50,95])))
