"""Sharper sufficient test. Every (even, odd) pair of settings, 9 pairs, each setting in 3 of them:
if F_e + F_o <= al (p_e + p_o) + be with al = 2 sqrt6 - 3, be = 6 - 2 sqrt6 holds for each pair, the sum over the pairs
gives F <= 6 al P + 3 be = (12 sqrt6 - 18) P + 18 - 6 sqrt6, the conjecture. Here one searches a real pair above it."""
import sys; from run2 import *
if __name__=="__main__":
    t0=time.time(); J=[]; print('identity check',6*(2*6**.5-3)-KS, 3*(6-2*6**.5)-C0)
    on=[0,3]
    J+=batch('pair complex 2x2',dict(dp=2,dq=2,kap=KS,on=on,cx=True),100,0)
    for (p,q),N in {(1,1):20,(2,2):300,(2,3):300,(3,3):300,(2,4):600,(4,2):300,(3,4):300,(4,4):800,(5,5):150,(4,6):100,(6,6):100,(8,8):16}.items():
        J+=batch(f'pair {p}x{q} random',dict(dp=p,dq=q,kap=KS,on=on),N,110000)
        if min(p,q)>1 and p%2==0 and q%2==0:
            for sn,st in (('balanced',balanced),('qubitflag',qubitflag)): J+=batch(f'pair {p}x{q} {sn}',dict(dp=p,dq=q,kap=KS,on=on),N//2,120000,st)
    for (p,q),N in {(2,2):60,(2,4):60,(4,4):60}.items(): J+=batch(f'pair {p}x{q} hop',dict(dp=p,dq=q,kap=KS,on=on),N,130000,Hop(balanced,15),sz=3)
    go(J,lambda n,k:6-2*6**.5,'pair.pkl',tol=1e-6)
    print('wall',round(time.time()-t0),'s')
