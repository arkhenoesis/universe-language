"""Why does 'share' look like 'floor' in the second forecast? The true list of events, true supply, no gaps."""
import numpy as np, worlds as W, second as Z
for k in ('share 0.3','share 0.5','share 0.7','both ends loose','floor, luck','memory 4 h, luck'):
    d=W.make(k,77,10); ev=d['ev']; no=np.zeros(len(d['P'])); T=d['T']; flat=np.ones(len(T))+1e-6*np.arange(len(T))/len(T)
    i=np.array([e[0] for e in ev]); s=np.array([e[1] for e in ev]); st=np.cumsum(T*W.DT)[i]-np.r_[0,np.cumsum(s)[:-1]]; en=st-s
    F=st.var()/(st.var()+en.var()) if W.KINDS[k] not in 'MN' else np.nan
    a=Z.reset(T,no,ev,flat); b=Z.reset(T,no,ev,d['b'])
    print(f"{k:20s} F {F:.2f} true list, no index control: inside {a[0]:+.3f} outside {a[2]:+.3f} ratio {a[2]/a[0]:+.2f} | with index control ratio {b[2]/b[0]:+.2f} | found A ratio {(lambda c:c[2]/c[0])(Z.reset(T,no,W.ruleA(d['b']),d['b'])):+.2f} without index control {(lambda c:c[2]/c[0])(Z.reset(T,no,W.ruleA(d['b']),flat)):+.2f}")
