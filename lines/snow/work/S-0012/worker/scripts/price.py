# Price list: how many jumps until the arrow stands out by 3 errors (n = 18/arrow of pairs, best possible use of the record).
from bit import *
from scipy.optimize import differential_evolution
from scipy.stats import binom
import time
def ap(m,n):
    s,ws,t,wt,a,b=pair(m,n);return .5*(np.outer(ws,wt)*(a-b)*np.log(a/b)).sum()
print("1. one hidden bit, products of the rates fixed, drive per loop fixed: no price")
u=np.array([2.,1]);d=np.array([2.,1]);k0=np.array([[1.,6],[4,1]])
for s in(.01,.1,1,10,100,1000):m=M(u,d,s*k0);a=arrow_pair(m);print("   hidden flips x %6g: drive %.2f kT per loop, loops per jump %.4f, heat per jump %.4f, product difference %.2f, jumps needed %.1e"%(s,abs(m.A),abs(m.J)/(2*m.F),m.heat,abs(m.rel),18/a))
print("   the same with the heat per jump held and a stronger drive (loop slower): k = s [[1,K],[K,1]], s chosen so that heat per jump = 0.2")
for K in(5.,1e2,1e4,1e6,1e8):
    lo,hi=1e-12,1.
    for _ in range(80):
        s=np.sqrt(lo*hi);h=M(u,d,s*np.array([[1,K],[K,1]])).heat;lo,hi=(s,hi) if h<.2 else (lo,s)
    m=M(u,d,s*np.array([[1,K],[K,1]]));print("   K %.0e: drive %.1f kT, loops per jump %.4f, heat %.3f, jumps needed %.1e"%(K,abs(m.A),abs(m.J)/(2*m.F),m.heat,18/arrow_pair(m)))
print("2. one hidden bit, largest / smallest of all 8 rates at most R, products differ by a share of at least q of their mean, drive at least A kT per loop.\n   worst case and middle (random rates in the box) of the jumps needed")
r=np.random.default_rng(3);t0=time.time()
def build(v,R):e=np.exp(v*np.log(R));return M(e[:2],e[2:4],e[4:].reshape(2,2))
for R in(10.,100.,1000.):
    V=[build(r.random(8),R) for _ in range(2500 if R<1000 else 2500)]
    for q in(.2,1.):
        for A in(1.,5.,20.):
            if A>4*np.log(R):print("   R %5g q %.1f A %4g: such a drive does not fit into the box"%(R,q,A));continue
            def cost(v):
                m=build(v,R);pen=max(0,A-abs(m.A))+5*max(0,q-abs(m.rel))
                return 10*pen+(np.log(max(ap(m,36),1e-300)) if pen<.3 else 0)
            z=differential_evolution(cost,[(0,1)]*8,maxiter=70,popsize=7,seed=1,tol=1e-6,polish=False);m=build(z.x,R)
            S=[18/arrow_pair(b) for b in V if abs(b.A)>=A and abs(b.rel)>=q]
            print("   R %5g q %.1f A %4g: worst found %.0e (A %.1f q %.2f loops per jump %.1e) | middle %s (%d machines)"%(R,q,A,18/arrow_pair(m),abs(m.A),abs(m.rel),abs(m.J)/2/m.F,"%.0e"%np.median(S) if len(S)>20 else "-",len(S)),"%.0fs"%(time.time()-t0),flush=True)
print("3. visible loop, every loop pays the full drive (ratio e^A): loops needed, exact binomial")
from math import exp
def loops(A,miss=.0013,power=.5):
    p=1/(1+exp(-A))
    for N in range(1,20000):                                             # one-sided 3 errors against balance, reached with chance >= power
        c=binom.isf(miss,N,.5)+1                                         # least count that stands out
        if c<=N and binom.sf(c-1,N,p)>=power:return N
def shut_out(A,miss=.0013):
    p=1/(1+exp(-A))
    for N in range(2,20000,2):                                           # an even split of N loops shuts out the drive A at 3 errors
        if binom.cdf(N//2,N,p)<miss:return N
for A in(.25,.5,1,1.88,2.73,5,20):print("   A = %5.2f kT: arrow seen (even chance / 9 in 10): %s / %s loops; an even split shuts out this drive from %s loops on"%(A,loops(A),loops(A,power=.9),shut_out(A)))
RT=8.314*.295
for dr,a,b in((6.7,106,7),(4.6,8,9)):
    A=dr/RT;p=1/(1+np.exp(-A));N=a+b;print("   ClC-0, drive %.1f kJ/mol = %.2f kT, %d loops, %d in the driven direction: chance of so few with full pay %.1e; share that fits best %.2f; arrow seen beforehand with chance %.2f"%(dr,A,N,a,binom.cdf(a,N,p),a/N,binom.sf(binom.isf(.0013,N,.5),N,p)))
