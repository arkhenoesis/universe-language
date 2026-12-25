"""Both cuts together (1 h after onset cut out, and 2 h). INVENTED data, 10 years a case, nuisances drawn at random.
Odd cases set the borders, even cases test them. Also: the true looseness F = var(level at start)/(var(start)+var(end))."""
import numpy as np, power as w
from multiprocessing import Pool
KIND=w.KINDS+['no store, wind jumps start it']
def one(a):
    k,j=a; r=np.random.default_rng(900000+j*17+k); n=10*w.YR; P,z=w.wind(n,r)
    drv=r.uniform(.5,3); err=r.uniform(.2,.9); step=r.uniform(40,120); leak=r.uniform(0,.15); noise=r.uniform(15,60)
    q=np.maximum(P-leak,0); F=np.nan
    if k<len(w.KINDS):
        ev=w.world(w.KINDS[k],q,z,r)
        if k<5:
            i=np.array([e[0] for e in ev]); s=np.array([e[1] for e in ev]); st=np.cumsum(q*w.DT)[i]-np.r_[0,np.cumsum(s)[:-1]]
            en=st-s; F=st.var()/(st.var()+en.var())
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
    P2=P*np.exp(err*w.ou(n,1.5,r)); out=[k,j,F]
    for c in (12,24):
        w.W2=c; m=w.measure(P2,f,np.random.default_rng(j)); out+=[m[0],m[3]]
    return out
if __name__=='__main__':
    with Pool(4) as p: o=np.array(p.map(one,[(k,j) for k in range(7) for j in range(60)]))
    odd=o[:,1]%2==1; S=o[:,4]+o[:,6]          # sum of both cuts
    grp=np.array([0,0,2,2,1,1,1])[o[:,0].astype(int)]
    best=max(((min(np.mean(S[odd&(grp==0)]>a),np.mean(S[odd&(grp==2)]<b),np.mean((S[odd&(grp==1)]<=a)&(S[odd&(grp==1)]>=b))),a,b) for a in np.arange(0,.6,.02) for b in np.arange(-.6,0,.02)))
    _,a,b=best; print(f'borders from odd cases: ceiling if sum > {a:+.2f}, floor if sum < {b:+.2f}; tested on even cases')
    for k in range(7):
        x=o[(o[:,0]==k)&~odd]; s=x[:,4]+x[:,6]
        print(f'{KIND[k]:32s} F {np.median(x[:,2]):4.2f} used {np.median(x[:,3]):6.0f}/{np.median(x[:,5]):5.0f} cut1 {np.median(x[:,4]):+.2f} cut2 {np.median(x[:,6]):+.2f} | ceiling {np.mean(s>a):.2f} none {np.mean((s<=a)&(s>=b)):.2f} floor {np.mean(s<b):.2f}')
