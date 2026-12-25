# Lasting charge on a connected web of links with weights: cancel a*A+b*B->0 or change a*A<->b*B.
# Claim: a nonzero charge exists exactly if every ring is balanced.
import random,itertools
from fractions import Fraction as F
R=random.Random(20261225)
def rank(M):
    M=[r[:] for r in M];k=0
    for c in range(len(M[0])):
        p=next((i for i in range(k,len(M)) if M[i][c]),None)
        if p is None: continue
        M[k],M[p]=M[p],M[k]
        for i in range(k+1,len(M)):
            f=M[i][c]/M[k][c];M[i]=[x-f*y for x,y in zip(M[i],M[k])]
        k+=1
    return k
bad=0;cnt=[0,0];oddcancel=0
for _ in range(20000):
    n=R.randint(2,6);q0=[R.choice((-1,1))*R.choice((1,2,3)) for _ in range(n)];links=[]
    for i in range(1,n): links.append((R.randrange(i),i))
    for _ in range(R.randint(0,3)): links.append(tuple(R.sample(range(n),2)))
    plant=R.random()<.5;L=[]
    for a,b in links:
        if plant: wa,wb=abs(q0[b]),abs(q0[a]);s=1 if q0[a]*q0[b]<0 else -1
        else: wa,wb,s=R.randint(1,2),R.randint(1,2),R.choice((1,1,-1))
        L.append((a,b,wa,wb,s))
    M=[[F(0)]*n for _ in L]
    for row,(a,b,wa,wb,s) in zip(M,L): row[a]+=wa;row[b]+=s*wb
    alg=rank(M)<n
    q={0:F(1)};ok=True;st=[0]
    while st:
        x=st.pop()
        for a,b,wa,wb,s in L:
            for u,v,wu,wv in((a,b,wa,wb),(b,a,wb,wa)):
                if u==x:
                    t=-s*q[u]*wu/wv
                    if v not in q:q[v]=t;st.append(v)
                    elif q[v]!=t:ok=False
    bad+=alg!=ok;cnt[ok]+=1
print("webs 20000; with charge",cnt[1],"without",cnt[0],"disagreements",bad)
# rings of pure cancelling with any positive weights
s=0
for _ in range(20000):
    n=R.choice((3,5));M=[[F(0)]*n for _ in range(n)]
    for i in range(n): M[i][i]+=R.randint(1,9);M[i][(i+1)%n]+=R.randint(1,9)
    s+=rank(M)<n
print("odd rings of cancelling, random weights 1..9: with a charge",s,"of 20000")
