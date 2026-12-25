from engine import *
r=np.random.default_rng(1);T=np.array([.05,.3,1,3,10]);w1=w2=w3=0
for _ in range(200):                                                    # any n, any shares, not only blind
    n=int(r.integers(2,5));u,d=np.exp(r.normal(0,1,(2,n)));A=[]
    for x in(0,1):
        a=np.exp(r.normal(0,1,(n,n)));np.fill_diagonal(a,0);A.append(a-np.diag(a.sum(0)))
    a=r.uniform(0,1,n);w1=max(w1,np.abs(answer_minus_rule(u,d,*A,a,T)-formula(u,d,*A,a,T)).max())
print("hand formula against the definition, 200 random engines with 2 to 4 hidden states, any shares: largest difference %.1e"%w1)
def show(nm,q,shares=(.5,.2,1.)):
    W=build(*q);p=rest(W);J=current(q[0],q[1],p);print("%-34s J = %.4f heat = %.4f arrow in the record %.1e | largest misfit for share"%(nm,abs(J).max(),heat(W,p),arrow(W,2,r))," ".join("%.1f: %.1e"%(a,np.abs(answer_minus_rule(*q,a,np.linspace(.05,8,25))).max()) for a in shares))
show("silent reader (3,1 / 1,3)",two([1,1],[1,1],[[3,1],[1,3]]))
show("silent to the push only",two([2,3],[1,2],[[1,3],[1,1]]))
show("the same, k = 1.5,.5 / 1,3",two([2,3],[1,2],[[1.5,1],[.5,3]]))
show("silent to the record only",two([2,1],[1,2],[[1,3],[1,1]]))
# aimed attack: least misfit over time, per unit of loop current, inside the blind family with |ln u0/u1| = c, all rates 1/20 .. 20
from scipy.optimize import minimize
def misfit(q,c):
    q=3*np.tanh(q/3);u=np.exp([q[0]+c/2,q[0]-c/2]);d=np.exp([q[1]-c/2,q[1]+c/2]);Q=two(u,d,np.exp(q[2:6]).reshape(2,2));a=.5*(1+np.tanh(q[6]));J=abs(current(u,d,rest(build(*Q)))).max()
    return np.log(np.abs(formula(*Q,a,(.1,.3,1,3,10,30))).max()/J),J,a
for c in(.1,.5,2.):
    b=(9,)
    for s in range(30):
        z=minimize(lambda q:misfit(q,c)[0]+max(0,np.log(1e-3/misfit(q,c)[1])),r.normal(0,1,7),method="Nelder-Mead",options=dict(maxiter=500));v=misfit(z.x,c);b=min(b,v,key=lambda t:t[0])
    print("attack: ln(u0/u1) = %.1f: least (largest misfit over six times)/J = %.2e, at J = %.4f, share %.2f"%(c,np.exp(b[0]),b[1],b[2]),flush=True)
