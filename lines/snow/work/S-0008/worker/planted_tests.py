# Planted tests of the locked plan. Nothing else. If one fails, the search is not used.
import numpy as np
from scipy.optimize import minimize
from odds_engine import *
ok=[]
def test(name,cond):ok.append(cond);print("%-78s %s"%(name,"PASS" if cond else "FAIL"),flush=True)
# T1a: AB=(1+A+B)/3: A = 1 - (2/3)/t, B = 1 + (2/3)/(t-1)
W,c,_=f1_weights([0,1],[[-2/3,0],[0,2/3]]);w=W[0,1];print("  AB weights (1, A, A^2, B, B^2):",np.round(w,10))
test("T1a  AB = (1+A+B)/3 comes back",np.allclose(w,[1/3,1/3,0,1/3,0]))
# T1b: critic's table AB = .9A^2 + .05B^2 + .05 on the conic, moved to t0 at infinity
s1,s2=10*(1+np.sqrt(.82)),10*(1-np.sqrt(.82));s0=8/9;al,be=s0-s1,s0-s2
x=lambda t:18*t/((1+al*t)*(1+be*t));A=lambda t:1+x(t);B=lambda t:1+(s0+1/t)*x(t)
q=[-1/al,-1/be];res=lambda f,qq:(f(qq+1e-7)*1e-7-f(qq-1e-7)*1e-7)/2
W,c,_=f1_weights(q,[[res(A,qq) for qq in q],[res(B,qq) for qq in q]]);w=W[0,1];print("  AB weights:",np.round(w,6))
test("T1b  AB = (9/10)A^2 + (1/20)B^2 + 1/20 comes back",np.allclose(w,[.05,0,.9,0,.05],atol=1e-5))
r=np.random.default_rng(86);found=0
for z in range(20):
    f=lambda v:9 if np.abs(v).max()>5 else -min(score(f1_weights([0,1],v.reshape(2,2))[0],1))
    m=minimize(f,r.uniform(-5,5,4),method="Nelder-Mead",options=dict(maxiter=4000));W,c,_=f1_weights([0,1],m.x.reshape(2,2));found+=candidate(W,c,1)
test("T1c  two-kind search (20 starts, seed 86) finds tables with chances: %d of 20"%found,found>0)
# T2: swallowing table on F2, t0 on the line at s = 1. Hyperbola: A = 1/3 + (2/3) t, B = 1/3 + (2/3)/t, C = 0
k=np.array([[0,1/3,2/3],[2/3,1/3,0],[0,0,0]]);l=1-k.sum(1);W,c,rs=f2_weights(k,l)
print("  AB",np.round(W[0,1],8),"\n  AC",np.round(W[0,2],8),"\n  BC",np.round(W[1,2],8))
test("T2a  swallowing table comes back (AB=(1+A+B)/3, AC=C, BC=C)",np.allclose(W[0,1],[1/3,1/3,0,1/3,0,0,0]) and np.allclose(W[0,2],[0,0,0,0,0,1,0]) and np.allclose(W[1,2],[0,0,0,0,0,1,0]) and rs<1e-9)
test("T2b  ... is a candidate when one cancelling pair is asked, not when two are",candidate(W,c,1) and not candidate(W,c,2))
r=np.random.default_rng(87);found=0
for z in range(20):
    def f(v):
        if np.abs(v).max()>5:return 9
        kk=v.reshape(3,3);W,c,rs=f2_weights(kk,1-kk.sum(1))
        return 9 if c>1e8 else -min(score(W,1))
    m=minimize(f,r.uniform(-5,5,9),method="Nelder-Mead",options=dict(maxiter=4000));kk=m.x.reshape(3,3);W,c,_=f2_weights(kk,1-kk.sum(1));found+=candidate(W,c,1)
test("T2c  F2 search with ONE cancelling pair asked (20 starts, seed 87) finds tables: %d of 20"%found,found>0)
# T3: own poles on F1, places 0 < 1 < p; outer pair = kinds at 0 and p = pair (0,2)
def own(v):
    if v[0]<1.001 or v[0]>20 or np.abs(v[1:]).max()>5:return None
    return f1_weights([0,1,v[0]],np.diag(v[1:]))
r=np.random.default_rng(88);best_skip=best_all=-9
for z in range(20):
    v0=np.r_[r.uniform(1.001,20),r.uniform(-5,5,3)]
    def fs(v):
        o=own(v)
        if o is None or o[1]>1e8:return 9
        W=o[0];return -min(min(np.r_[W[0,2][1:],W[0,1],W[1,2]]),W[0,1][0],W[1,2][0])
    def fa(v):
        o=own(v)
        if o is None or o[1]>1e8:return 9
        return -min(score(o[0],2)[0],min(w[0] for w in o[0].values()))
    m1=minimize(fs,v0,method="Nelder-Mead",options=dict(maxiter=4000));m2=minimize(fa,v0,method="Nelder-Mead",options=dict(maxiter=4000))
    if -m1.fun>best_skip:best_skip,vs=-m1.fun,m1.x
    best_all=max(best_all,-m2.fun)
W=own(vs)[0];print("  best with the outer weight of 0 free: others >= %.2e, outer weight of 0 = %.4f, middle ones %.4f %.4f"%(best_skip,W[0,2][0],W[0,1][0],W[1,2][0]))
test("T3a  own poles, outer weight of 0 may be negative: a table with all other weights >= 0 and 0 in two pairs",best_skip>=1e-3 and W[0,2][0]<0)
test("T3b  own poles, all weights >= 0 and 0 in all three asked: nothing (best %.2e)"%best_all,best_all<-1e-6)
# T4: critic's near-hit A = x, B = 1/2 + 1/(2x), C = d x^2/(x-1+d), moved to t0 at infinity (x = 1 + 1/t)
d=1e-4;W,c,_=f1_weights([0,-1,-1/d],[[1,0,0],[0,-.5,0],[d,0,-(d-1)**2/d]]);lo,g=score(W,2)
print("  least weight %.3e (expected about -d/2 = %.1e), weights of 0: %s"%(lo,-d/2,np.round([w[0] for w in W.values()],5)))
test("T4   near-hit: least weight near -d/2, and not a candidate",abs(lo+d/2)<d/5 and not candidate(W,c,2))
print("ALL PLANTED TESTS PASS" if all(ok) else "A PLANTED TEST FAILED: the search is not used")
