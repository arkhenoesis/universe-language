# From a candidate to a hit (S-0008, written before any free start). All decisions in exact fractions.
# Every function on the curve is fixed by its values at a few rational points: products of total size n live in a space of
# dimension 3n+1, so 3n+1 points decide them exactly. No residues, no sample error.
from fractions import Fraction as Q
from itertools import product as prod
import mpmath as mp
mp.mp.dps=80
def values(fam,x,n,one):
    "values of A, B, C at 3n+1 rational points; one = 1 in the number type used"
    pts=[one*(2*j+3)/(j+2)*(-1)**j-one*j/7 for j in range(60)];bad=lambda t,L:any(abs(t-z)<one/1000 for z in L);k=[x[-9:][3*K:3*K+3] for K in range(3)]
    if fam=="F1 real":
        L=[0*one,one,x[0]];T=[t for t in pts if not bad(t,L)][:3*n+1];return [[1+sum(k[K][i]/(t-L[i]) for i in range(3)) for K in range(3)] for t in T]
    if fam=="F1 complex":
        T=[t for t in pts if not bad(t,[0*one])][:3*n+1];return [[1+k[K][0]/t+(2*k[K][1]*(t-x[0])-2*k[K][2])/((t-x[0])**2+1) for K in range(3)] for t in T]
    if fam=="F2 line":co=[(a,b,c,1-a-b-c) for a,b,c in k]
    else:co=[(a,1-a/x[0]-c*x[0],c,l) for a,c,l in k]
    T=[one]+[t for t in pts if not bad(t,[0*one,one])][:2*n]
    return [[a/t+b+c*t for a,b,c,l in co] for t in T]+[[a+b+c+l*(j+1) for a,b,c,l in co] for j in range(n)]
