"""Own rebuild of clm-kaa9hh5y. No file read. Field phi in the unit of Damour and Donoghue 2010: L = [R - 2 (d phi)^2]/(16 pi G),
d ln k = d * d phi, eta(Ti,Pt) = d^2 (Q_Ti - Q_Pt) Q_Earth, energy in the gradient Omega = (phi per c/H0)^2/3.
Charges: their eqs. 73-76. eta = (-1.5 +- 2.3 +- 1.5)e-15 (Touboul and others 2022, abstract). Cassini gamma-1 = (2.1 +- 2.3)e-5.
Quadrupole seen 299 muK^2: from clm-yjfb8fjv. Expected 1100 muK^2 (from memory), and 1.5 times that."""
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.stats import ncx2, chi2
Om,Or=.3158,9.2e-5; OL=1-Om-Or; T0=2.7255e6
E=lambda a:np.sqrt(Om/a**3+Or/a**4+OL)
print("== 1. sky: lopsided growth K, and how steep the field may be")
def K(z):   # b'' + 3 H b' = 4 H0^2 Omega / a^2 along the gradient, at rest at the start
    inner=lambda a:quad(lambda x:4/E(x),1/(1+z),a)[0]          # integral of a^3 * 4/a^2 dt = 4 da/E
    return quad(lambda a:inner(a)/a**4/E(a),1/(1+z),1,limit=200)[0]
print("K from z=3.61: %.2f, from 1090: %.2f (clm-xruuv3sv: 2.30, 3.99)"%(K(3.6077),K(1090)))
def omega(seen,th,p=.0228):      # five Gaussian parts of the ordinary sky plus the push; seen value would be this low in a share p
    nc=brentq(lambda n:ncx2.cdf(5*seen/th,5,n)-p,1e-6,500); return np.sqrt(nc*th/5/(12/25))/(K(3.6077)*T0)
rng=np.random.default_rng(1); x=(rng.normal(size=(200000,5))**2).sum(1)
print("test, no push: chance of 299 or less: %.4f by draw, %.4f by formula"%((x<5*299/1100).mean(),chi2.cdf(5*299/1100,5)))
o=omega(299,1100); print("all five parts, seen 299, expected 1100: Omega < %.2e, phi per c/H0 < %.2e"%(o,np.sqrt(3*o)))
C=lambda D:2*np.pi*D/6
def worst(seen,th):  # after the first run: the whole seen quadrupole points along the push, and the ordinary part cancels 2 errors more
    return (np.sqrt(5*C(seen))+2*np.sqrt(C(th)))/(np.sqrt(4*np.pi/5)*T0)/K(3.6077)
for seen,th in ((299,1100),(299,1650),(226,1650),(1100,1650)):
    o=worst(seen,th); print("worst direction, seen %d, expected %d: Omega < %.2e, phi per c/H0 < %.2e"%(seen,th,o,np.sqrt(3*o)))
om=worst(299,1650); g=np.sqrt(3*om)
print("\n== 2. fall: how strong the coupling here may be; 3. the caps")
Q={'fine-structure':lambda Z,A:(-1.4+8.2*Z/A+7.7*Z*(Z-1)/A**(4/3))*1e-4,'electron mass':lambda Z,A:5.5e-4*Z/A,
   'light quark mass':lambda Z,A:.093-.036/A**(1/3)-.02*(A-2*Z)**2/A**2-1.4e-4*Z*(Z-1)/A**(4/3)}
earth=((26,55.85,.32),(8,16.,.30),(14,28.09,.16),(12,24.31,.15),(28,58.69,.018),(20,40.08,.015),(13,26.98,.014)) # rough mass shares, memory
page={'fine-structure':(7.2e-7,1.1e-6),'electron mass':(6.9e-6,1.0e-5),'light quark mass':(5.7e-8,8.5e-8),'all masses':(2.1e-5,3.2e-5)}
err=np.hypot(2.3,1.5); d={}
for k,q in Q.items():
    Ti=.9*q(22,47.87)+.06*q(13,26.98)+.04*q(23,50.94); Pt=.9*q(78,195.1)+.1*q(45,102.9)
    qe=sum(w*q(Z,A) for Z,A,w in earth)/sum(w for *_,w in earth); s=np.sign(Ti-Pt); room=(s*-1.5+2*err)*1e-15
    d[k]=np.sqrt(room/abs(Ti-Pt)/qe); print("%-17s sign of effect %+d, room %.1e, Earth charge %.2e, coupling < %.2e, cap %.1e (page %.1e)"%(k,s,room,qe,d[k],d[k]*g,page[k][0]))
d['all masses']=np.sqrt((2*2.3-2.1)*1e-5/2); print("all masses        coupling < %.2e, cap %.1e (page %.1e)"%(d['all masses'],d['all masses']*g,page['all masses'][0]))
dist=lambda z:quad(lambda x:1/E(1/(1+x)),0,z)[0]; z15=brentq(lambda z:dist(z)-1.5,.1,20); print("distance 1.5 c/H0 is redshift %.2f"%z15)
print("\n== 4. place: the coupling may differ out there. ln k = s phi + b phi^2/2, s = page's limit here, field runs +-r out to 1.5 c/H0")
gp=6e-3; r=1.5*gp
for k,(c1,c2) in page.items():
    s=c1/gp; print("%-17s"%k,end='')
    for p in (None,1,.5,.2,.05):       # p = share of places in the region where the coupling is as small as s
        b=0 if p is None else s/(p*r); print(" | %s b=%.1e change %.1e (%.1f x)"%('straight' if p is None else 'share %.2f'%p,b,s*r+b*r*r/2,(s*r+b*r*r/2)/(s*r)),end='')
    print()
print("\n== 5. time: the field that pulls on all masses is pushed by them")
def roll(al,z0,omd=Om,ol=OL,orr=Or,z1=None):
    e=lambda N:np.sqrt(omd*np.exp(-3*N)+orr*np.exp(-4*N)+ol)
    f=lambda N,y:[y[1],-(3+(-3*omd*np.exp(-3*N)-4*orr*np.exp(-4*N))/2/e(N)**2)*y[1]-1.5*src*np.exp(-3*N)/e(N)**2*al]
    src=omd; s=solve_ivp(f,[-np.log(1+z0),0],[0,0],rtol=1e-9,atol=1e-14,dense_output=True); return s.sol
t=roll(1.,1e6,1.,0.,0.); print("test, matter only: field per e-fold %.4f (must be -1)"%t(0)[1])
al=d['all masses']
for name,z0 in (("since long ago",1e5),("at rest until z=3.61",3.6077)):
    y=roll(al,z0); dt=al*(y(-np.log(1+z15))[0]-y(0)[0]); print("%s: masses were larger at z=%.1f by %.1e; page's cap for the straight gradient 3.2e-5; sum %.1e (%.2f x)"%(name,z15,dt,dt+3.2e-5,1+dt/3.2e-5))
for k in ('fine-structure','light quark mass'): print("%s: the same push is below %.0e of its cap"%(k,2*d[k]**2*.1/page[k][1]))
print("\n== 6. place again, by draw: our place anywhere within +-r of the point of no coupling; bend b = s/(p r); r = 1, s = 1")
x=np.abs(rng.uniform(-1,1,400000))
for p in (1,.5,1/2.4,1/3,.2,.05):
    ok=x<=p; f=(x/p+.5/p)[ok]
    print("p %.2f: places that pass the test here %.2f, change there over page's %.1f to %.1f, places that pass here AND exceed 1.2: %.2f"%(p,ok.mean(),f.min(),f.max(),(ok&(x/p+.5/p>1.2)).mean()))
