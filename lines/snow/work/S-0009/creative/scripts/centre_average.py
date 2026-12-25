# (a) First order, round sheets: ln sigma = 1 - A on the ring a<t<b (t=r^2), 1 elsewhere. K: all lam_j >= 0, lam_j = mean of ln sigma with weight t^j (1-t)^2.
#     Average seen from a centre at distance R: mix of lam_j with weights (1-R^2)^4 C(j+3,3) R^(2j). Largest allowed depth A for both.
# (b) Are the cases "mean ln sigma >= 0 for all n, but no K" real?
from ringtools import *
from scipy.special import comb
j=np.arange(400)
for a,b in((.3,.4),(.2,.6),(.45,.55),(.05,.9)):
    m=np.array([(I(q+2,b)-I(q+2,a))/I(q+2,1)for q in j]);W=[(1-x)**4*comb(j+3,3)*x**j for x in np.linspace(0,.9,400)]
    print("ring %.2f..%.2f: K allows depth A <= %.4f, averages from all centres allow A <= %.4f"%(a,b,1/m.max(),1/max(w@m for w in W)))
rng=np.random.default_rng(8);c=0
for _ in range(1500):
    m=rng.integers(1,4);r=np.sort(rng.uniform(.1,.95,m));h=rng.uniform(.5,2)*rng.uniform(-1,1,m+1);h-=min(min(M(r,h,n)/I(n,1)for n in ns),h[-1]);p=P(r,np.exp(h),41);q=2+p[2:41].argmax()
    if p[q]>1e-9:
        c+=1
        if c<4:print("ln mean fails: P_%d = %.2e, P_1 = %.2f, radii"%(q,p[q],p[1]),r.round(3),"ln sigma",h.round(3))
print("sheets scaled to smallest ln mean = 0 (or rim = 1): %d of 1500 break K"%c)
