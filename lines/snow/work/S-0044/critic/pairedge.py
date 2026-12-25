"""Edge of the (even, odd) pair without shared randomness: best F at given p_e + p_o = s (pull by a penalty)."""
from run2 import *
if __name__=="__main__":
    t0=time.time(); J=[]
    for s in (1.02,1.1,1.3,1.5,1.7,1.9,1.98,2.):
        for (p,q),N in {(2,4):120,(4,4):160}.items():
            for sn,st in (('balanced',balanced),('qubitflag',qubitflag)): J+=batch(f'pair s~{s} {p}x{q} {sn}',dict(dp=p,dq=q,kap=KS,on=[0,3],P0=s/6,mu=1000.),N,140000,st)
    d=go(J,lambda n,k:6-2*6**.5,'pairedge.pkl')
    for nm,(kw,js,b,r) in d.items(): m=max((F-(2*6**.5-3)*6*P-6+2*6**.5,F,6*P) for F,P in r); print(f"{nm:34s} best F_e+F_o-line={m[0]:+.5f} at F={m[1]:.5f} s={m[2]:.5f}")
    print('wall',round(time.time()-t0),'s')
