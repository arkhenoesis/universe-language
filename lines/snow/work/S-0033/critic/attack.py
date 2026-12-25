"""Critic of S-0033. Four small tests. Numbers of part B come from choice.md only
(plus activation energies, which are my assumed ranges). Parts A, C, D use the
unchecked figure readings in worker/kill_step.py. No table was opened."""
import numpy as np
rng=np.random.default_rng(7)
k0={(0,1):.012,(1,0):.141,(1,2):.41,(2,1):.69,(2,3):.055,(3,2):.044,(3,0):.013,(0,3):.002}
ring=[(0,1),(1,2),(2,3),(3,0)]
def Q(k):
    M=np.zeros((4,4))
    for (i,j),r in k.items(): M[i,j]=r
    return M-np.diag(M.sum(1))
def rest(q):
    n=len(q); return np.linalg.lstsq(np.vstack([q.T,np.ones(n)]),np.r_[np.zeros(n),1],rcond=None)[0]
def arrow(k): return sum(np.log(k[e]/k[e[::-1]]) for e in ring)

print("A. HIDING FORMULA, random balanced rings plus one driven way (gain b forward, g back)")
worst=0; worst2=0
for _ in range(3000):
    E=rng.normal(0,1.5,4); k={}
    for i,j in ring:
        b=rng.normal(0,1); k[i,j]=np.exp(-b+E[i]/2-E[j]/2); k[j,i]=np.exp(-b+E[j]/2-E[i]/2)
    b=np.exp(rng.normal(0,1.5)); K=dict(k); K[1,2]+=b
    p=rest(Q(K)); J=p[1]*b; F=p[1]*K[1,2]
    worst=max(worst,abs(arrow(K)+np.log(1-J/F)))
    # reversible driven way, drive 30 kT
    g=b*k[2,1]/k[1,2]*np.exp(-30); K[2,1]+=g; p=rest(Q(K)); Jn=p[1]*b-p[2]*g
    worst2=max(worst2,abs(arrow(K)+np.log(1-Jn/(p[1]*K[1,2]))))
print("  largest error of -ln(1-J/F): one-way drive %.1e, drive of 30 kT %.1e"%(worst,worst2))
for x in (.9,2.7,2.8): print("  arrow allowed %.1f kT -> share of the edge flow that can be fuelled %.3f"%(x,1-np.exp(-x)))

print("\nB. THE LOCKED RULE, before any table (choice.md numbers)")
R=8.314e-3; T=lambda c:c+273.15
print("  activation energy implied by 0.2 at 25 C and 1.3 at 37 C: %.0f kJ/mol"%(R*np.log(1.3/.2)/(1/T(25)-1/T(37))))
def to21(a,c,Ea): return a*np.exp(-Ea/R*(1/T(21)-1/T(c)))
def verdict(lo,hi,C,x): return 0 if hi<C*(1-np.exp(-x)) else (1 if lo>2*C else 2)
sC=np.log(3.2/1.1)/3.92
def run(aha,Er,heads,src,n=40000):
    c=np.zeros(3)
    for _ in range(n):
        C=np.exp(rng.normal(np.log(1.9),sC))
        if aha: C*=np.exp(rng.normal(0,.35))      # closings "stay near 2"; my spread
        v=[]
        for a,t in src:
            a=a*np.exp(rng.normal(0,.3))          # scatter of an assay, my guess
            if aha: a*=17*np.exp(rng.normal(0,.3))
            for h in heads:
                for Ea in Er: v.append(h*to21(a,t,Ea))
        c[verdict(min(v),max(v),C,2.8 if aha else 2.7)]+=1
    return c/n
A25,A37=(.2,25),(1.3,37)
print("  chance of: hides / burns unseen / cannot tell")
for aha in (0,1):
    for nm,Er in (("50-150",(50,150)),("60-100",(60,100)),("exactly 80",(80,80))):
        for hn,h in (("heads unknown",(1,2)),("per dimer",(1,)),("per head",(2,))):
            for sn,s in (("both sources",(A25,A37)),("37 C only",(A37,))):
                print("  %-9s Ea %-10s %-13s %-12s"%("Aha1" if aha else "no Aha1",nm,hn,sn),run(aha,Er,h,s,8000).round(2))
print("  no Aha1, NO temperature step at all, 1.3 per head = 2.6 per dimer; 2C = 3.8")

print("\nC. COMPARISON OF RATES (ATP against ADP or none): fuelled share of edge 1-2 that stays unseen")
p=rest(Q(k0)); F={e:60*p[e[0]]*k0[e] for e in k0}
for nm,s in (("intervals read from the figure",np.log(.49/.34)/3.92),("30 % scatter of subsets, printed",.30)):
    u=1-np.exp(-1.645*np.sqrt(2)*s); print("  %-34s share %.2f = %.2f ATP per min"%(nm,u,u*F[1,2]))
print("  holds only if ATP leaves the passive rates as they are with ADP or none")

print("\nD. WHERE THE SPLITTING SITS (counting only, one ATP per visit)")
print("  shares of time",p.round(3))
print("  splitting only in the long closed state 3: at most F23+F03 = %.2f per min"%(F[2,3]+F[0,3]))
for J in (.2,.4,1.): print("  %.1f per min, all in short closed state 2: %.1f splittings per min spent there, %.0f times the mean"%(J,J/p[2],1/p[2]))

print("\nE. IS THE ARROW A PROPERTY OF THE RECORD? same open/closed record, other picture (o-c-o-c)")
def other(k):
    q=Q(k); o,c=[0,1],[2,3]; S=np.zeros((4,4))
    for b in (o,c):
        w,V=np.linalg.eig(q[np.ix_(b,b)]); V=V@np.diag(np.linalg.solve(V,np.ones(2))); S[np.ix_(b,b)]=V
    return np.linalg.solve(S,q@S)
def Xo(q): # loop o0-c2-o1-c3-o0
    n=q[0,2]*q[2,1]*q[1,3]*q[3,0]; d=q[2,0]*q[1,2]*q[3,1]*q[0,3]
    ok=all(q[i,j]>0 for i in(0,1) for j in(2,3)) and all(q[j,i]>0 for i in(0,1) for j in(2,3))
    return (np.log(n/d) if n*d>0 else float('nan')),ok
q=other(k0); print("  figure rates: ring o-o-c-c %.2f kT, o-c-o-c %.2f kT, all rates positive: %s"%(arrow(k0),*Xo(q)))
kb=dict(k0); kb[0,3]*=np.exp(arrow(k0)); print("  balanced ring: %.2f ->"%arrow(kb),"%.2f, positive %s"%Xo(other(kb)))
lo={(0,1):.006,(1,0):.10,(1,2):.34,(2,1):.59,(2,3):.02,(3,2):.02,(3,0):.004,(0,3):.0007}
hi={(0,1):.020,(1,0):.19,(1,2):.49,(2,1):.80,(2,3):.10,(3,2):.08,(3,0):.035,(0,3):.006}
a=[];b=[];n=0
for _ in range(20000):
    k={e:np.exp(rng.normal(np.log(k0[e]),np.log(hi[e]/lo[e])/3.92)) for e in k0}
    x,ok=Xo(other(k)); n+=ok
    if ok: a.append(arrow(k)); b.append(x)
a,b=map(np.array,(a,b))
print("  20000 draws: valid o-c-o-c picture in %.2f; there ring arrow"%(n/20000),np.percentile(a,[2.5,50,97.5]).round(2) if n else "", "other arrow",np.percentile(b,[2.5,50,97.5]).round(2) if n else "")
