#!/usr/bin/env python3
"""Same question with printed orbits and printed days of the clocks; then the linear algebra of the claims.
Orbits: two printed sets of angles (epochs 1 Aug 2016 and, by my memory of the table, 21 Nov 2016).
Days: table I of Herrmann and others 2018. No measured clock data."""
from datetime import date
import numpy as np
from frame import *
D=np.degrees; Rr=np.radians
n=np.sqrt(GM/a0**3); f=1.5*n*J2*(RE/(a0*(1-e0**2)))**2; dn=-f*np.cos(inc)*DAY; dw=f*(2-2.5*np.sin(inc)**2)*DAY
print("angles between the printed epochs: node %.2f (printed -4.47), perigee %.2f (printed +3.79) degrees"%(D(dn)*112,D(dw)*112))
ref=date(2016,8,1); NODE,PERI=56.986,52.408
M0={"0201":35.226,"0202":215.226}
clocks=[("clock 1, 0201","0201",date(2015,1,11),date(2016,6,15)),("clock 3, 0202","0202",date(2015,3,19),date(2015,11,4)),("clock 5, 0202","0202",date(2016,7,3),date(2017,12,16))]
def season(d): return 2*np.pi*(d-date(2016,3,20)).days/365.25+np.pi   # Earth's place seen from the Sun
def make(d0,d1,frame,k=144):
    g=(d0-ref).days; days=(d1-d0).days
    return rows(Rr(NODE)+dn*g,Rr(PERI)+dw*g,season(d0),days=days,k=k,frame=frame)
def daily(T,B,k): T=T.reshape(-1,k);B=B.reshape(-1,k); return (T*B).sum(1)/(T*T).sum(1)
for fr,nm in (("E","EARTH"),("S","SUN"),("C","COSMIC BACKGROUND")):
    print("\n"+nm); tt=tb=0
    for name,sat,d0,d1 in clocks:
        T,A,B=make(d0,d1,fr); d=daily(T,B,144); tt+=T@T; tb+=T@B
        print("  %s %4d days: factor before beta %+8.2f ; single days from %+.0f to %+.0f"%(name,(d1-d0).days,(T@B)/(T@T),d.min(),d.max()))
    print("  the three clocks in one fit: %+.2f"%(tb/tt))
T,A,B=make(*clocks[2][2:],"S"); d=daily(T,B,144)/2   # /2: their daily number scales gravity AND speed part together
print("\nSun frame, clock 5: swing of the printed daily number (gravity and speed scaled together), half range %.1f times beta"%((d.max()-d.min())/2))
for b in (9.4e-5,2.4e-4): print("   beta = %.1e -> +-%.4f   (the axis of their figure 2 ends at 0.002; the points of clock 5 stay within about 0.0003, by eye)"%(b,b*(d.max()-d.min())/2))
print("\nTHE PAGE'S SUM (Earth frame)")
s,es,a,ea=0.19,2.48,1.4,9.1
b=s-a; eb=np.hypot(es,ea); k=np.sqrt(-2*np.log(.05))
print("alpha %.1f +- %.1f, beta %.2f +- %.2f, correlation %.3f; 95%% joint: %.1f and %.1f (all e-5)"%(a,ea,b,eb,-ea/eb,abs(a)+k*ea,abs(b)+k*eb))
print("if beta is known to be about 0 from other tests: alpha = %.2f +- %.2f, together with the tower %.2f +- %.2f"%(s,es,(s/es**2+a/ea**2)/(1/es**2+1/ea**2),(1/es**2+1/ea**2)**-.5))
print("\nWHO REACHES beta OF STRONTIUM? unknowns aH bH aSr bSr aCs bCs; rows: satellites(H), tower(Sr), year Sr-Cs, year H-Cs")
def known(M,i):
    u=np.zeros(M.shape[1]); u[i]=1; return np.linalg.matrix_rank(np.vstack([M,u]),tol=1e-9)==np.linalg.matrix_rank(M,tol=1e-9)
names="aH bH aSr bSr aCs bCs".split()
kap=tb=None
T,A,B=make(*clocks[2][2:],"S"); kap=(T@B)/(T@T)
for nm,g,y in (("as the page adds them (two frames mixed)",1.0,1.0),("Earth frame everywhere",1.0,0.0),("Sun frame everywhere, clock 5",kap,1.0)):
    M=np.array([[1,g,0,0,0,0],[0,0,1,0,0,0],[0,0,1,y,-1,-y],[1,y,0,0,-1,-y]],float)
    print("  %-42s fixed: %s"%(nm," ".join(x for i,x in enumerate(names) if known(M,i)) ))
lat=lambda x:np.cos(np.radians(x))**2
print("\nstrontium clocks on the geoid, Paris (48.8) and Braunschweig (52.3): speed part differs by %.1e"%((7.292115e-5*6.371e6)**2/2/c**2*(lat(48.8)-lat(52.3))))
