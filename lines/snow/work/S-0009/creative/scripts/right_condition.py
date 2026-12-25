# Round sheets of rings. K <=> P_n <= 0 for n>=1. Claim near the even sheet: P_n = - int_0^1 ln sigma(t) t^(n-2) (1-t)^2 dt, t=r^2, n>=2.
from ringtools import *
print("1. first order, 200 random sheets, ln sigma = eps*(random -1..1):")
for e in(1e-2,1e-3,1e-4):
    w=0
    for _ in range(200):
        m=rng.integers(1,5);r=np.sort(rng.uniform(.1,.95,m));h=e*rng.uniform(-1,1,m+1);p=P(r,np.exp(h),9)
        w=max(w,max(abs(p[n]+M(r,h,n))/(e*(I(n,1)))for n in range(2,8)))
    print("   eps %.0e: largest relative error of the formula %.1e"%(e,w))
print("2. inner spot (critic 1): largest P_n, n=2..40")
for s,c in((2,.5),(1.05,.5)):
    for a in(.1,.3,.6):p=P([a],[c,s]);print("   sheet %.2f spot %.1f radius %.1f: %.2e at n=%d"%(s,c,a,p[2:41].max(),2+p[2:41].argmax()))
print("3. critical radius of a spot c in a sheet s: exact, and from ln, 1-1/sigma, sigma-1 averages (n=2)")
def bis(f):
    lo,hi=1e-3,.999
    for _ in range(40):
        a=(lo+hi)/2
        if f(a):lo=a
        else:hi=a
    return lo
for s,c in((1.05,.95),(1.2,.8),(2,.5),(10,.1),(2,.01),(100,.5),(1e4,1e-4)):
    x=bis(lambda a:P([a],[c,s],41)[2:].max()<=0);g=lambda f:bis(lambda a:M([a],[f(c),f(s)],2)>=0)
    print("   s=%g c=%g: exact %.3f | ln %.3f | 1-1/s %.3f | s-1 %.3f"%(s,c,x,g(np.log),g(lambda v:1-1/v),g(lambda v:v-1)))
print("4. random strong ring sheets, rim ring >= 1.05: which average decides K?")
cnt={}
for _ in range(1500):
    m=rng.integers(1,5);C=rng.uniform(.3,3);r=np.sort(rng.uniform(.1,.95,m));s=np.exp(C*rng.uniform(-1,1,m+1));s[-1]=max(1.05,s[-1]);K=P(r,s,41)[2:].max()<=1e-13
    for nm,f in(("ln",np.log),("1-1/s",lambda v:1-1/v),("s-1",lambda v:v-1)):
        A=min(M(r,f(s),n)/I(n,1)for n in ns)>=0;cnt[nm,K,A]=cnt.get((nm,K,A),0)+1
for nm in("ln","1-1/s","s-1"):print("   %-6s"%nm,"K and average ok %d | K, average fails %d | no K, average ok %d | both fail %d"%tuple(cnt.get((nm,k,a),0)for k,a in((True,True),(True,False),(False,True),(False,False))))
