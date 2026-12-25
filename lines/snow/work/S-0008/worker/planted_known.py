# The old planted tests once more, with the new climb and the real rule (weights >= 0, weight of 0 as asked).
from planted2 import *
import odds_engine as o
from planted_unseen import FAM
ok=[]
def test(t,v):ok.append(bool(v));print(t.ljust(92),"PASS" if v else "FAIL",flush=True)
def rule(F,pairs,free=None):
    n=2*F.kinds+1;b=np.zeros(n*F.kinds*(F.kinds-1)//2)
    for q in pairs:b[q*n]=1e-3
    if free is not None:b[free]=-1e3
    return b
W,_,_=o.f1_weights([0,1],[[-2/3,0],[0,2/3]]);test("T1a (1+A+B)/3 comes back",np.allclose(W[0,1],[1/3,1/3,0,1/3,0]))
T,R=shared(.9,.05,0,0);test("T1b the +9/+8 table comes back",np.allclose(np.real(o.f1_weights(list(T),R.tolist())[0][0,1]),[.05,0,.9,0,.05]))
F,x,pr=swallow(1/3,1/3,0,[0,1,2]);w=weights(F,x)[0];test("T2a the swallowing table comes back",np.allclose(w[:7],[1/3,1/3,0,1/3,0,0,0]) and np.allclose(w[7:14],[0,0,0,0,0,1,0]) and np.allclose(w[14:],[0,0,0,0,0,1,0]))
test("T2b it passes with one cancelling pair asked, not with two",(w-rule(F,(0,))).min()>-1e-9 and (w-rule(F,(0,1))).min()<-1e-9)
G=Two();h,_=hunt(G,rule(G,(0,)),np.random.default_rng(186),20,first=False,ask=(0,));test("T1c two-kind search: %d of 20 starts"%len(h),h)
h,_=hunt(F,rule(F,(0,)),np.random.default_rng(187),100,first=False,ask=(0,));h=np.array(h);test("T2c F2 line, one cancelling pair: free %d of 50, face %d of 50 starts"%((h%2==0).sum(),(h%2==1).sum()),len(h))
F=F1r();own_=[(np.eye(10)[1+3*K+i],0.) for K in range(3) for i in range(3) if i!=K];hit=[]
for j in range(21):
    r=np.random.default_rng(188+j);
    for z in range(3):
        b=rule(F,(0,1),j);y,s=climb(F,start(F,r,own_),b,own_);w=weights(F,y)[0]
        if s>=-1e-9 and w[j]<-1e-3 and cond(F,y)<=1e8:hit.append((j,w[j],np.delete(w,j).min(),w[::7]))
h=max(hit,key=lambda v:v[2]) if hit else None
test("T3a corrected: own poles, one weight free: %d of 63 starts"%len(hit),hit)
if hit:print("    e.g. weight no. %d = %.3f, all others >= %.1e, weights of 0"%h[:3],np.round(h[3],4))
b=rule(F,(0,1));r=np.random.default_rng(189);S=[climb(F,start(F,r,own_),b,own_)[1] for z in range(20)];test("T3b own poles, all weights >= 0: nothing in 20 starts (best %.1e)"%max(S),max(S)<-1e-9)
d=1e-4     # near-hit of critic 1, through the exact formulas only: its places lie outside the box
W,c,_=o.f1_weights([0,-1,-1/d],[[1,0,0],[0,-.5,0],[d,0,-(d-1)**2/d]]);m=min(np.real(W[k]).min() for k in W);test("T4 near-hit: least weight %.2e, not a candidate"%m,-1e-4<m<-1e-9)
print("ALL PASS" if all(ok) else "A TEST FAILED")
