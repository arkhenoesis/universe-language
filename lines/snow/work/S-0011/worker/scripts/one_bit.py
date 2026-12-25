# One hidden bit, no assumption on the products. Checks of the hand results of push.md. Shares a (up) and b = 1-a (down); side effects g0, g1:
# the push also multiplies BOTH hidden flips at x = 0 by e^(g0 f) and at x = 1 by e^(g1 f) (a balanced machine still obeys the rule then).
from engine import *
r=np.random.default_rng(11);T=np.linspace(.03,12,40)
def direct(u,d,k,a,g0=0,g1=0,ts=T,e=1e-4):
    "step misfit from the definition"
    k=np.array(k,float);W=build(*two(u,d,k));p=rest(W);x=X(2);m=x@p;P=[build(*two(np.array(u)*np.exp(s*a*e),np.array(d)*np.exp(-s*(1-a)*e),k*np.exp(s*e*np.array([g0,g1])))) for s in(1,-1)]
    return np.array([(x@expm(P[0]*t)@p-x@expm(P[1]*t)@p)/(2*e)-((m-m*m)-(x@expm(W*t)@(x*p)-m*m)) for t in ts])/(m-m*m)
def facts(u,d,k):
    q=two(u,d,k);W=build(*q);p=rest(W);J=current(q[0],q[1],p)[0];return q,W,p,J,2*(q[0]@p[:2])
rnd=lambda:(np.exp(r.normal(0,1,2)),np.exp(r.normal(0,1,2)),np.exp(r.normal(0,1,(2,2))))
# 1 three jumps at once: down-up-down against up-down-up
w=0
for _ in range(5000):
    u,d,k=rnd();q,W,p,J,ev=facts(u,d,k);w=max(w,abs((d*u*d)@p[2:]-(u*d*u)@p[:2]+J*(u[0]*d[0]-u[1]*d[1])))
print("1. density of (down,up,down) minus (up,down,up) in one instant = -J (u0 d0 - u1 d1): 5000 machines, largest error %.1e"%w)
# balance: J = 0 means heat 0
w=0
for _ in range(2000):
    u,d,k=rnd();k[1,1]=k[0,1]*k[1,0]*u[0]*d[1]/(k[0,0]*u[1]*d[0]);q,W,p,J,ev=facts(u,d,k);w=max(w,abs(J),abs(heat(W,p)))
print("   loop law on: largest |J|, heat %.1e"%w)
# 2 full family that is silent to a push with split a: a du = b dd, K1-K0 = (a u0 - b d0)/(a b)
w=0;lo=9;n=0;off=[]
while n<150:
    a=r.uniform(.05,.95);b=1-a;u=np.exp(r.normal(0,1,2));d0=np.exp(r.normal());d=np.array([d0,d0-a*(u[0]-u[1])/b]);K=(a*u[0]-b*d0)/(a*b)
    if d[1]<.05:continue
    K0=max(0,-K)+np.exp(r.normal());K1=K0+K;s=r.uniform(.05,.95,2);k=np.array([[s[0]*K0,s[1]*K1],[(1-s[0])*K0,(1-s[1])*K1]]);q,W,p,J,ev=facts(u,d,k)
    if abs(J)<1e-3 or abs(np.log(u[0]/u[1]))<.2:continue
    n+=1;w=max(w,np.abs(direct(u,d,k,a)).max());lo=min(lo,arrow(W,2,r,k=4)/abs(J));off.append(min(np.abs(direct(u,d,k,c)).max()/abs(J) for c in(0.,1.)))
