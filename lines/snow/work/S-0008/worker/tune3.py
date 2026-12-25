# Tuning, part 3: T2c (known swallowing table, one cancelling pair). How much weight of 0 to ask for during the climb?
import sys,time
from climb import *
from tune2 import rule
F=F2l();n=int(sys.argv[1]);b=rule(F,(0,))
for g in sys.argv[2:]:
    for faces in(0,1):
        r=np.random.default_rng(110+faces);t=time.time();c=0;S=[]
        for z in range(n):
            E=F.face(r) if faces else ();b[0]=float(g) if g!="mix" else 10**r.uniform(-3,-.5)
            x,s=climb(F,start(F,r,E),b,E)
            if s<-1e-9 and len(E):x,s=climb(F,x,b)
            S.append(s)
        S=np.sort(S)[::-1];print("ask %s %s: found %d of %d; best misses %s; %.2f s each"%(g,"face" if faces else "free",(S>=-1e-9).sum(),n,np.array2string(S[S<-1e-9][:4],precision=2),(time.time()-t)/n),flush=True)