def solve(M,Y):
    "Gauss, exact for fractions; columns of Y; None if the functions are dependent"
    n=len(M);M=[list(r)+list(y) for r,y in zip(M,Y)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(M[r][c]))
        if M[p][c]==0:return None
        M[c],M[p]=M[p],M[c];v=M[c][c];M[c]=[e/v for e in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0:f=M[r][c];M[r]=[a-f*b for a,b in zip(M[r],M[c])]
    return [r[n:] for r in M]
def table(fam,x,n,one=Q(1)):
    "chances of all products K^a L^b with a+b = n; answers: 0 or (kind, size)"
    V=values(fam,x,n,one);ask=[(K,a,L,n-a) for K in range(3) for L in range(K+1,3) for a in range(1,n)]
    S=solve([[one]+[v[K]**i for K in range(3) for i in range(1,n+1)] for v in V],[[v[K]**a*v[L]**b for K,a,L,b in ask] for v in V])
    if S is None:return None
    names=[0]+[(K,i) for K in range(3) for i in range(1,n+1)];return {q:{m:S[i][j] for i,m in enumerate(names)} for j,q in enumerate(ask)}
def flat(T):return [T[q][m] for q in sorted(T) for m in T[q]]       # AB, AC, BC; 0, A, A^2, B, B^2, C, C^2
def exact_check(fam,x,need=2,b=None,N=5,wish=None):
    "x: fractions. Returns (True, notes) or (False, reason)"
    V=values(fam,x,2,Q(1));same=[(K,L) for K in range(3) for L in range(K+1,3) if all(v[K]==v[L] for v in V)]
    if same:return False,"equal kinds: %s"%["ABC"[K]+"="+"ABC"[L] for K,L in same]
    T2=table(fam,x,2)
    if T2 is None:return False,"the 7 functions are dependent (a kind is constant, or one follows from the others)"
    w=flat(T2);b=b or [Q(0)]*21;bad=[i for i in range(21) if w[i]<b[i]]
    if bad:return False,"%d weights too small, the least by %.3e"%(len(bad),float(max(b[i]-w[i] for i in bad)))
    if sum(w[i]>0 for i in(0,7,14))<need:return False,"weight of 0 positive in %d pairs, needed %d"%(sum(w[i]>0 for i in(0,7,14)),need)
    if wish and min(w[i] for i in wish)<=0:return False,"a wished weight is 0"
    if any(v!=0 for v in b):return True,"weights only (a test with raised bounds)"
    P={}
    for n in range(2,N+1):
        T=table(fam,x,n)
        if T is None:return False,"functions of size %d dependent"%n
        P.update(T)
    if min(v for d in P.values() for v in d.values())<0 or any(sum(d.values())!=1 for d in P.values()):return False,"a larger product has a bad chance"
    def add(u,v):
        if u==0 or v==0:return {u or v:Q(1)}
        if u[0]==v[0]:return {(u[0],u[1]+v[1]):Q(1)}
        u,v=sorted((u,v));return P[(*u,*v)]
    def mix(d,f):
        o={}
        for m,c in d.items():
            if c:
                for r,e in f(m).items():o[r]=o.get(r,0)+c*e
        return {r:c for r,c in o.items() if c}
    E=[(K,i) for K in range(3) for i in range(1,N-1)];c=0
    for u,v,z in prod(E,E,E):
        if u[1]+v[1]+z[1]<=N:
            c+=1
            if mix(add(u,v),lambda m:add(m,z))!=mix(add(v,z),lambda m:add(u,m)):return False,"grouping fails at %s"%((u,v,z),)
    return True,"weights, cancelling, difference and grouping hold; %d triples up to total size %d"%(c,N)
def judge(fam,x,need=2,b=None,wish=None):
    """wish: places of the two weights that must be > 0 (ways I, II, III to cancel); then need = 0 is the right choice.
    floats in. HIT: exact fractions pass. OPEN, strong: the small weights are exactly 0 to 50 digits on a nearby point, all others above, but no fractions.
    OPEN, weak: neither; the reason of the first rounding that failed and the least weight after the Newton steps are given. Never a hit."""
    why={}
    for D in(1,2,3,4,6,8,10,12,20,30,60,100,1000,10**4,10**6,10**9):
        y=[Q(float(v)).limit_denominator(D) for v in x]
        if max(abs(float(p)-v)/max(1,abs(v)) for p,v in zip(y,x))>1e-3:continue
        try:ok,why_=exact_check(fam,y,need,b,wish=wish)
        except ZeroDivisionError:continue
        if not ok:why.setdefault("first",(D,why_))
        if ok:return "HIT","denominators up to %d, x = %s; %s"%(D,[str(v) for v in y],why_)
    f=lambda y:flat(table(fam,y,2,mp.mpf(1)));B=[mp.mpf(v.numerator)/v.denominator for v in(b or [Q(0)]*21)]
    y=[mp.mpf(float(v)) for v in x];act=[i for i,v in enumerate(f(y)) if abs(v-B[i])<1e-6];free=[i for i,v in enumerate(x) if v!=0]
    if act:                                          # Newton with least steps: the small weights become exactly 0; numbers that are 0 stay 0
        for it in range(9):
            w=f(y);h=mp.mpf(10)**-35;J=mp.matrix(len(act),len(free))
            for c,i in enumerate(free):
                z=list(y);z[i]+=h;u=f(z)
                for r,j in enumerate(act):J[r,c]=(u[j]-w[j])/h
            U,S,Vt=mp.svd_r(J);g=[w[j]-B[j] for j in act]
            s=[sum(U[r,k]*g[r] for r in range(len(act)))/S[k] if S[k]>1e-12*S[0] else 0 for k in range(len(S))]
            for c,i in enumerate(free):y[i]-=sum(Vt[k,c]*s[k] for k in range(len(S)))
        rank=sum(1 for k in range(len(S)) if S[k]>1e-12*S[0])
    w=f(y);m=min(a-c for a,c in zip(w,B));move=max(abs(p-mp.mpf(float(v))) for p,v in zip(y,x))
    if act and m>-mp.mpf(10)**-50 and move<1e-3 and (not wish or min(w[i] for i in wish)>1e-20):
        return "OPEN, strong","%d weights are 0 to 50 digits (rank %d of %d free numbers), all others above; no fractions found. Missing: a proof that this point exists. x = %s"%(len(act),rank,len(free),[mp.nstr(v,50) for v in y])
    r0="first rounding within 1e-3 (denominators up to %d) fails: %s; "%why["first"] if "first" in why else ""
    return "OPEN, weak",r0+"no exact point found nearby: least weight %s after moving by %s"%(mp.nstr(m,5),mp.nstr(move,3))
if __name__=="__main__":
    import numpy as np
    def show(name,want,got):print(("PASS " if got[0]==want else "WRONG ")+name+"\n      -> "+str(got[0])+": "+got[1],flush=True)
    q=Q;sw=lambda p,s:[q(0),s,1-s,1-p,p,q(0),q(0),q(0),q(0)];eq=[q(0),q(1,3),q(2,3)]*2+[q(0)]*3;d=q(1,1000)
    near=[1/d,q(-1),q(0),q(0),q(0),q(1,2),q(0),-d,q(0),(d-1)**2/d]
    print("Exact check on exact points")
    show("swallowing table, one cancelling pair asked: must pass",True,exact_check("F2 line",sw(q(1,3),q(1,3)),1))
    show("the same, two cancelling pairs asked: must fail",False,exact_check("F2 line",sw(q(1,3),q(1,3)),2))
    show("swallowing table with one weight -1e-12: must fail",False,exact_check("F2 line",sw(-q(1,10**12),q(1,3)),1))
    show("two equal kinds: must fail",False,exact_check("F2 line",eq,1))
    show("near-hit of critic 1 with d = 1/1000: must fail",False,exact_check("F1 real",near,1))
    print("Whole way from floats")
    r=np.random.default_rng(5);v=np.array([float(e) for e in sw(q(1,3),q(1,3))])
    show("swallowing table, numbers disturbed by 1e-10: must become a hit","HIT",judge("F2 line",v+1e-10*r.normal(size=9),1))
    show("swallowing table with p = 1/sqrt(7), zeros kept: must become a hit","HIT",judge("F2 line",[0,.3,.7,1-7**-.5,7**-.5,0,0,0,0],1))
    show("near-hit: must not become a hit","OPEN, weak",judge("F1 real",[float(e) for e in near],1))
    show("two equal kinds, disturbed by 1e-10: must not become a hit","OPEN, weak",judge("F2 line",np.array([float(e) for e in eq])+1e-10*r.normal(size=9),1))
    s=.82**.5;s1,s2,s0=10*(1+s),10*(1-s),8/9;a,b_=s0-s1,s0-s2;T=[-1/a,-1/b_];k=18/(a*b_);rA=[k*T[0]/(T[0]-T[1])/(T[1]-T[0]),k*T[1]/(T[1]-T[0])/(T[1]-T[0])]
    x=[3.,rA[0],rA[1],0,(s0+1/T[0])*rA[0],(s0+1/T[1])*rA[1],0,1,-1,1]
    bound=[q(1,20),q(0),q(9,10),q(0),q(1,20),q(0),q(0)]+[-q(10**6)]*14
    show("+9/+8 table forced exactly (its poles are not fractions): must stay open","OPEN, strong",judge("F1 real",x,0,bound))
    # the two engines agree in F1 complex and F2 hyperbola
    from climb import F1c,F2h,start,weights
    for nm,F in(("F1 complex",F1c()),("F2 hyperbola",F2h())):
        e=0
        for z in range(20):y=start(F,r);w=weights(F,y)[0];e=max(e,np.abs(np.array([float(c) for c in flat(table(nm,[Q(float(c)) for c in y],2))])-w).max()/np.abs(w).max())
        print("PASS " if e<1e-9 else "WRONG ",nm,"exact and floating weights differ by at most %.0e (relative, 20 tables)"%e)
