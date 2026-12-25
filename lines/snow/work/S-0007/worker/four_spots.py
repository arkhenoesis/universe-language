# Exact check of the 4x4 form for small half discs around the contacts (hand result in hand_proofs.md).
# Half plane, contacts x1<x2<x3<x4, rho_xx = 1, rho_xy = t_i inside the half disc of radius e_i around x_i, T_i = t_i e_i.
# N * pi^3 / 2 = T^t M T + smaller. Fractions only. Claim: after scaling T_i, M is the same sign matrix for every quartet.
from fractions import Fraction as Fr
import random
def M4(x):
    d=lambda i,j:x[i]-x[j];y=lambda i,j:1/Fr(x[i]-x[j]);c=d(2,0)*d(3,1);L=Fr(d(2,1)*d(3,0))/c;K=1-L
    s=[{0:-1,1:1},{1:-1,2:1},{2:-1,3:1},{3:-1,0:1}];M=[[Fr(0)]*4 for _ in range(4)]
    for(p,q,w)in((0,2,L),(1,3,K)):
        for a,b in((p,q),(q,p)):
            for i,si in s[a].items():
                reg=[(j,sj) for j,sj in s[a].items() if j!=i]     # rest of the same field at i
                c1=sum(sj*y(i,j) for j,sj in reg);c1b=sum(sj*y(i,j) for j,sj in s[b].items())
                M[i][i]-=w*(c1*c1b+si*sum(sj*y(i,j)**2 for j,sj in s[b].items()))/2
        for i,si in s[p].items():
            for j,sj in s[q].items():
                z=-w*si*sj*y(i,j)**2;M[i][j]+=z;M[j][i]+=z
    return M
W=[[1,1,-1,1],[1,1,1,-1],[-1,1,1,1],[1,-1,1,1]]
r=random.Random(1);bad=0
for _ in range(2000):
    x=sorted(r.sample(range(-500,500),4));M=M4([Fr(v) for v in x])
    bad+=any(M[i][i]<=0 for i in range(4)) or any(M[i][j]**2!=M[i][i]*M[j][j] or (M[i][j]>0)!=(W[i][j]>0) for i in range(4) for j in range(4))
print("quartets whose scaled matrix is not the sign matrix:",bad,"of 2000")
print("W*W =",[[sum(W[i][k]*W[k][j] for k in range(4)) for j in range(4)] for i in range(4)],"trace",sum(W[i][i] for i in range(4)),"-> eigenvalues 2,2,2,-2")
for v in((1,-1,1,-1),(1,-1,1,0),(1,1,0,0),(1,-1,0,0),(1,0,1,0),(1,0,0,0),(1,1,1,1)):print("signs",v,"-> form",sum(v[i]*W[i][j]*v[j] for i in range(4) for j in range(4)))
