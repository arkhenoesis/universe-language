"""Can counted ice tell a half-life of 268 from 302 years? Invented numbers only.
ln(activity) = -ln2*t/T + offset (past air, common) + noise. Signal = ln2*t*(1/268-1/302)."""
import numpy as np
d=np.log(2)*(1/268-1/302)
print("signal in ln(activity): 300 y %.3f, 500 y %.3f, 1000 y %.3f"%(300*d,500*d,1000*d))
def sig(t,err,air,free):
    t=np.array(t,float); C=np.diag(np.full(len(t),err**2))+air**2*np.exp(-np.abs(t[:,None]-t)/200)   # past air wanders, memory 200 y
    W=np.linalg.inv(C); X=np.vstack([d*t,np.ones(len(t))]).T if free else (d*t)[:,None]
    return 1/np.sqrt(np.linalg.inv(X.T@W@X)[0,0])
sets={"4 samples 300-1000":[300,500,750,1000],"8 samples 100-1000":np.linspace(100,1000,8),"4 samples 100-400":[100,200,300,400]}
print("standard errors between the two half-lives (known start / free start)")
for n,t in sets.items():
    for err in (.03,.07,.15):
        print("%-20s error %2.0f%% :"%(n,100*err)," ".join("air +-%.0f%%: %.1f / %.1f ;"%(100*a,sig(t,err,a,0),sig(t,err,a,1)) for a in (0,.05,.1)))
