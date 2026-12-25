# The one test on planted tables the climb has not seen. Tables: seed 90. Starts: seeds 9100 + table number. Pass mark: plan_v4.md.
import sys,time
from multiprocessing import Pool
from planted2 import *
PLAN={"F1 real":200,"F1 complex":200,"F2 line":100,"F2 hyperbola":100}
def tables():
    r=np.random.default_rng(90);J=[]
    good=lambda F,x:valid(F,x) and cond(F,x)<=1e6
    def two():
        while 1:
            if r.random()<.5:
                a,b=r.uniform(-1,0),r.uniform(0,1)
                if b-a-1>.05:return ("own poles",)+own(a,b)
            else:
                g,al,be,p,q=r.dirichlet(np.ones(5))
                if g>.05 and 4*p*q<.98 and min(abs(2*p+al-1),abs(2*q+be-1))>.02:return ("shared poles",)+shared(p,q,al,be)
    while len(J)<4:
        g,p,q=r.dirichlet(np.ones(3))
        if g>.05:
            F,x,pr=swallow(p,q,r.integers(2),r.permutation(3))
            if good(F,x):J.append(("swallowing","F2 line",x,pr))
    while len(J)<8:
        nm,T,R=two();i,j=r.permutation(3)[:2];F,x,pr=into_F1r(T,R,None,r.uniform(1.2,15),r.uniform(-5,5,3),list(r.permutation(3)),i,j)
        if good(F,x):J.append(("two kinds, "+nm,"F1 real",x,pr))
    while len(J)<12:
        nm,T,R=two();F,x,pr=into_F2h(T,R,r.uniform(-20,20),r.uniform(-5,5),list(r.permutation(3)))
        if good(F,x):J.append(("two kinds, "+nm,"F2 hyperbola",x,pr))
    for fam in("F1 real","F1 complex","F2 hyperbola"):          # extra: any three-kind table, negative weights and all
        F=FAM[fam];c=0
        while c<4:
            x=start(F,r)
            if cond(F,x)<=1e4:J.append(("extra: three kinds, negative weights",fam,x,(0,1,2)));c+=1
    return J
FAM={"F1 real":F1r(),"F1 complex":F1c(),"F2 line":F2l(),"F2 hyperbola":F2h()}
def job(a):
    i,(nm,fam,x,pr)=a;F=FAM[fam];n=PLAN[fam];b=target(F,x,pr);t=time.time();r=np.random.default_rng(9100+i)
    h,S=hunt(F,b,r,n,first=False);h=np.array(h,int);w=weights(F,x)[0].reshape(3,7)
    return i,nm,fam,n,len(h),int((h%2==0).sum()),int((h%2==1).sum()),(int(h[0])+1 if len(h) else 0),np.round(w[pr[0]],3),cond(F,x),time.time()-t
if __name__=="__main__":
    J=tables()
    if "--list" in sys.argv:
        for i,(nm,fam,x,pr) in enumerate(J):print(i,nm,fam,np.round(x,2),pr,"cond %.0f"%cond(FAM[fam],x),np.round(weights(FAM[fam],x)[0].reshape(3,7)[pr[0]],3))
        sys.exit()
    tot=[0,0]
    with Pool(2) as P:
        for i,nm,fam,n,k,fr,fa,first,w,c,t in P.imap(job,list(enumerate(J)),chunksize=1):
            print("%2d %-38s %-13s found by %3d of %d starts (free %d, face %d; first at start %d)  %4.0f s  cond %.0f  weights %s"%(i,nm,fam,k,n,fr,fa,first,t,c,w),flush=True)
            tot[i>=12]+=k>0
            if i==11:print("PLANTED TABLES FOUND: %d of 12"%tot[0],flush=True)
    print("EXTRA TABLES FOUND: %d of 12"%tot[1])
