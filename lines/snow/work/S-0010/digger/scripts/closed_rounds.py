"""What do links tell when every place adds a private unknown?
Kinds = clock numbers 0..k-1. Link between places i,j holds a true kind x_ij and
is read as x_ij + g_i + g_j (link without direction) or x_ij + g_i - g_j (with).
Count: classes of tables that no choice of private unknowns can turn into each
other = k^links / (number of distinct changes). Brute force."""
from itertools import combinations, product
def classes(n,k,sign,selflinks=False):
    E=list(combinations(range(n),2))+([(i,i) for i in range(n)] if selflinks else [])
    ch={tuple((g[i]+sign*g[j])%k for i,j in E) for g in product(range(k),repeat=n)}
    return k**len(E)//len(ch)
def by_trios(n,k,sign):
    """classes seen by looking at all trios one after the other (each trio only up to private unknowns)"""
    E=list(combinations(range(n),2)); ix={e:a for a,e in enumerate(E)}
    ch={tuple((g[i]+sign*g[j])%k for i,j in combinations(range(3),2)) for g in product(range(k),repeat=3)}
    low={x:min(tuple((a+b)%k for a,b in zip(x,c)) for c in ch) for x in product(range(k),repeat=3)}
    seen=set()
    for t in product(range(k),repeat=len(E)):
        seen.add(tuple(low[(t[ix[a,b]],t[ix[a,c]],t[ix[b,c]])] for a,b,c in combinations(range(n),3)))
    return len(seen)
print("links WITHOUT direction: classes for 2, 3, 4 places; and what trios of 4 places tell")
for k in range(2,8):
    c4=classes(4,k,1); t=by_trios(4,k,1) if k<=6 else '-'
    print(f" kinds {k}: {classes(2,k,1)} {classes(3,k,1)} {c4} ; trios {t}", "trios tell all" if t==c4 else ("(trios not computed)" if t=='-' else "trios do NOT tell all"))
print("links WITH direction")
for k in range(2,7):
    c4=classes(4,k,-1); t=by_trios(4,k,-1)
    print(f" kinds {k}: {classes(2,k,-1)} {classes(3,k,-1)} {c4} ; trios {t}", "trios tell all" if t==c4 else ("(trios not computed)" if t=='-' else "trios do NOT tell all"))
print("WITHOUT direction, each place also linked to itself: classes for 1,2,3 places")
for k in range(2,7): print(f" kinds {k}:",[classes(n,k,1,True) for n in(1,2,3)])
