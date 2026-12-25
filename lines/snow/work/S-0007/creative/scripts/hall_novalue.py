# How often is one of the two van der Pauw resistances zero or negative, so that no value v exists? One field direction, and up/down averaged.
import numpy as np, hall_sheet as H
from hall_sheet import *
r=np.random.default_rng(5);k=6;f=8;o=np.ones((f,f))
for free in(0,1):
    for a in(.3,1,5,20):
        n1=n2=0;least=9
        for _ in range(150):
            rx=np.exp(free*r.uniform(-1,1,(k,k)));ry=r.uniform(-a,a,(k,k));t=np.sort(r.choice(4*k,4,replace=False))/k+.5/k
            D=rx**2+ry**2;s,h=np.kron(rx/D,o),np.kron(-ry/D,o);C=[node(k*f,x) for x in t];R=[];keep=H.value;H.value=lambda a,b:(R.append((a,b)),1.)[1];vdp(s,h,C);vdp(s,-h,C);H.value=keep
            n1+=min(R[0])<=0;m=min(R[0][0]+R[1][0],R[0][1]+R[1][1])/2;n2+=m<=0;least=min(least,m)
        print("rho_xx %s, rho_xy +-%g: no value in %d of 150 (one field), %d of 150 (averaged); least averaged resistance %.4f"%("free" if free else "=1",a,n1,n2,least))
