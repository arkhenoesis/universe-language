# Is the answer to a steady push always smaller than the variance in the blind family? Many cases, then a climb against the claim.
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    from first_look import gen,rest,X
def ratio(q,e=1e-4):
    q=np.clip(q,-6,6);u=np.exp(q[:2]);d=np.array([np.exp(q[2]),np.exp(q[2]+q[0]-q[1])]);k=np.exp(q[3:7]).reshape(2,2)
    W=gen(u,d,k);p=rest(W);J=W[1,0]*p[0]-W[0,1]*p[1];m=X@p
    return (X@rest(gen(u,d,k,e))-X@rest(gen(u,d,k,-e)))/(2*e)/(m-m*m),J
r=np.random.default_rng(5);R=np.array([ratio(r.normal(0,2,7)) for _ in range(20000)])
print("20000 blind cases: ratio min %.4f max %.8f ; above 1+1e-6: %d ; ratio>0.9999 with |J|>1e-3: %d"%(R[:,0].min(),R[:,0].max(),(R[:,0]>1+1e-6).sum(),((R[:,0]>.9999)&(abs(R[:,1])>1e-3)).sum()))
best=(0,);lo=(9,)
for s in range(40):
    for sg in(1,-1):
        q=r.normal(0,1.5,7);v=sg*ratio(q)[0]
        for i in range(1500):
            z=q+r.normal(0,.3,7);w=sg*ratio(z)[0]
            if w>v:q,v=z,w
        if sg>0:best=max(best,(v,ratio(q)[1]),key=lambda a:a[0])
        else:lo=min(lo,(-v,ratio(q)[1]),key=lambda a:a[0])
print("climb: largest ratio %.8f (loop current there %.2e); smallest ratio %.5f (loop current there %.3f)"%(best+lo))
