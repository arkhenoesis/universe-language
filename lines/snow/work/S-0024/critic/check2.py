#!/usr/bin/env python3
"""Second part: rate instead of phase; the size of the shift |k-1|*beta with beta from other tests; ranks; tower; year; geoid. Invented orbits only.
Other tests (Delva and others 2017): |alpha_RMS| <= 1.1e-8 (strontium, fibre, cosmic frame, 340 km/s); 2.0e-8 (fast ions, 0.338 c; quoted there).
Their law 1 + (alpha_RMS - 1/2) w^2/c^2 against (1+beta) * v^2/2: |beta| = 2 |alpha_RMS|."""
from check import *
def rfit(T,B,m):
    T,B=T.reshape(-1,m),B.reshape(-1,m); T=T-T.mean(1,keepdims=True); B=B-B.mean(1,keepdims=True)
    return (T*B).sum()/(T*T).sum(),(T*B).sum(1)/(T*T).sum(1)
name,M0,d0,d1=sets[2]; g=(d0-ref).days; days=(d1-d0).days
r,v=orbit(np.radians(56.986)+dN*g,np.radians(52.408)+dw*g,np.radians(M0)+n*DAY*g,days); t=np.arange(days*k)*dt
P,V=sunframe(t,2*np.pi*(d0-date(2016,3,20)).days/365.25+np.pi); gr,gv=ground(t,np.radians(49.9),1.0); K=(v*v).sum(0)/2
print("clock 5, fit of the RATE with one offset a day (as Herrmann and others):")
for nm,B in (("Earth",K),("Sun",K+(V*(v-gv)).sum(0)),("cosmic",K+((V+CMB[:,None])*(v-gv)).sum(0))):
    a,d=rfit(pot(r),B,k); print("   %-7s k = %+8.2f ; single days %+.0f to %+.0f"%(nm,a,d.min(),d.max()))
kS,kC=-2.11,336.04
print("\nshift |k-1|*beta against the satellite error 2.48e-5, with beta from other tests")
for lab,kk,b in (("Sun, fast ions 4.0e-8",kS,4e-8),("Sun, fibre 2.2e-8 * 340/30",kS,2.2e-8*340/30),("cosmic, fast ions 4.0e-8",kC,4e-8),("cosmic, fibre 2.2e-8",kC,2.2e-8)):
    print("   %-30s %.1e = %.3f of the error"%(lab,abs(kk-1)*b,abs(kk-1)*b/2.48e-5))
def known(M,u):
    M=np.array(M,float); return np.linalg.matrix_rank(np.vstack([M,u]))==np.linalg.matrix_rank(M)
nam="aH bH aSr bSr aCs bCs".split(); I=np.eye(6)
def table(kk,y): return [[1,kk,0,0,0,0],[0,0,1,0,0,0],[0,0,1,y,-1,-y],[1,y,0,0,-1,-y]]
print("\nfixed by the four numbers of clm-6azpv78x (hydrogen, strontium, caesium)")
for lab,M in (("mixed, as on the page",table(1,1)),("Earth",table(1,0)),("Earth + strontium on the geoid (beta-alpha)",table(1,0)+[[0,0,-1,1,0,0]]),("Sun",table(kS,1)),("Sun + second satellite template (beta of hydrogen)",table(kS,1)+[I[1]]),("Sun + strontium fibre (beta)",table(kS,1)+[I[3]])):
    print("   %-52s %s"%(lab," ".join(x for x,u in zip(nam,I) if known(M,u))))
