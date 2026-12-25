"""Pillow K = {x_i>=0, sum=1, |t|^3 <= x1x2x3}. Which of the demands fails?
Quantity c.x + e*t, e>0: the top state is the maximum of a concave function on the triangle."""
import numpy as np
def ext(c, e, sign):
    # maximise sign*(c.x) + e*(x1x2x3)^(1/3) (t takes the sign that helps); softmax coordinates, nested search
    f=lambda x: sign*(x@c)+e*np.cbrt(np.prod(x,axis=-1))
    lo=np.array([-40.,-40.]); hi=np.array([40.,40.])
    for _ in range(60):
        a=np.linspace(lo[0],hi[0],41); b=np.linspace(lo[1],hi[1],41)
        A,B=np.meshgrid(a,b,indexing='ij')
        z=np.stack([A,B,0*A],-1); z-=z.max(-1,keepdims=True); x=np.exp(z); x/=x.sum(-1,keepdims=True)
        v=f(x); i,j=np.unravel_index(v.argmax(),v.shape)
        w=(hi-lo)*0.35; m=np.array([a[i],b[j]]); lo,hi=m-w,m+w
    return x[i,j], v[i,j]
print("A. x1+x2+e*t: top state, bottom state, and distance of the scaled answer X_p from x1+x2")
c=np.array([1.,1.,0.])
for e in (1,.3,.1,.03,.01):
    p,vp=ext(c,e,1); q,vq=ext(c,e,-1); top,bot=vp,-vq
    # X_p=(c.x+e t-bot)/(top-bot); biggest difference from c.x on K, on samples
    r=np.random.default_rng(0).dirichlet([.5]*3,200000); t=np.cbrt(r.prod(1))
    d=max(abs((r@c+s*e*t-bot)/(top-bot)-r@c).max() for s in(1,-1))
    print(f" e={e:5}: top x={np.round(p,5)}, bottom x={np.round(q,5)}, difference {d:.4f}")
print("   limit x1+x2 = 1-X_3 has value 1 on a whole edge: it is not an answer, so the set is not closed.")
print("B. random quantities with t: is the top inside (t not 0)? smallest product x1x2x3 at the top")
rng=np.random.default_rng(1); m=1
for _ in range(200):
    p,_v=ext(rng.normal(size=3),rng.uniform(.5,2),1); m=min(m,p.prod())
print(f" smallest product over 200 trials: {m:.3e} (>0: inside, one top state)")
