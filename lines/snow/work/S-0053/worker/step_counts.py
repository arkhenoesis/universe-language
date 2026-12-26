"""Practice years, COUNTS ONLY: events a year at other steps, and pairs used if short gaps were bridged (the second is information, no change of the plan)."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, run as U, omni as O
W=U.W; Q,b,bad,gq,gb,yr=O.span(1997,2009,U.PRACTICE); cnt=lambda ev:[int((yr[[e[0] for e in ev]]==y).sum()) for y in U.PRACTICE]
print('step nT | finder A 1997 2002 2009, mean | finder B 1997 2002 2009, mean | pairs used a year, cut 1 h and 2 h, A | B')
for s in (100,95,90,85,80,75,70,60,50):
    A,B=W.ruleA(b,s),W.ruleB(b,s); p=[sum(U.triples(bad,ev,c)[4].sum() for _ in [0])/3 for ev in (A,B) for c in (12,24)]
    a_,b_=cnt(A),cnt(B); print(f'{s:4d} | {a_} {np.mean(a_):.0f} | {b_} {np.mean(b_):.0f} | {p[0]:.0f} {p[1]:.0f} | {p[2]:.0f} {p[3]:.0f}')
d=np.diff(np.r_[0,bad,0]); st,en=np.where(d>0)[0],np.where(d<0)[0]; L=en-st; k=L<100000
print('gaps in the three years:',k.sum(),'; length in 5-minute steps, share of gaps up to 1, 2, 3, 6, 12:',[round(float((L[k]<=x).mean()),2) for x in (1,2,3,6,12)])
print('pairs used a year (cut 1 h, 2 h) at step 100 if gaps up to x steps were bridged, A | B')
for x in (0,1,2,3,6,12):
    g=bad.copy()
    for i,j in zip(st,en):
        if j-i<=x: g[i:j]=0
    p=[U.triples(g,ev,c)[4].sum()/3 for ev in (W.ruleA(b,100),W.ruleB(b,100)) for c in (12,24)]; print(f'  {x:2d}: {p[0]:.0f} {p[1]:.0f} | {p[2]:.0f} {p[3]:.0f}')
