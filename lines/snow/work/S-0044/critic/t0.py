from lab import *
rng=np.random.default_rng(1)
for cx in (False,True):
    p=Prob(3,2,5.,cx=cx,oa=4); v=p.rand(rng); f,g=p.fg(v); d=rng.normal(size=len(v)); e=1e-5
    print('grad',cx,(p.fg(v+e*d)[0]-p.fg(v-e*d)[0])/2/e,g@d)
for a in [dict(dp=2,dq=2,cx=True,fail=False),dict(dp=2,dq=2,fail=False),dict(dp=4,dq=4,fail=False),dict(dp=4,dq=4,kap=KS),dict(dp=4,dq=4,kap=12.8),dict(dp=6,dq=6,kap=KS),dict(dp=8,dq=8,kap=KS)]:
    p=Prob(**a); t=time.time(); r=[p.solve(p.rand(rng))[:2] for _ in range(1 if a['dp']>4 else 6)]; print(a,[(round(F,6),round(P,5),round(F-p.kap*P,6)) for F,P in r],round((time.time()-t)/len(r),2),'s/start',flush=True)
print(C0,KS,R6)
