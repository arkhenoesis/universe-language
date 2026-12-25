"""Critic 1, for critique_plan4.md, question 1. In which patterns of positive weights can every kind cancel at some size?
A heap is a point (a,b,c). A pattern says which answers AB, AC, BC may give (0, A, A2, B, B2, C, C2). Replacing pairs until one kind is left gives all answers with
positive chance (no chance is negative, so nothing is lost). For all patterns with 1 or 2 answers per pair: compare the search over heaps up to size N with the rule
"0 in two pairs, or 0 in one pair XY and for the third kind Z: X or X2 in YZ, or Y or Y2 in XZ"."""
from itertools import combinations, product
ANS=[(0,0)]+[(k,i) for k in range(3) for i in (1,2)]; PAIR=[(0,1),(0,2),(1,2)]; N=5
subs=[s for m in (1,2) for s in combinations(range(7),m)]
def rule(P):
    z=[0 in s for s in P]
    if sum(z)>=2: return True
    if sum(z)==0: return False
    q=z.index(True); X,Y=PAIR[q]; Z=3-X-Y
    has=lambda u,v,k: any(ANS[j][1] and ANS[j][0]==k for j in P[PAIR.index((min(u,v),max(u,v)))])
    return has(Y,Z,X) or has(X,Z,Y)
def search(P):
    H=[h for h in product(range(N+1),repeat=3) if 0<sum(h)<=N]; good={(0,0,0)}; new=True
    while new:                                              # heaps from which 0 can be reached
        new=False
        for h in H:
            if h in good: continue
            for q,(u,v) in enumerate(PAIR):
                if h[u] and h[v]:
                    for j in P[q]:
                        g=list(h); g[u]-=1; g[v]-=1; k,i=ANS[j]; g[k]+=i
                        if tuple(g) in good: good.add(h); new=True; break
                if h in good: break
    return len({u for h in good if sum(x>0 for x in h)==2 for u in range(3) if h[u]})==3
bad=tot=one=0
for P in product(subs,repeat=3):
    if not any(0 in s for s in P): continue
    r,s=rule(P),search(P); tot+=1; bad+=r!=s; one+= r and sum(0 in t for t in P)==1
print("patterns with 0 in at least one pair:",tot,"| rule and search differ:",bad,"| every kind cancels though only one pair gives 0 at once:",one)
