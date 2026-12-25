#!/usr/bin/env python3
"""Critic's own check, written without the worker's program. Invented orbits only.
Clock phase anomaly = -(1/c^2) * integral(alpha*U + beta*K). Orbits are integrated in time (RK4), not taken from formulas.
New here: the ground clock moves too; two other fit models; the tower; the year; the geoid."""
import os
os.environ.setdefault("OMP_NUM_THREADS","2")
import numpy as np
c=299792458.; GM=3.986004418e14; GMs=1.32712440018e20; AU=1.495978707e11
J2=1.08263e-3; RE=6378137.; Om=7.292115e-5; eps=np.radians(23.4393)
a0,e0,inc=27977.6e3,0.162,np.radians(49.85); DAY=86400.; dt=300.; k=int(DAY/dt)
def acc(r):
    x,y,z=r; R2=x*x+y*y+z*z; R=np.sqrt(R2); q=1.5*J2*RE**2/R2; s=5*z*z/R2
    return -GM/R**3*np.array([x*(1+q*(1-s)),y*(1+q*(1-s)),z*(1+q*(3-s))])
def pot(r):
    R=np.sqrt((r*r).sum(0)); return GM/R*(1-J2*(RE/R)**2*(1.5*(r[2]/R)**2-.5))
def orbit(node,peri,M,days):
    E=M
    for _ in range(60): E=M+e0*np.sin(E)
    b=np.sqrt(1-e0**2); n=np.sqrt(GM/a0**3); w=1-e0*np.cos(E)
    p=np.array([a0*(np.cos(E)-e0),a0*b*np.sin(E),0]); v=np.array([-a0*n*np.sin(E)/w,a0*n*b*np.cos(E)/w,0])
    Rz=lambda t:np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1]])
    Rx=np.array([[1,0,0],[0,np.cos(inc),-np.sin(inc)],[0,np.sin(inc),np.cos(inc)]])
    Q=Rz(node)@Rx@Rz(peri); r,v=Q@p,Q@v; N=days*k; X=np.empty((3,N)); W=np.empty((3,N))
    for i in range(N):
        X[:,i]=r; W[:,i]=v
        k1,l1=v,acc(r); k2,l2=v+dt/2*l1,acc(r+dt/2*k1); k3,l3=v+dt/2*l2,acc(r+dt/2*k2); k4,l4=v+dt*l3,acc(r+dt*k3)
        r=r+dt/6*(k1+2*k2+2*k3+k4); v=v+dt/6*(l1+2*l2+2*l3+l4)
    return X,W
def sunframe(t,L0):
    w=np.sqrt(GMs/AU**3); L=L0+w*t; ce,se=np.cos(eps),np.sin(eps)
    P=AU*np.array([np.cos(L),ce*np.sin(L),se*np.sin(L)]); V=AU*w*np.array([-np.sin(L),ce*np.cos(L),se*np.cos(L)]); return P,V
def ground(t,lat,lon0):
    r=RE*np.array([np.cos(lat)*np.cos(lon0+Om*t),np.cos(lat)*np.sin(lon0+Om*t),np.sin(lat)+0*t])
    return r,Om*np.array([-r[1],r[0],0*t])
ra,de=np.radians([167.94,-6.94]); CMB=369.82e3*np.array([np.cos(ra)*np.cos(de),np.sin(ra)*np.cos(de),np.sin(de)])
def clean(y,m):
    Y=y.reshape(-1,m); x=np.arange(m)-(m-1)/2; Y=Y-Y.mean(1,keepdims=True); return (Y-np.outer(Y@x/(x@x),x)).ravel()
