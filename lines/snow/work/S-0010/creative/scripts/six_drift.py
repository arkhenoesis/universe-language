# The hidden six, now pulling each other: central mass 1 at the watchers, six bodies of mass mu on circles of radius 1. How many rounds until their
# tide at the centre reaches a tenth of the tide of ONE of them? Frame of the central body (its own acceleration taken out).
import numpy as np
from scipy.integrate import solve_ivp
P=[(0,1,.3),(1,2,.8),(2,0,1.2)];e=np.eye(3);o=~np.eye(6,dtype=bool)
def start(f):
    X=[];V=[]
    for (i,j,_),g in zip(P,f):
        for k in(0,1):a=g+k*np.pi/2;X.append(e[i]*np.cos(a)+e[j]*np.sin(a));V.append(-e[i]*np.sin(a)+e[j]*np.cos(a))
    return np.r_[np.ravel(X),np.ravel(V)]
def rhs(t,y,mu):
    x=y[:18].reshape(6,3);r3=np.linalg.norm(x,axis=1)[:,None]**3;d=x[None]-x[:,None];q=(np.linalg.norm(d,axis=2)+np.eye(6))**3
    a=-(1+mu)*x/r3-mu*((x/r3).sum(0)-x/r3)+mu*(d/q[...,None]).sum(1);return np.r_[y[18:],a.ravel()]
def tide(y):x=y[:18].reshape(6,3);r=np.linalg.norm(x,axis=1);n=x/r[:,None];return np.linalg.norm(3*np.einsum('i,ij,ik',r**-3,n,n)-np.eye(3)*(r**-3).sum())/np.sqrt(6)
def ev(t,y,mu):return tide(y)-.1
ev.terminal=True
# Equal phases are left out: there bodies meet on the axes. "even steps": phases 30 degrees apart. I hoped
# that the mean push along the way is then zero and the drift slower. Wrong: a quarter turn does not carry a pair into itself, so the symmetry is missing.
# Seen: the time falls like 1/sqrt(mu) in all four cases, as it must when a steady small push along the way adds up.
h=np.pi/6
for name,f in(("any phases   ",(.3,.8,1.2)),("other phases ",(.1,.7,1.0)),("even steps   ",(.1,.1+h,.1+2*h)),("even, reverse",(.1,.1+2*h,.1+h))):
    for mu in(1e-2,1e-3,1e-4,1e-5):
        s=solve_ivp(rhs,(0,2*np.pi*300),start(f),args=(mu,),events=ev,rtol=1e-8,atol=1e-10,max_step=.5);print(name,"mu %.0e: tide at start %.1e, a tenth after %s rounds"%(mu,tide(start(f)),"%.2f"%(s.t[-1]/2/np.pi)if s.status==1 else "more than 300"),flush=True)
