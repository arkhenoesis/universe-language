# The test of N10, as fixed in plan_test_of_N10.md. Every start is written down when it ends. "--check": planted tables only.
import sys,time,json,traceback
from multiprocessing import Pool
from planted2 import *
import exact_hit as X
WAY={1:(0,7),2:(0,10),3:(0,11)}                 # 0 in AB, and in AC: 0, B, B^2
FAM={"F1 real":(F1r,191,200),"F1 complex":(F1c,192,200),"F2 hyperbola":(F2h,193,200),"F2 line":(F2l,194,100)}
def one(F,b,r,z):
    "the climb of plan v4: odd starts on a face first, then freely"
    E=F.face(r) if z%2 else ();x,s=climb(F,start(F,r,E),b,E)
    if s<-1e-9 and len(E):x,s=climb(F,x,b)
    return x,s
def job(a):
    fam,way,z=a;C,seed,_=FAM[fam];o=dict(family=fam,way=way,number=z,face=z%2);t=time.time()
    try:
        F=C();r=np.random.default_rng([seed,way,z]);b=np.zeros(21);b[list(WAY[way])]=10**r.uniform(-3,-.5,2)
        x,s=one(F,b,r,z);w=weights(F,x)[0];c=float(cond(F,x));g=[float(w[i]) for i in WAY[way]]
        cand=bool(w.min()>=-1e-9 and min(g)>=1e-3);o.update(s=float(s),least=float(w.min()),wished=g,cond=c,x=x.tolist(),candidate=cand,listed=cand or bool(w.min()>=-1e-3 and c>1e5))
    except Exception as e:o.update(failed=type(e).__name__)
    if o.get("listed"):
        try:o["judge"]=X.judge(fam,o["x"],0,wish=WAY[way])
        except Exception as e:o["judge"]=["ERROR",type(e).__name__+": "+str(e)[:80]]
    o["seconds"]=round(time.time()-t,2);return o
if __name__=="__main__":
    if "--check" in sys.argv:
        # places of the wished weights, against the names in the exact table
        F=F1r();x=start(F,np.random.default_rng(3));T=X.table("F1 real",[X.Q(float(v)) for v in x],2);w=weights(F,x)[0]
        for i,n in((0,((0,1,1,1),0)),(7,((0,1,2,1),0)),(10,((0,1,2,1),(1,1))),(11,((0,1,2,1),(1,2)))):print("place",i,"is",n,abs(float(T[n[0]][n[1]])-w[i])<1e-9*max(1,abs(w[i])))
        for nm,(F,x,pr),seed in(("T2a, F2 line",swallow(1/3,1/3,0,[0,1,2]),201),("T1a, F1 real",into_F1r(*own(-2/3,2/3),None,3.,[1,-1,1],[0,1,2],0,1),202)):
            b=target(F,x,pr);k=[z for z in range(40) if one(F,b,np.random.default_rng([seed,z]),z)[1]>=-1e-9];print(nm,"found by",len(k),"of 40 starts",flush=True)
        sys.exit()
    L=[(f,w,z) for f,(_,_,n) in FAM.items() for w in WAY for z in range(n)];np.random.default_rng(77).shuffle(L);L=[(str(f),int(w),int(z)) for f,w,z in L]
    t=time.time();n=0
    with open("test_N10.jsonl","w") as o,Pool(2) as P:
        for v in P.imap_unordered(job,L):
            o.write(json.dumps(v)+"\n");o.flush();n+=1
            if time.time()-t>7080:P.terminate();break
    print("finished %d of %d starts in %.0f s"%(n,len(L),time.time()-t))
