"""Passage days of periodic comets, 1970 to 2026, and distances from Sun and Earth.
Own sum over the pull of Sun and planets (leapfrog, a quarter of a day), started from the
orbit list of COBS. Planets: mean elements of Standish (approximate). No gas push.
Usage: orbits.py ORBITLIST OUT.npz     No brightness is read here."""
import sys, numpy as np
GM=0.01720209895**2; D=np.radians
# a,e,I,L,long.peri,node and rates per century (J2000), mass ratio Sun/planet
PL={'Ve':([0.72333566,0.00677672,3.39467605,181.97909950,131.60246718,76.67984255],[0.00000390,-0.00004107,-0.00078890,58517.81538729,0.00268329,-0.27769418],408523.7),
'Ea':([1.00000261,0.01671123,-0.00001531,100.46457166,102.93768193,0.0],[0.00000562,-0.00004392,-0.01294668,35999.37244981,0.32327364,0.0],328900.56),
'Ma':([1.52371034,0.09339410,1.84969142,-4.55343205,-23.94362959,49.55953891],[0.00001847,0.00007882,-0.00813131,19140.30268499,0.44441088,-0.29257343],3098708.),
'Ju':([5.20288700,0.04838624,1.30439695,34.39644051,14.72847983,100.47390909],[-0.00011607,-0.00013253,-0.00183714,3034.74612775,0.21252668,0.20469106],1047.3486),
'Sa':([9.53667594,0.05386179,2.48599187,49.95424423,92.59887831,113.66242448],[-0.00125060,-0.00050991,0.00193609,1222.49362201,-0.41897216,-0.28867794],3497.898),
'Ur':([19.18916464,0.04725744,0.77263783,313.23810451,170.95427630,74.01692503],[-0.00196176,-0.00004397,-0.00242939,428.48202785,0.40805281,0.04240589],22902.98),
'Ne':([30.06992276,0.00859048,1.77004347,-55.12002969,44.96476227,131.78422574],[0.00026291,0.00005105,0.00035372,218.45945325,-0.32241464,-0.00508664],19412.24)}
def kepler(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi; E=M+e*np.sin(M)+(e>0.6)*np.sign(M)*0.3
    for _ in range(60): E=E-np.clip((E-e*np.sin(E)-M)/(1-e*np.cos(E)),-1,1)
    return E
def rot(x,y,w,O,I):
    cw,sw,cO,sO,cI,sI=np.cos(w),np.sin(w),np.cos(O),np.sin(O),np.cos(I),np.sin(I)
    return np.stack([(cw*cO-sw*sO*cI)*x+(-sw*cO-cw*sO*cI)*y,(cw*sO+sw*cO*cI)*x+(-sw*sO+cw*cO*cI)*y,sw*sI*x+cw*sI*y],-1)
def planet(n,jd):
    a0,r,_=PL[n]; T=(jd-2451545.0)/36525
    a,e,I,L,p,O=[np.asarray(a0[k]+r[k]*T) for k in range(6)]
    E=kepler(D(L-p),e); return rot(a*(np.cos(E)-e),a*np.sqrt(1-e*e)*np.sin(E),D(p-O),D(O),D(I))
def jd(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return int(d)+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045-0.5+(d-int(d))
def main():
    rows=[]
    for l in open(sys.argv[1]):
        if l[4]!='P' or l[5:12].strip(): continue
        try: rows.append((int(l[:4]),jd(int(l[14:18]),int(l[19:21]),float(l[22:29])),float(l[30:39]),float(l[41:49]),float(l[51:59]),float(l[61:69]),float(l[71:79]),jd(int(l[81:85]),int(l[85:87]),int(l[87:89]))))
        except ValueError: continue
    num,T,q,e,w,O,I,ep=map(np.array,zip(*rows)); k=e<0.98
    num,T,q,e,w,O,I,ep=[v[k] for v in (num,T,q,e,w,O,I,ep)]
    a=q/(1-e); n=np.sqrt(GM/a**3); E=kepler(n*(ep-T),e); r=a*(1-e*np.cos(E))
    X=rot(a*(np.cos(E)-e),a*np.sqrt(1-e*e)*np.sin(E),D(w),D(O),D(I))
    V=rot(-a*a*n*np.sin(E)/r,a*a*n*np.sqrt(1-e*e)*np.cos(E)/r,D(w),D(O),D(I))
    h=0.25; t0=np.ceil(ep.max()); N=int((t0-jd(1970,1,1))/h); tm=t0-h*(np.arange(N)+0.5)
    P=np.stack([planet(p,tm) for p in PL],1); mu=GM/np.array([PL[p][2] for p in PL]); ind=(mu[None,:,None]*P/np.linalg.norm(P,axis=2)[...,None]**3).sum(1)
    out=[];ot=[];pas=[[] for _ in num]; rv0=(X*V).sum(1)
    for s in range(N):
        on=(tm[s]<ep)[:,None]; X=X-on*V*h/2
        d=P[s][None]-X[:,None]; A=-GM*X/((X**2).sum(1)**1.5)[:,None]+(mu[None,:,None]*d/((d**2).sum(2)**1.5)[...,None]).sum(1)-ind[s]
        V=V-on*A*h; X=X-on*V*h/2
        rv=(X*V).sum(1); c=np.nonzero((rv0>0)&(rv<=0)&on[:,0])[0]; tt=tm[s]-h/2
        for i in c: pas[i].append((tt+h*(-rv[i])/(rv0[i]-rv[i]),np.sqrt((X[i]**2).sum())))
        rv0=rv
        if s%16==15: out.append(X.astype('f4')); ot.append(tt)
    ot=np.array(ot); Ea=planet('Ea',ot); X=np.array(out); R=np.linalg.norm(X,axis=2); De=np.linalg.norm(X-Ea[:,None],axis=2)
    mx=max(map(len,pas)); PT=np.full((len(num),mx),np.nan); PQ=PT.copy()
    for i,p in enumerate(pas):
        for j,(x,y) in enumerate(p): PT[i,j]=x;PQ[i,j]=y
    np.savez_compressed(sys.argv[2],num=num,t=ot[::-1],r=R[::-1],d=De[::-1],T=PT,q=PQ,q0=q,T0=T,per=2*np.pi/n)
main()
