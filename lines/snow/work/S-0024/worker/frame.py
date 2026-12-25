#!/usr/bin/env python3
"""What does an eccentric-orbit clock fit measure if speed is counted from the Earth, the Sun or the cosmic background?
Law: rate anomaly = -(alpha*U + beta*K)/c^2, K = |v|^2/2 in ONE chosen frame, U = all potentials.
Invented orbits only; no measured data. Phase = integral of the rate, one free offset and drift per day."""
import os
os.environ.setdefault("OMP_NUM_THREADS","4"); os.environ.setdefault("OPENBLAS_NUM_THREADS","4")
import numpy as np
c=299792458.0; GM=3.986004418e14; GMs=1.32712440018e20; AU=1.495978707e11; J2=1.08263e-3; RE=6378137.0
a0=27977.6e3; e0=0.162; inc=np.radians(49.85); DAY=86400.0; EPS=np.radians(23.4393)
def R3(t): return np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1]])
def R1(t): return np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]])
def orbit(t,node,peri,e=e0,a=a0):
    n=np.sqrt(GM/a**3); p=a*(1-e*e)
    f=1.5*n*J2*(RE/p)**2
    dn=-f*np.cos(inc); dw=f*(2-2.5*np.sin(inc)**2)
    M=n*t; E=M.copy()
    for _ in range(40): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    r=a*(1-e*np.cos(E)); s=np.sqrt(1-e*e)
    x=a*(np.cos(E)-e); y=a*s*np.sin(E); vx=-n*a*a/r*np.sin(E); vy=n*a*a/r*s*np.cos(E)
    N=node+dn*t; w=peri+dw*t
    P=np.array([np.cos(N)*np.cos(w)-np.sin(N)*np.sin(w)*np.cos(inc), np.sin(N)*np.cos(w)+np.cos(N)*np.sin(w)*np.cos(inc), np.sin(w)*np.sin(inc)])
    Q=np.array([-np.cos(N)*np.sin(w)-np.sin(N)*np.cos(w)*np.cos(inc), -np.sin(N)*np.sin(w)+np.cos(N)*np.cos(w)*np.cos(inc), np.cos(w)*np.sin(inc)])
    return P*x+Q*y, P*vx+Q*vy, r
def earth(t,l0):
    """circular year; Sun-to-Earth vector, speed (equatorial axes)"""
    w=np.sqrt(GMs/AU**3); L=l0+w*t; X=R1(EPS)
    return X@(AU*np.array([np.cos(L),np.sin(L),0*L])), X@(AU*w*np.array([-np.sin(L),np.cos(L),0*L]))
# speed of the Sun against the cosmic background: 369.82 km/s to RA 167.94, Dec -6.94 deg
ra,de=np.radians([167.94,-6.94]); W=369.82e3*np.array([np.cos(ra)*np.cos(de),np.sin(ra)*np.cos(de),np.sin(de)])
def clean(y,k):
    """remove offset and drift per day; k points a day"""
    Y=y.reshape(-1,k); x=np.arange(k)-(k-1)/2
    Y=Y-Y.mean(1,keepdims=True); return (Y-np.outer(Y@x/(x@x),x)).ravel()
def rows(node,peri,l0,days=1008,k=144,e=e0,frame="E",speed=1.0):
    dt=DAY/k; t=(np.arange(days*k)+0.5)*dt
    r,v,rr=orbit(t,node,peri,e)
    UE=GM/rr; Ka=(v*v).sum(0)/2; UA=UE.copy()
    if frame!="E":
        X,V=earth(t,l0); V=V*speed
        # potential of the Sun at the satellite minus at the Earth's centre; K in the moving frame minus the common part
        UA=UA+speed*(GMs/np.sqrt(((X+r)**2).sum(0))-GMs/AU)
        if frame=="C": V=V+W[:,None]
        Ka=Ka+(V*v).sum(0)
    cum=lambda f: clean(np.cumsum(f-f.mean())*dt/c**2,k)
    return cum(UE),cum(UA),cum(Ka)
def factors(*q,**kw):
    T,A,B=rows(*q,**kw); return (T@A)/(T@T),(T@B)/(T@T),T,A,B
if __name__=="__main__":
    q=(np.radians(52.5),np.radians(56.2),0.0)
    print("TESTS")
    f=factors(*q,frame="E"); print("Earth frame: factor of alpha %.6f, of beta %.6f (must be 1, 1)"%f[:2])
    f=factors(*q,frame="S",speed=0.0); print("Sun frame, Earth's speed set to 0: %.6f %.6f (must be 1, 1)"%f[:2])
    T,A,B=rows(*q,e=1e-9,frame="E"); print("circular orbit, Earth frame: rms of signal %.1e s (must be about 0)"%B.std())
    T,A,B=rows(*q,frame="S"); s=np.linalg.lstsq(np.c_[A,B],3e-5*A-7e-5*B,rcond=None)[0]; print("planted 3e-5, -7e-5; found",s)
    T,_,_=rows(*q); print("size: potential template, half range %.0f ns (record: about 190)"%(1e9*(T.max()-T.min())/2))
    rng=np.random.default_rng(24)
    for fr,name in (("S","SUN"),("C","COSMIC BACKGROUND")):
        F=[]; G=[]; S=[]; Z=[]
        for i in range(120):
            node,peri,l0=rng.uniform(0,2*np.pi,3)
            x=factors(node,peri,l0,frame=fr,k=72); F.append(x[1]); G.append(x[0])
            T,A,B=x[2:]; sig=2.48e-5*np.sqrt(T@T)          # white noise that gives the printed error for one parameter
            C=np.linalg.inv(np.array([[A@A,A@B],[A@B,B@B]]))*sig**2; S.append(np.sqrt(np.diag(C))); Z.append(B.std()/T.std())
        F,G,S,Z=map(np.array,(F,G,S,Z)); pc=lambda x:"%.3g / %.3g / %.3g"%tuple(np.percentile(x,[5,50,95]))
        print(f"\n{name}: 120 random directions of orbit and season, 1008 days (5 / 50 / 95 percent)")
        print(" factor before alpha:",pc(G)); print(" factor before beta :",pc(F),"  size of it:",pc(abs(F)))
        print(" share with factor in 0.9..1.1: %.3f"%np.mean(abs(F-1)<.1))
        print(" size of the beta signal / alpha signal:",pc(Z))
        print(" both fitted at once, error alpha:",pc(S[:,0]),"  beta:",pc(S[:,1]))
    print("\nSun frame, single stretches of 90 days, orbit as remembered (node 52.5, perigee 56.2):")
    print(" ".join("%+.0f"%factors(*q[:2],l,days=90,frame="S")[1] for l in np.arange(0,2*np.pi,np.pi/6)))
    print("same orbit, 1008 days, by season of the start:")
    print(" ".join("%+.1f"%factors(*q[:2],l,frame="S",k=72)[1] for l in np.arange(0,2*np.pi,np.pi/6)))
