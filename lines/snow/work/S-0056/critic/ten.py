"""The proposed main number on the ten test minima 1878-1976: pairs in each minimum, lines, words, and the size of a minimum."""
from suns import *
n=[int(near(withL(o,0*o[:,0]),withL(q,0*q[:,0]),136.4,25,0)[1].sum()) for o,q in F]; w=[int(near(withL(o,0*o[:,0]),withL(q,0*q[:,0]),14,20,1)[1].sum()) for o,q in F]
print("true pairs per minimum (counts only, no longitude), main:",n,"sum of ten",sum(n[:10])); print("   14 days:",w,"sum of ten",sum(w[:10]))
use=range(10); Z=[real_false(use=use) for _ in range(500)]
for m in MEAS:
    z=[stat(q[m],"pairs") for q in Z]; print(m,"no link %.4f +- %.4f, 95 %% %.4f, 97.5 %% %.4f"%(np.mean(z),np.std(z),np.quantile(z,.95),np.quantile(z,.975)))
q=np.array([[a.sum(),b.sum()] for z in Z for a,b in z["M"]]); q=q[q[:,1]>=20]; r=q[:,0]/q[:,1]
for a,b in ((20,300),(300,1000),(1000,2500),(2500,99999)):
    s=(q[:,1]>=a)&(q[:,1]<b); print("   pairs in a false minimum %d-%d: near share %.3f +- %.3f (n %d)"%(a,b,r[s].mean(),r[s].std(),s.sum()))
A=np.quantile([stat(z["M"],"pairs") for z in Z],.975); B={p:np.quantile([stat(real_false(p,"months",use)["M"],"pairs") for _ in range(120)],.025) for p in (.3,.5)}
print("A %.4f, B(0.3) %.4f, B(0.5) %.4f"%(A,B[.3],B[.5]))
for k,p in (("none",0),("months",.1),("months",.15),("months",.2),("months",.3),("months",.5),("sides",.5),("sides",.75),("drift",.5)):
    x=np.array([stat(measure(invented(p,k,use)[0],"M"),"pairs") for _ in range(80 if p else 160)]); b=B[.3]
    print("%-7s %.2f  %.4f+-%.4f  LINK %3.0f  WEAK %3.0f  NO %3.0f  between %3.0f"%(k,p,x.mean(),x.std(),100*np.mean((x>A)&(x>=b)),100*np.mean((x>A)&(x<b)),100*np.mean((x<b)&(x<=A)),100*np.mean((x<=A)&(x>=b))),flush=True)
