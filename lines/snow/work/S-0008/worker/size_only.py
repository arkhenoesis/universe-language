# Is it only the NAME that is open? Same tables, but openness counts sizes only: (largest - smallest size in x+y) <= w*(|x|+|y|).
# "IMPOSSIBLE" is a statement about all whole-size worlds with the triangle rule and these opposites; "possible" is not.
import inspect,time
from fractions import Fraction as F
import open_tables as o
src=inspect.getsource(o.solve).replace("def solve(","def solveS(").replace("abs(a[1]-b[1]) if a[0]==b[0] or not a[1] or not b[1] else a[1]+b[1]","abs(a[1]-b[1])");exec(src,o.__dict__)
t=time.time()
for alls in(0,1):
    for M in(3,4,5,6,7,8):
        W=sorted({F(j,m) for m in range(2,M+1) for j in range(0,m+1)});lo=0;hi=len(W)-1
        while lo<hi:
            mid=(lo+hi)//2
            if o.solveS(M,W[mid],alls):hi=mid
            else:lo=mid+1
        print("opposites %s, table to %d: least size openness that is possible %s%s"%("in all pairs" if alls else "A-B, A-C",M,W[lo],"" if not lo else ", IMPOSSIBLE at %s"%W[lo-1]),flush=True)
        if time.time()-t>75*(alls+1):break
