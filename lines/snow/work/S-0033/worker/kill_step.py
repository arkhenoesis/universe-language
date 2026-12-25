"""Cheapest step that could kill the choice of S-0033.
Rates of Hsp90 with 2 mM ATP at 21 C, read by eye and pixel from the printed
figure 4F of Schmid, Goetz, Hugel 2016 (arXiv 1605.08612). UNCHECKED readings.
States: 0,1 open (long, short); 2,3 closed (short, long). Ring 0-1-2-3-0.
Question: is there room in the visible jumps for all the ATP that is burnt,
and how large an arrow (kT per ring) would that burning make?"""
import numpy as np
rng = np.random.default_rng(33)
mid = {(0,1):.012,(1,0):.141,(1,2):.41,(2,1):.69,(2,3):.055,(3,2):.044,(3,0):.013,(0,3):.002}
lo  = {(0,1):.006,(1,0):.10,(1,2):.34,(2,1):.59,(2,3):.02,(3,2):.02,(3,0):.004,(0,3):.0007}
hi  = {(0,1):.020,(1,0):.19,(1,2):.49,(2,1):.80,(2,3):.10,(3,2):.08,(3,0):.035,(0,3):.006}
ring = [(0,1),(1,2),(2,3),(3,0)]
def rest(k):
    M = np.zeros((4,4))
    for (i,j),r in k.items(): M[j,i]+=r; M[i,i]-=r
    A = np.vstack([M,np.ones(4)])
    return np.linalg.lstsq(A,np.array([0,0,0,0,1.]),rcond=None)[0]
def look(k):
    p = rest(k)
    X = sum(np.log(k[e]/k[e[::-1]]) for e in ring)
    F = {e:p[e[0]]*k[e] for e in k}
    return p,X,F
p,X,F = look(mid)
print("shares of time 0,1,2,3:",p.round(3)," arrow of the ring %.2f kT (printed: 0.9 +- 0.9)"%X)
print("flow per minute:",{f"{a}{b}":round(60*v,2) for (a,b),v in F.items()})
print("net flow around the ring per minute: %.3f"%(60*(F[0,1]-F[1,0])))
print("closings per minute (12 and 03): %.2f"%(60*(F[1,2]+F[0,3])))
print("\nIf one driven way beside a passive one carries J on one edge, ring arrow = -ln(1-J/F)")
print("ATP/min per dimer | arrow in kT if all goes over edge 12, 21, 23, 01, 30")
for J in (.1,.2,.4,.8,1.6,4,8):
    row=[]
    for e in [(1,2),(2,1),(2,3),(0,1),(3,0)]:
        x=J/60/F[e]; row.append("%6.2f"%-np.log(1-x) if x<1 else " no room")
    print("%5.1f"%J,row)
print("\nSpread: rates drawn log-normal between the caps (taken as 95 percent)")
C=[];Xs=[];N=[];room=[]
for _ in range(20000):
    k={e:np.exp(rng.normal(np.log(mid[e]),np.log(hi[e]/lo[e])/3.92)) for e in mid}
    p,X,F=look(k); C.append(60*(F[1,2]+F[0,3])); Xs.append(X); N.append(60*abs(F[0,1]-F[1,0]))
    room.append(60*F[1,2]*(1-np.exp(-.9)))
q=lambda a:np.percentile(a,[2.5,50,97.5]).round(3)
print("closings per min",q(C)," arrow",q(Xs)," |net ring flow| per min",q(N))
print("ATP per min that edge 12 can hide below an arrow of 0.9 kT",q(room))
# control: build a real machine with two ways on edge 12 and check the formula and the hidden heat
J=.4/60; p,X,F=look(mid); b=J/p[1]
k=dict(mid); k[1,2]-=b
Xpass=sum(np.log(k[e]/k[e[::-1]]) for e in ring)
print("\ncontrol: passive ring %.4f, with driven way %.4f, shift %.4f, formula %.4f"%(Xpass,X,X-Xpass,-np.log(1-J/F[1,2])))
