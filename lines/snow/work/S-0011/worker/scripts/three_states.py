# Three hidden states, all products u_h d_h = 1. Engines whose record has no arrow are built from a symmetric table H (hand part of push.md):
#   A0 = U + H Y0,  A1 = D + U H U Y1,  Y0, Y1 symmetric, p0 = H 1, p1 = U H u,  J_h = sum_j H_hj (u_h - u_j).
# Then the push: ask X W^n w = 0 for n = 1..4, w = (a J ; (1-a) J). Aimed search with hedges against the empty cases.
import sys,time
from scipy.optimize import least_squares
from engine import *
r=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def sym(y,q,b):                                                         # symmetric table with off-diagonals y and Y q = b
    Y=np.array([[0,y[0],y[1]],[y[0],0,y[2]],[y[1],y[2],0]],float);return Y+np.diag((b-Y@q)/q)
def make(q):
    u=np.exp(q[:3]);d=1/u;H=np.array([[q[3],q[6],q[7]],[q[6],q[4],q[8]],[q[7],q[8],q[5]]]);p0=H.sum(1);G=H*np.outer(u,u);p1=G.sum(1);s=p0.sum()+p1.sum();H=H/s;G=G/s;p0=p0/s;p1=p1/s
    A0=np.diag(u)+H@sym(q[9:12],p0,-u);A1=np.diag(d)+G@sym(q[12:15],p1,-d);return u,d,A0,A1,np.r_[p0,p1],H
off=~np.eye(3,dtype=bool)
def res(q,mode,full=False):
    u,d,A0,A1,p,H=make(q);W=build(u,d,A0,A1);J=current(u,d,p);x=X(3);sc=np.abs(np.diag(W)).max();R=[]
    for a in((.5,) if mode=="half" else (0,1)):
        v=np.r_[a*J,(1-a)*J]/(np.abs(J).max()+1e-9)
        for n in range(4 if mode=="half" else 5):v=W@v/sc;R.append(x@v)
    h=lambda v,b:np.maximum(0,b-v)*3
    P=np.r_[h(p,.03)*10,h(A0[off],.03),h(A1[off],.03),h(abs(u[[0,0,1]]-u[[1,2,2]]),.25),h(np.array([np.abs(J).max()]),.02)*20,np.maximum(0,np.abs(q[:3])-2),np.maximum(0,sc-40)/10]
    return (np.array(R),P) if full else np.r_[R,P]
if __name__=="__main__":
    t=time.time();T=np.linspace(.05,20,40)
    for mode in("half","all"):
        n=0;best=None;tries=0
        while time.time()-t<(45 if mode=="half" else 100):
            tries+=1;q=np.r_[r.normal(0,.7,3),r.uniform(.3,1.5,3),r.normal(0,.3,3),r.normal(0,3,6)]
            try:z=least_squares(res,q,args=(mode,),max_nfev=150,xtol=1e-15,ftol=1e-15,gtol=1e-15)
            except (ValueError,np.linalg.LinAlgError):continue
            if best is None or z.cost<best.cost:best=z
            if z.cost<1e-22:
                n+=1
                if n<=3:
                    u,d,A0,A1,p,H=make(z.x);W=build(u,d,A0,A1);J=current(u,d,p)
                    print("  found: u",np.round(u,3),"J",np.round(J,3),"heat %.3f"%heat(W,p),"arrow %.1e"%arrow(W,3,r),"misfit",["%.1f: %.1e"%(a,np.abs(answer_minus_rule(u,d,A0,A1,a,T)).max()) for a in(.5,.2,1.)],"least hidden rate %.3f"%min(A0[off].min(),A1[off].min()),"\n     q =",z.x.tolist(),flush=True)
        print("push with share 1/2" if mode=="half" else "push with every share",": %d engines in %d tries; best remainder %.1e"%(n,tries,best.cost),flush=True)
