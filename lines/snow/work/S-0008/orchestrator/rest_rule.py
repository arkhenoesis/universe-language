"""Own check of the rule 'a rest of one partner' (S-0008, worker). Whole sizes. Equal kinds add. Different kinds:
A r + B s = {0} or any A i (1<=i<=r) or any B j (1<=j<=s). Is grouping free, for 3 and 4 kinds? What does the sum still say? Orchestrator."""
from itertools import product
def add(x,y,full=True):
    if x==0: return {y}
    if y==0: return {x}
    (k,r),(l,s)=x,y
    if k==l: return {(k,r+s)}
    if full: return {0}|{(k,i) for i in range(1,r+1)}|{(l,j) for j in range(1,s+1)}
    return {(k,i) for i in range(1,r+1)}|{(l,j) for j in range(1,s+1)}|({0} if r==s else set())   # 0 only for equal sizes
def many(X,y,left,f):
    out=set()
    for x in X: out|=add(x,y,f) if left else add(y,x,f)
    return out
for f in(True,False):
    for n,M in((2,6),(3,6),(4,5)):
        V=[0]+[(k,r) for k in range(n) for r in range(1,M+1)]; bad=0; ex=None
        for x,y,z in product(V,repeat=3):
            if many(add(x,y,f),z,True,f)!=many(add(y,z,f),x,False,f):
                bad+=1; ex=ex or (x,y,z)
        print('0 always possible' if f else '0 only if sizes are equal','| kinds',n,'sizes to',M,'triples',len(V)**3,'failures',bad,ex or '')
