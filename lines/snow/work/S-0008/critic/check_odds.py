"""Critic 2 on proof_odds.md. 1: grouping for 'nothing or one of the two partners' with free chances, size 1 (symbolic).
2: the short replacement for N8: C has its pole at p3 only. The residues of (A,B) at p2 and at p1 are eigenvectors of the 2x2 matrix of the weights of A, B in AC, BC,
   with eigenvalues C(p2) and C(p1). Tested where A^2, B^2 have weight 0 in AC and BC (always so: C is regular at p1 and p2, and AC, BC have simple poles there)."""
import numpy as np, sympy as sp
g1,p1,q1,g2,p2,r2,g3,q3,r3=sp.symbols('g1 p1 q1 g2 p2 r2 g3 q3 r3')
AB=dict(o=g1,A=p1,B=q1,C=0);AC=dict(o=g2,A=p2,B=0,C=r2);BC=dict(o=g3,A=0,B=q3,C=r3)
def comb(first,single,**pr):                      # first*X where products are given in pr, 1*X = single
    out=dict(o=0,A=0,B=0,C=0);out[single]+=first['o']
    for k,t in pr.items():
        for m in out: out[m]+=first[k]*t[m]
    return out
l=comb(AB,'C',A=AC,B=BC);m=comb(BC,'A',B=AB,C=AC);n=comb(AC,'B',A=AB,C=BC)
print("grouping, coefficient of A:",sp.expand(l['A']-m['A']),"| of B:",sp.expand(l['B']-n['B']),"| of C:",sp.expand(l['C']-m['C']))
rng=np.random.default_rng(12)
def weights(p,R):                                 # K = 1 + sum R[K,i]/(t-p_i); basis 1, A,A2,B,B2,C,C2; returns 3 x 7
    P=lambda F,G:np.r_[1,F+G+np.array([sum((F[i]*G[j]+F[j]*G[i])/(p[i]-p[j]) for j in range(3) if j!=i) for i in range(3)]),F*G]
    Z=np.zeros(3);col=[np.r_[1,0,0,0,0,0,0]]
    for k in range(3): col+=[np.r_[1,R[k],0,0,0],P(R[k],R[k])]
    M=np.array(col).T;return np.array([np.linalg.solve(M,P(R[i],R[j])) for i,j in((0,1),(0,2),(1,2))]),np.linalg.cond(M)
# check of weights by evaluation at places
p=np.array([0,1,2.7]);R=rng.normal(size=(3,3));W,_=weights(p,R);t=rng.uniform(3,9,5);K=[1+sum(R[k,i]/(t-p[i]) for i in range(3)) for k in range(3)]
print("weights check %.1e"%abs(K[0]*K[1]-(W[0,0]+sum(W[0,1+2*k]*K[k]+W[0,2+2*k]*K[k]**2 for k in range(3)))).max())
worst=0;neg=0;num=0
for _ in range(2000):
    p=np.sort(rng.uniform(-3,3,3));R=np.array([-abs(rng.normal(size=3)),-abs(rng.normal(size=3)),[0,0,1.]]);R[:2,1:]*=-1;R[2,2]=rng.uniform(.1,3)
    if min(np.diff(p))<.2: continue
    W,c=weights(p,R)
    if c>1e6: continue
    M=W[1:][:,[1,3]];C=lambda q:1+R[2,2]/(q-p[2])
    worst=max(worst,abs(M@R[:2,1]-C(p[1])*R[:2,1]).max(),abs(M@R[:2,0]-C(p[0])*R[:2,0]).max(),abs(W[1:][:,[2,4]]).max());neg+=M.min()<0;num+=1
print("eigenvector relations, largest gap %.1e"%worst,"| tables whose matrix has a negative weight:",neg,"of",num)