print("2. engines silent to the push with split a: 150 built, largest misfit %.1e; least arrow in the record / J %.1e; same engines, push on up or down rates only: least largest misfit / J %.1e"%(w,lo,min(off)))
# 3 slope and bend for one-sided pushes
u,d,k=[1.3,1.3],[.4,2.],[[1,3],[.5,1]];q,W,p,J,ev=facts(u,d,k);v=formula(*q,1.,(1e-2,))[0];print("3. up rates only, u0 = u1: step misfit / t^3 = %.5f, by hand J u (d0-d1)/6 = %.5f"%(v/1e-6,J*1.3*(d[0]-d[1])/6))
# 4 limits of the blind family
print("4. blind family u = 2,1 d = 1,2 k = [[1,6],[4,1]] times s; misfit in units of the variance, share 1/2")
u=np.array([2.,1]);d=np.array([1.,2]);k0=np.array([[1.,6],[4,1]]);a=b=.5
for s in(1e-3,1e-2,1e-1,1,10,100,1000):
    q,W,p,J,ev=facts(u,d,s*k0);P0,P1=p[:2].sum(),p[2:].sum();ub,db=u@p[:2]/P0,d@p[2:]/P1;K=s*k0.sum(0);var=P0*P1
    fast=-J*(a*(u[0]-u[1])/K[0]-b*(d[0]-d[1])/K[1])/(ub+db)/var;pp=p[:2]+p[2:];kap=s*sum((k0[h]*np.array([p[h],p[2+h]])).sum()/pp[h] for h in(0,1));mh=u/(u+d);slow=-J*(mh[0]-mh[1])/kap/var
    ts=np.r_[np.linspace(.02,10,60)/min(1,1),np.linspace(.01,8,60)/min(1,s)];M=formula(*q,.5,ts)/var;i=np.abs(M).argmax()
    print("   s %6g: heat per event %.4f, largest misfit %+.2e, late misfit %+.2e | by hand fast %+.2e slow %+.2e"%(s,heat(W,p)/ev,M[i],formula(*q,.5,(60/min(1,s),))[0]/var,fast,slow))
print("   strong drive, k = [[1,K],[K,1]] :",end="")
for K in(10.,1e2,1e3,1e4,1e5):
    q,W,p,J,ev=facts(u,d,np.array([[1,K],[K,1]]));m=p[2:].sum();M=np.abs(formula(*q,.5,T)).max()/(m-m*m);print("  K %g: heat per event %.2f (ln K = %.2f) misfit x K %.3f"%(K,heat(W,p)/ev,np.log(K),M*K),end=";")
# 5 side effects on the hidden flips
print("\n5. side effects")
w=0
for _ in range(100):
    u,d,k=rnd();k[1,1]=k[0,1]*k[1,0]*u[0]*d[1]/(k[0,0]*u[1]*d[0]);w=max(w,np.abs(direct(u,d,k,r.uniform(),*r.normal(0,1,2))).max())
print("   100 balanced machines, any g0 g1: largest misfit %.1e (the rule stays a fair test)"%w)
u,d=[2,1],[1,2];k=[[1,3],[3,1]];q,W,p,J,ev=facts(u,d,k)
print("   blind engine u 2,1 d 1,2 k [[1,3],[3,1]]: J %.4f heat per event %.4f arrow %.1e; largest misfit g=(0,0): %.1e, g=(1,0): %.1e, g=(.5,-.5): %.1e, g=(.3,-.3): %.1e"%(J,heat(W,p)/ev,arrow(W,2,r),*[np.abs(direct(u,d,k,.5,*g)).max() for g in((0,0),(1,0),(.5,-.5),(.3,-.3))]))
w=0
for _ in range(100):
    u,d,k=rnd();a=r.uniform();w=max(w,np.abs(direct(u,d,k,a,a,a-1)).max())
print("   100 random engines, push changes only the leaving rates of x=0 (all by e^(af)) and of x=1 (all by e^(-bf)): largest misfit %.1e"%w)
lo=9;n=0
for _ in range(20000):                                                      # |g0| < a, |g1| < 1-a : slope at time 0 against the hand formula, must keep its sign
    u,d,k=rnd();d=u.prod()/u*np.exp(r.normal())/u.mean();a=r.uniform();g0=a*r.uniform(-1,1);g1=(1-a)*r.uniform(-1,1);A,B=a-g0,1-a+g1;c=A*(u[0]-u[1])-B*(d[0]-d[1]);n+=c*(u[0]-u[1])>0
print("   blind family, |g0| < a and |g1| < 1-a: bracket keeps the sign of u0-u1 in %d of 20000"%n)
