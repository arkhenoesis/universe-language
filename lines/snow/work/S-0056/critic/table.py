from suns import *
import json
KINDS={1:["none","days"],2:["months","sides"],3:["drift","offset"],4:["big","some"]}[SEED]
vote={"W":"pairs","M":"pairs"}
Z=[real_false() for _ in range(400)]; A={m:np.quantile([stat(z[m],vote[m]) for z in Z],.975) for m in MEAS}
B={"W":np.quantile([stat(real_false(.3,"days")["W"],"pairs") for _ in range(200)],.025),"M":np.quantile([stat(real_false(.3,"months")["M"],"pairs") for _ in range(200)],.025)}
print("lines",{m:(round(A[m],4),round(B[m],4)) for m in MEAS},flush=True)
def word(x,m): return "LINK" if x>A[m] and x>=B[m] else "WEAK" if x>A[m] else "NO" if x<B[m] else "?"
for k in KINDS:
    for p in ([0] if k=="none" else [.1,.15,.2,.3,.5]):
        N=200 if k=="none" else 60; c={m:dict(LINK=0,WEAK=0,NO=0) for m in MEAS}; c["W"]["?"]=c["M"]["?"]=0; v={m:[] for m in MEAS}; h=[]
        for _ in range(N):
            S,q=invented(p,k); h.append(q)
            for m in MEAS: x=stat(measure(S,m),vote[m]); v[m].append(x); c[m][word(x,m)]+=1
        print("%-7s %.2f really moved %.2f |"%(k,p,np.mean(h))," | ".join("%s %.3f+-%.4f "%(m,np.mean(v[m]),np.std(v[m]))+" ".join("%s %d"%(w,round(100*n/N)) for w,n in c[m].items()) for m in MEAS),flush=True)
