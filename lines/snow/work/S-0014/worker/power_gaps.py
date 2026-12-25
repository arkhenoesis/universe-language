# What if quakes between 3 and 4 are partly unlisted, as the yearly counts of New Zealand suggest? Same rule. Invented lists only.
# Listed per year (digger, table 5): 1,931 of size 3-4 and 669 from 4 up. With one slope 2.4 (ten times fewer per unit) about 6,700 of size 3-4 are expected.
import numpy as np, power as p
from multiprocessing import Pool
def job(z):
    w,name,s=z; law=p.LAWS[name]; t,m,x,q,r=p.lists(s,w,law)
    k=r.random(len(t))<np.minimum(1,10**(.8*(m-4))); t,m,x=t[k],m[k],x[k]
    i,j=p.link(t,m,x); cell=(x[j]//100)@np.array([100,1]); return (w,name),(len(t),len(j),*p.stats(m[j],m[i],cell,r,law))
if __name__=='__main__':
    W=('one slope','no bend','bend')
    with Pool(4) as P: R=P.map(job,[(w,l,s) for l in p.LAWS for w in W for s in range(16)])
    for l in p.LAWS:
        print('LAW',l)
        for w in W:
            a=np.array([v for k,v in R if k==(w,l)]); print('  %-10s listed %5.0f  pairs %4.0f  T(4000) %.1f  B %.4f (error for these pairs %.4f)'%(w,a[:,0].mean(),a[:,1].mean(),(a[:,2]*np.sqrt(4000/a[:,1])).mean(),a[:,3].mean(),(a[:,4]/np.sqrt(a[:,1])).mean()))
