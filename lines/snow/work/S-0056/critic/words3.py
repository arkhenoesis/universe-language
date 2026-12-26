"""The proposed lock: ten minima, one main number, borders fixed at 0.152 and 0.167. Share of each word on invented Suns and on real false pairs."""
from suns import *
use=range(10); LO,HI=.152,.167
say=lambda x:"as printed %3.0f  weaker %3.0f  no link as printed %3.0f"%(100*np.mean(x>=HI),100*np.mean((x>=LO)&(x<HI)),100*np.mean(x<LO))
x=np.array([stat(real_false(use=use)["M"],"pairs") for _ in range(1000)]); print("real false pairs (1000)      ",say(x),"| 95 %% %.4f 97.5 %% %.4f"%(np.quantile(x,.95),np.quantile(x,.975)),flush=True)
x=np.array([stat(real_false(use=[i for i in use if i not in(6,8,9)])["M"],"pairs") for _ in range(400)]); print("without 1944, 1964, 1976: no link %.4f +- %.4f"%(x.mean(),x.std()),flush=True)
for p in (.1,.15,.2,.3,.5): x=np.array([stat(real_false(p,"months",use)["M"],"pairs") for _ in range(120)]); print("real false pairs, planted %.2f"%p,say(x),"| mean %.4f +- %.4f"%(x.mean(),x.std()),flush=True)
for k,p in (("sides",.3),("sides",.5),("sides",.75),("drift",.3),("drift",.5),("offset",.5),("big",.5),("some",.5),("days",.3),("days",.5)):
    x=np.array([stat(measure(invented(p,k,use)[0],"M"),"pairs") for _ in range(60)]); print("invented %-7s %.2f        "%(k,p),say(x),"| mean %.4f"%x.mean(),flush=True)
