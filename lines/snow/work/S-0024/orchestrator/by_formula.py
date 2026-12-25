"""The decisive step of S-0024 without any fit, by one formula. Shares no code with worker or critic.
Kepler orbit, P to the perigee, Q along the velocity there: v = sqrt(GM/p) (-sin f, e + cos f),
gravity part GM/r = (GM/p)(1 + e cos f), own speed part v^2/2 = GM/r - GM/2a.
So V.v = V_P*(odd in f) + V_Q sqrt(GM/p) (e + cos f), and the part that looks like gravity is
k = 1 + V_Q / (e sqrt(GM/p)).  Taken from the printed table by the worker: angles of 1 Aug 2016, days of the clocks.
Precession of node and perigee from J2. Offset once a day, gaps and weights are left out."""
import numpy as np
from datetime import date
GM=398600.4418; a=27977.6; e=0.162; i=np.radians(49.85); eps=np.radians(23.44); J2=1.0826e-3; RE=6378.137
p=a*(1-e*e); u=np.sqrt(GM/p); n=np.sqrt(GM/a**3)
f=1.5*n*J2*(RE/p)**2*86400; dN=-f*np.cos(i); dw=f*(2-2.5*np.sin(i)**2)
def Q(day):
    N=np.radians(56.986)+dN*day; w=np.radians(52.408)+dw*day
    return np.array([-np.cos(N)*np.sin(w)-np.sin(N)*np.cos(w)*np.cos(i),-np.sin(N)*np.sin(w)+np.cos(N)*np.cos(w)*np.cos(i),np.cos(w)*np.sin(i)])
def V(day):   # Earth round the Sun, circle, equatorial axes; day 0 = 1 Aug 2016
    L=np.pi+2*np.pi*(day+(date(2016,8,1)-date(2016,3,20)).days)/365.25
    return 29.78*np.array([-np.sin(L),np.cos(L)*np.cos(eps),np.cos(L)*np.sin(eps)])
ra,de=np.radians(167.94),np.radians(-6.94); C=369.8*np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)])
print("speed of the orbit's swing e*sqrt(GM/p) = %.3f km/s ; Earth round the Sun 29.78 km/s ; largest possible |k-1| = %.0f"%(e*u,29.78/(e*u)))
S=[];T=[]
for nm,d0,d1 in (("clock 1",date(2015,1,11),date(2016,6,15)),("clock 3",date(2015,3,19),date(2015,11,4)),("clock 5",date(2016,7,3),date(2017,12,16))):
    D=np.arange((d0-date(2016,8,1)).days,(d1-date(2016,8,1)).days)
    s=np.array([1+V(d)@Q(d)/(e*u) for d in D]); c=np.array([1+(V(d)+C)@Q(d)/(e*u) for d in D]); S+=list(s); T+=list(c)
    print("%s  Sun: mean k %+.2f, days %+.0f to %+.0f ; cosmic background: mean k %+.0f"%(nm,s.mean(),s.min(),s.max(),c.mean()))
print("all days alike  Sun: %+.2f ; cosmic background: %+.0f ; Earth: +1 exactly"%(np.mean(S),np.mean(T)))
for t,b in (("Sun, beta 3e-7",3e-7),("Sun, beta 9.4e-5 (the page's own error)",9.4e-5)): print("%s: satellites miss alpha+beta by %.1e (their error 2.5e-5)"%(t,abs(np.mean(S)-1)*b))
print("cosmic, beta 2.2e-8: %.1e"%(abs(np.mean(T)-1)*2.2e-8))
