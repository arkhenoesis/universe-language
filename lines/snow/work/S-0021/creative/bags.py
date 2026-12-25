import itertools
ch=[1,2,3,-1,-2,-3]
def z(n):return sum(a*b for a,b in zip(ch,n))==0
R=[n for n in itertools.product(range(7),repeat=6) if 0<sum(n)<=6 and z(n)]
R.sort(key=sum);P=[]
for n in R:
  if not any(all(x<=y for x,y in zip(p,n)) for p in P):P.append(n)
for p in P: print(dict((c,k) for c,k in zip(ch,p) if k))
print(len(P),sum(sum(1 for x in p if x)>=3 for p in P))
