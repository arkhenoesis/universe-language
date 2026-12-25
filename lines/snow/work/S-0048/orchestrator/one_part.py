"""One hidden part: the closed formula for S in worker/proof.md, checked from the model alone.
S * (G+R) * Delta is a polynomial identity after inserting the stationary law; it is tested in 400 random points with exact
fractions, and the stationary law itself is solved exactly in each point."""
from fractions import Fraction as Q
import random
random.seed(48)
def solve(M,b):
    n=len(M); A=[r[:]+[x] for r,x in zip(M,b)]
    for i in range(n):
        k=next(j for j in range(i,n) if A[j][i]!=0); A[i],A[k]=A[k],A[i]; A[i]=[x/A[i][i] for x in A[i]]
        for j in range(n):
            if j!=i: f=A[j][i]; A[j]=[x-f*y for x,y in zip(A[j],A[i])]
    return [r[-1] for r in A]
mv=lambda M,v:[sum(a*b for a,b in zip(r,v)) for r in M]; vm=lambda v,M:[sum(v[i]*M[i][j] for i in range(2)) for j in range(2)]
bad=0
for _ in range(400):
    g,R,G=(Q(random.randint(1,999),random.randint(1,999)) for _ in range(3)); r,p=(Q(random.randint(1,998),999) for _ in range(2)); a=G*(1-p); b=G*p
    A1=[[-a-g-R*r,R*r],[R*(1-r),-a-R*(1-r)]]; A0=[[-b-R*r,R*r],[R*(1-r),-b-g-R*(1-r)]]; J1=[[a,g],[0,a]]; J0=[[b,0],[g,b]]
    W=[A0[0]+J0[0],A0[1]+J0[1],J1[0]+A1[0],J1[1]+A1[1]]; assert all(sum(x)==0 for x in W)
    M=[[W[i][j] for i in range(4)] for j in range(3)]+[[Q(1)]*4]; pi=solve(M,[Q(0)]*3+[Q(1)]); one=[Q(1)]*2
    S=sum(vm(vm(vm(pi[2:],A1),J1),A0))-sum(vm(vm(vm(pi[:2],A0),J0),A1)); D=G*R+G*g+R*g
    F=G**2*g**2*R*(p-r)*(2*G*p*(1-p)+R*(p*(1-r)+r*(1-p)))/((G+R)*D); bad+=S!=F
print("400 random points with exact fractions, formula wrong in",bad)
