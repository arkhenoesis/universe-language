# Exact: probability that rest-only fold of a random order of v names the largest, vs v
from functools import lru_cache
from math import comb
def run(v):
  @lru_cache(None)
  def f(rem,l,m):
    s=sum(rem)
    if s==0: return {(l if m else -1):1.0}
    out={}
    for i,x in enumerate(rem):
      if x:
        r=rem[:i]+(x-1,)+rem[i+1:]
        a=(i,1) if m==0 else ((l,m+1) if l==i else ((l,m-1) if m>1 else (-1,0)))
        for k,p in f(r,*a).items(): out[k]=out.get(k,0)+p*x/s
    return out
  return f(tuple(v),-1,0)
for v in [(5,4),(5,4,4),(8,6,6),(12,9,9),(11,5,5),(9,5,5),(20,15,15)]: 
  d=run(v); print(v,{k:round(p,3) for k,p in sorted(d.items())})
