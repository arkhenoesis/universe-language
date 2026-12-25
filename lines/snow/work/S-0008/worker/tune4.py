# Tuning, part 4: the known tables T1a, T1b, T2a as targets inside the families of the search.
import sys,time
from planted2 import *
n=int(sys.argv[1]);J={
"T2a in F2 line":swallow(1/3,1/3,0,[0,1,2]),
"T1a in F1 real":into_F1r(*own(-2/3,2/3),None,3.,[1,-1,1],[0,1,2],0,1),
"T1b in F1 real":into_F1r(*shared(.9,.05,0,0),None,3.,[1,-1,1],[0,1,2],0,1),
"T1a in F2 hyperbola":into_F2h(*own(-2/3,2/3),3.,1,[0,1,2]),
"T1b in F2 hyperbola":into_F2h(*shared(.9,.05,0,0),3.,1,[0,1,2])}
for nm in [list(J)[int(i)] for i in sys.argv[2:]]:
    F,x,pr=J[nm];b=target(F,x,pr);w=weights(F,x)[0].reshape(3,7)
    r=np.random.default_rng(120);t=time.time();h,S=hunt(F,b,r,n,first=False);h=np.array(h)
    print(nm,"in box",valid(F,x),"cond %.0f"%cond(F,x),"weights",np.round(w[pr[0]],3),"\n   found: free %d, face %d of %d each; %.2f s each"%((h%2==0).sum(),(h%2==1).sum(),n//2,(time.time()-t)/n),flush=True)
