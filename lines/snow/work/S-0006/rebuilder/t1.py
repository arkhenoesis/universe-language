"""Tests of the solver against values derived by hand."""
import numpy as np, time
from sheet import *
pi=np.pi
def ex_diam(t, s1, s2):
    """disc cut by the vertical diameter, s1 for x<0, s2 for x>0; contacts at angles t; image charges in the half plane.
    map: rim angle t -> X = tan(t'/2) with the ends of the cut at 0 and infinity"""
    X=np.tan((np.asarray(t)-pi/2)/2)       # t=pi/2 ->0 , t=-pi/2 -> inf ; right half (|t|<pi/2) -> X<0
    s=lambda x: s2 if x<0 else s1; o=lambda x: s1 if x<0 else s2
    def G(x,y):   # potential at y, unit current in at x
        if x*y>0: k=(s(x)-o(x))/(s(x)+o(x)); return -(np.log(abs(x-y))+k*np.log(abs(x+y)))/(pi*s(x))
        return -2/(s1+s2)*np.log(abs(x-y))/pi
    r=lambda i,j,k,l: G(X[i],X[k])-G(X[i],X[l])-G(X[j],X[k])+G(X[j],X[l])
    return r(0,1,3,2), r(1,2,0,3)
def ex_core(t, si, so, rho, N=200000):
    """disc with round core: G = sum k_n cos n(a-b), k_n=(1-g)/(1+g)/(pi n so), g=c rho^2n"""
    n=np.arange(1,2001); c=(si-so)/(si+so); g=c*rho**(2*n); cor=(1-g)/(1+g)-1
    G=lambda a: (-np.log(2*abs(np.sin(a/2)))+(cor/n)@np.cos(n*a))/(pi*so)
    r=lambda i,j,k,l: G(t[i]-t[k])-G(t[i]-t[l])-G(t[j]-t[k])+G(t[j]-t[l])
    return r(0,1,3,2), r(1,2,0,3)
if __name__=='__main__':
    print('even sheets, v must be 1: v-1 on levels 0,1,2')
    P,T=disc(10); rim=rim_nodes(P,T); n=len(rim)
    Q,S=rect(8,8); L=rect(8,8,keep=lambda x,y: not(x>.5 and y>.5)); Tr=triangle(8); St=rect(32,8,4,1)
    cases={'disc wide':(P,T,rim[[0,15,30,45]]),'disc close':(P,T,rim[[0,1,2,3]]),
     'triangle':(*Tr,rim_nodes(*Tr)[[0,8,16,20]]),
     'L':(*L,[node(L[0],0,0),node(L[0],1,0),node(L[0],.5,1),node(L[0],0,.5)]),
     'strip far':(*St,[node(St[0],0,0),node(St[0],4,0),node(St[0],4,1),node(St[0],0,1)]),
     'strip mixed':(*St,[node(St[0],2,0),node(St[0],3,0),node(St[0],2.5,1),node(St[0],1,1)])}
    for k,(p,t,c) in cases.items():
        t0=time.time(); s=Sheet(p,t,c,extra=[node(p,.5,.5)] if k=='L' else ()); r=[s.v(np.ones(s.nc),l)-1 for l in range(3)]
        print('%-12s'%k,' '.join('%9.1e'%x for x in r),'unknowns',s.mesh(2).n,'%.1fs'%(time.time()-t0))
    print('square cut in the middle, exact by image charges: relative error of v on levels 0,1,2')
    q,t=rect(8,8); s=Sheet(q,t,[node(q,0,0),node(q,1,0),node(q,1,1),node(q,0,1)])
    ang=np.array([-135,-45,45,135])*pi/180
    for s1,s2 in ((1,1.01),(1,2),(1,10),(1,1e4)):
        ex=vfrom(*ex_diam(ang,s1,s2)); sg=np.where(s.cen[:,0]<.5,s1,s2).astype(float)
        print(s1,s2,'exact v %.10f'%ex,' '.join('%9.1e'%(s.v(sg,l)/ex-1) for l in range(3)))
    print('disc with round core rho=0.6, polygons 6*nr sides: relative error of v (polygon + solver)')
    for si,so in ((2,1),(1,100),(100,1)):
        out=[]
        for nr in (5,10,20,40):
            p,t=disc(nr); rm=rim_nodes(p,t); m=len(rm); s=Sheet(p,t,rm[[0,m//6,m//2,m*5//6]])
            tt=np.arctan2(*p[s.c].T[::-1]); ex=vfrom(*ex_core(tt,si,so,.6))
            out.append(s.v(np.where(np.hypot(*s.cen.T)<.6,si,so).astype(float),1)/ex-1)
        print(si,so,'exact v %.8f'%ex,' '.join('%9.1e'%x for x in out))
