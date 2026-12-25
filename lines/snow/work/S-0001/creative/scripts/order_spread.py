# all bracketings and orders of unit/integer single-ray inputs: reachable results vs formula
from functools import lru_cache
import itertools
def Q(v):
  return max(0,2*max(v)-sum(v)) if v else 0
def add(a,b):
  if a[1]==0: return b
  if b[1]==0: return a
  if a[0]==b[0]: return (a[0],a[1]+b[1])
  if a[1]==b[1]: return (0,0)
  return (a[0],a[1]-b[1]) if a[1]>b[1] else (b[0],b[1]-a[1])
@lru_cache(None)
def R(v): # units
  if sum(v)==1: return frozenset([(v.index(1),1)])
  out=set()
  for u in itertools.product(*[range(x+1) for x in v]):
    w=tuple(x-y for x,y in zip(v,u))
    if 0<sum(u)<=sum(w):
      for a in R(u):
        for b in R(w): out.add(add(a,b))
  return frozenset((0,0) if m==0 else (l,m) for l,m in out)
bad=0;tot=0
for n in (2,3,4):
  for v in itertools.product(range(0,5 if n<4 else 4),repeat=n):
    if not 0<sum(v)<=9: continue
    S=sum(v);pred=set()
    for i in range(n):
      o=v[:i]+v[i+1:]
      hi=v[i]-Q(o)
      # parity remainder: others leave Q(o) or odd leftover
      left=max(Q(o),sum(o)%2)
      hi=v[i]-left; lo=max(0,2*v[i]-S)
      for m in range(lo,hi+1):
        if m>0 and (m-S)%2==0: pred.add((i,m))
    if S%2==0 and Q(v)==0: pred.add((0,0))
    tot+=1
    if pred!=set(R(v)): 
      bad+=1
      if bad<6: print(v,"pred",sorted(pred),"got",sorted(R(v)))
print(tot,"bad",bad)