cum=lambda f:np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2)])*dt/c**2
def fit(T,B): return (T@B)/(T@T)
from datetime import date
ref=date(2016,8,1); n=np.sqrt(GM/a0**3); f=1.5*n*J2*(RE/(a0*(1-e0**2)))**2
dN=-f*np.cos(inc)*DAY; dw=f*(2-2.5*np.sin(inc)**2)*DAY
sets=[("clock 1",35.226,date(2015,1,11),date(2016,6,15)),("clock 3",215.226,date(2015,3,19),date(2015,11,4)),("clock 5",215.226,date(2016,7,3),date(2017,12,16))]
if __name__=="__main__":
    print("k = number before beta when the usual template (gravity part, geocentric) is fitted; offset and drift free")
    tot={}
    for name,M0,d0,d1 in sets:
        g=(d0-ref).days; days=(d1-d0).days
        r,v=orbit(np.radians(56.986)+dN*g,np.radians(52.408)+dw*g,np.radians(M0)+n*DAY*g,days)
        t=np.arange(days*k)*dt; L0=2*np.pi*(d0-date(2016,3,20)).days/365.25+np.pi; P,V=sunframe(t,L0)
        gr,gv=ground(t,np.radians(49.9),1.0)
        T0=cum(pot(r)-pot(r).mean()); K=(v*v).sum(0)/2
        rowsB={"Earth":K,"Sun, satellite only":K+(V*v).sum(0),"Sun, minus ground clock":K+(V*(v-gv)).sum(0),
               "cosmic, minus ground clock":K+((V+CMB[:,None])*(v-gv)).sum(0)}
        print(name,days,"days")
        for nm,B in rowsB.items():
            B0=cum(B-B.mean()); out=[]
            for lab,m in (("day",k),("3 days",3*k)):
                N=len(B0)//m*m; T,Y=clean(T0[:N],m),clean(B0[:N],m); out.append(fit(T,Y))
                if lab=="day":
                    a,b=tot.get(nm,(0,0)); tot[nm]=(a+T@T,b+T@Y); z=Y.std()/T.std()
                    res=Y-out[0]*T; s=2.48e-5*np.sqrt(T@T)/np.sqrt(res@res)   # white noise of the printed error
            print("   %-28s k = %+8.2f (day), %+8.2f (3 days); size/template %6.1f; free second template: error of beta %.1e"%(nm,*out,z,s))
        if name=="clock 5":
            # is V.v a total derivative? V.v + A.x = d(V.x)/dt
            S=cum((V*v).sum(0)); X=(V*r).sum(0)/c**2; S-=S.mean(); X-=X.mean()
            print("   phase of V.v against V.x/c^2: %.3f of it is left over (term with Earth's acceleration); half range of V.x/c^2 %.2e s"%((S-X).std()/X.std(),(X.max()-X.min())/2))
    print("three clocks in one fit:",{a:round(b[1]/b[0],2) for a,b in tot.items()})
    kS,kC=[tot[x][1]/tot[x][0] for x in ("Sun, minus ground clock","cosmic, minus ground clock")]
    print("\nIF ALL CLOCKS RESPOND ALIKE, how far is the satellite number from alpha+beta? (error of the number: 2.48e-5)")
    for lab,kk,b in (("Sun, beta 5e-5 (one-way light with satellites 5e-9 / 1e-4)",kS,5e-5),("Sun, beta 6e-7 (worker's own two-template fit)",kS,6e-7),
                     ("Sun, beta 3e-7 (fibre clocks, 2.2e-8 scaled by 370/30)",kS,2.2e-8*370/30),("cosmic, beta 2.2e-8 (fibre clocks)",kC,2.2e-8)):
        print("   %-62s |k-1|*beta = %.1e"%(lab,abs(kk-1)*b))
    print("\nTOWER, 450 m, latitude 35.7: speed part / gravity part")
    gh=9.798*450; dv=Om*450*np.cos(np.radians(35.7)); print("   Earth %.4f; Sun up to %.2f; cosmic up to %.2f (both swing once a day, mean 0 over whole days)"%(Om*6.371e6*np.cos(np.radians(35.7))*dv/gh,29785*dv/gh,(369.82e3+29785)*dv/gh))
    print("YEAR: change of U_sun and of V^2/2 (half range) %.2e ; cross term with the Sun's motion against the cosmic background up to %.1e"%(GMs/AU*.0167/c**2,369.82e3*29785/c**2))
    lat=lambda x:np.cos(np.radians(x))**2; dK=(Om*6.371e6)**2/2/c**2*(lat(48.8)-lat(52.3))
    print("GEOID: on the geoid U+K is the same everywhere, so y = -(beta-alpha)*dK; dK/c^2 = %.2e; agreement 5e-17 gives beta-alpha of strontium to %.1e in the Earth frame"%(dK,5e-17/dK))
