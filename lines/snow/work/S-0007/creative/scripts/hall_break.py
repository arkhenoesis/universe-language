# rho_xx = 1 in every cell, only the Hall resistance rho_xy varies (between -a and a). Can the measured value leave the guess (v <= 1)?
# Also with the usual averaging over field up and field down. The worst case is repeated on finer grids and with contacts inside even cells.
import numpy as np
import hall_sheet as H
from hall_sheet import *
r=np.random.default_rng(7);k=6;f=8
def two(ry,C,m,avg):
    o=np.ones((f*m,)*2);D=1+ry**2;s,h=np.kron(1/D,o),np.kron(-ry/D,o)
    if not avg:return vdp(s,h,C)
    keep=H.value;R=[];H.value=lambda a,b:(R.append((a,b)),1.)[1];vdp(s,h,C);vdp(s,-h,C);H.value=keep
    return value((R[0][0]+R[1][0])/2,(R[0][1]+R[1][1])/2)
for a in(.3,1,5):
    for avg in(False,True):
        best=0;n=0;low=9
        for _ in range(150):
            ry=r.uniform(-a,a,(k,k));t=np.sort(r.choice(4*k,4,replace=False))/k+.5/k;v=two(ry,[node(k*f,x) for x in t],1,avg);n+=v>1.002;low=min(low,v)
            if v>best:best,z=v,(ry,t)
        fine=[two(z[0],[node(k*f*m,x) for x in z[1]],m,avg) for m in(1,2,4)]
        print("rho_xy in +-%g, %s: v>1 in %d of 150, largest %.4f, on finer grids %s, least v %.4f (guess allows down to %.4f)"%(a,"field up and down averaged" if avg else "one field direction",n,best,[round(x,4) for x in fine],low,1/(1+a*a)))
