# Field up and down averaged (same as swapping current and voltage leads). Uneven rho_xx AND rho_xy.
# Guess H: least s' <= v <= largest 1/rho_xx , s' = rho_xx/(rho_xx^2+(rho_xy-c)^2), best fixed c.  Random maps, then blocks changed one by one to break it.
import numpy as np
from hall_sheet import *
import hall_sheet as H
r=np.random.default_rng(11);k=6
def av(rx,ry,t,m=1):
    f=8*m;o=np.ones((f,f));D=rx**2+ry**2;s,h=np.kron(rx/D,o),np.kron(-ry/D,o);C=[node(k*f,x) for x in t];keep=H.value;R=[];H.value=lambda a,b:(R.append((a,b)),1.)[1];vdp(s,h,C);vdp(s,-h,C);H.value=keep
    return value((R[0][0]+R[1][0])/2,(R[0][1]+R[1][1])/2)
def bd(rx,ry):return max((rx/(rx**2+(ry-c)**2)).min() for c in np.linspace(ry.min(),ry.max(),61)),(1/rx).max()
rt=lambda:np.sort(r.choice(4*k,4,replace=False))/k+.5/k
import sys
for a in [float(q) for q in sys.argv[1:]] or [.3,2,20]:
    U=L=0;wu=wl=-1e9
    for _ in range(150):
        rx=np.exp(r.uniform(-1,1,(k,k)));ry=r.uniform(-a,a,(k,k));t=rt();v=av(rx,ry,t);lo,hi=bd(rx,ry);x,y=v/hi-1,1-v/lo;U+=x>.002;L+=y>.002
        if x>wu:wu,zu=x,(rx,ry,t)
        if y>wl:wl,zl=y,(rx,ry,t)
    res=[]
    for z,up in((zu,1),(zl,0)):
        rx,ry,t=z;sc=lambda p,q,m=1:(lambda v,b:v/b[1]-1 if up else 1-v/b[0])(av(p,q,t,m),bd(p,q));w=sc(rx,ry)
        for _ in range(350):
            i=tuple(r.integers(k,size=2));p,q=rx.copy(),ry.copy();p[i]=np.exp(r.uniform(-1,1));q[i]=r.uniform(-a,a);n=sc(p,q)
            if n>w:rx,ry,w=p,q,n
        res.append([round(sc(rx,ry,m),4) for m in(1,2)])
    print("rho_xy +-%g: 150 random, above %d, below %d; after climbing: above by %s, below by %s (negative = inside)"%(a,U,L,*[[float(v) for v in q] for q in res]),flush=True)
