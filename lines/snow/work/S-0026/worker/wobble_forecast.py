"""Candidate A, forecast with INVENTED data only. Can the wobble rate k alone tell a standing day from a growing one?
k ~ w*(fm (a0/a)^3 + 1-fm). Both stories get the same free family of Moon paths a(t), since k is one number and day and Moon are two.
Story G (grows): closed sum of spin and Moon's orbit. Story S (stands): closed sum up to 0.6, day fixed 0.6..2.2, closed before.
Error sizes: 1.6 % (Meyers, Malinverno 2018, 2 sigma 2.72 of 85.79) for good rows, 4 % for others (assumed)."""
import numpy as np
from scipy.optimize import least_squares
G=6.674e-11;M=5.972e24;m=7.346e22;a0=3.844e8;w0=7.2921e-5;C=8.034e37;fm=.685
Lo=lambda a:M*m/(M+m)*np.sqrt(G*(M+m)*a*(1-.0549**2))*np.cos(np.radians(5.1)); Ls=C*w0
def moon(t,p):   # a/a0 = 1 - p0 t - p1 t^2 - p2 t^3, t in Gyr
    return a0*(1-sum(q*t**(i+1) for i,q in enumerate(p)))
def spin(t,p,stand):
    w=lambda s:w0+(Lo(a0)-Lo(moon(s,p)))/C
    if not stand: return w(t)
    lost=lambda s:(Lo(moon(.6,p))-Lo(moon(np.clip(s,.6,2.2),p)))/C
    return w(t)-lost(t)
def k(t,p,stand):
    a=moon(t,p); return 50.4*spin(t,p,stand)/w0*(fm*(a0/a)**3+1-fm)
true=np.array([.078,.004,0.])   # invented; gives rates of the printed size at 1.4 and 2.46
t=np.linspace(.3,2.5,12);e=np.where(np.arange(12)%2,.04,.016)
day=lambda t,p,s:24*w0/spin(t,p,s)
for s in (0,1): print("story","GS"[s],"day at .6,1.4,2.46 h:",np.round([day(x,true,s) for x in(.6,1.4,2.46)],2),"k:",np.round([k(x,true,s) for x in(.6,1.4,2.46)],1))
print("difference in k with the SAME Moon path, in errors, chi2 = %.1f"%np.sum(((k(t,true,1)-k(t,true,0))/(e*k(t,true,1)))**2))
def best(target,stand,n,prior=None):
    def r(q):
        p=np.r_[q,true[n:]]; x=(k(t,p,stand)-target)/(e*target)
        return np.r_[x,(moon(1.4,p)-moon(1.4,true))/a0/prior] if prior else x
    s=least_squares(r,true[:n]); return 2*s.cost,np.r_[s.x,true[n:]]
for n in (1,2,3):
    for ts in (1,0):
        c,p=best(k(t,true,ts),1-ts,n)
        print("truth %s, other story with %d free numbers for the Moon: chi2 = %.2f; Moon at 1.4 moves %.2f %%"%("GS"[ts],n,c,100*(moon(1.4,p)/moon(1.4,true)-1)))
for pr in (.002,.005,.01,.02):
    c,p=best(k(t,true,1),0,2,pr); print("truth S, Moon at 1.4 known to %.1f %% beforehand: chi2 = %.2f"%(100*pr,c))
