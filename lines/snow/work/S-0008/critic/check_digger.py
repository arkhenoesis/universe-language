"""Critic 2, S-0008. Own check of the digger's items (written without using the digger's programs, except in part C, where they are the object).
A. Kim's rule (arXiv:2602.21207, Definition 3.14), typed in again from the paper.  B. Own SAT encoding (order is NOT assumed free unless said).
C. The digger's solver: are its 'yes' tables really free-grouping (brute force)? does an empty clause give 'no'?"""
import sys, time, itertools as I
from collections import Counter
from fractions import Fraction as Q
from pysat.solvers import Cadical153
t0=time.time()
# ---------- A
def k(x,y):
    if x==0: return {y}
    if y==0: return {x}
    (s,a),(t,b)=x,y
    if s=='L' and t=='L': return {('L',2*a),0} if a==b else {('L',a+b),('+',abs(a-b)),('-',abs(a-b))}
    if s==t: return {(s,a+b)}
    if s!='L' and t!='L':
        d=(a if s=='+' else -a)+(b if t=='+' else -b); return {0} if d==0 else {('+' if d>0 else '-',abs(d))}
    return {('L',a+b)}
def two(f,x,y,z): return {w for u in f(x,y) for w in f(u,z)},{w for u in f(y,z) for w in f(x,u)}
def kim(sizes):
    V=[0]+[(s,a) for s in '+-L' for a in sizes]; n=d=e=0; c=Counter(); tot=Counter()
    for t in I.product(V,repeat=3):
        L,R=two(k,*t); n+=1; ty=''.join('0' if v==0 else v[0] for v in t); tot[ty]+=1
        if L!=R: d+=1; c[ty]+=1; e+=not L&R
    return n,d,e,{a:'%d of %d'%(b,tot[a]) for a,b in sorted(c.items())}
print('A. sizes 1..6:',kim(range(1,7))); print('   sizes of no common pattern:',kim([Q(1),Q(7,5),Q(22,7),Q(13,3),Q(19,2),Q(40,3)]))
# ---------- B
def solve(n,N,opp,zero=lambda i,r,j,s:True,comm=False,sym=False,ask=False):
    """opp: pairs of kinds that must cancel at equal sizes; zero(i,r,j,s): may 0 lie in i_r + j_s ?  answers never larger than the total."""
    O=(n,0); vals=lambda m:[O]+[(i,r) for i in range(n) for r in range(1,m+1)]
    cnt=I.count(1); T=next(cnt); S=Cadical153(); S.add_clause([T]); V={}; mem={}; perms=list(I.permutations(range(n))) if sym else [tuple(range(n))]
    def lit(x,y,w):
        if x==O: return T if w==y else -T
        if y==O: return T if w==x else -T
        if x[0]==y[0]: return T if w==(x[0],x[1]+y[1]) else -T
        if w[1]>x[1]+y[1] or (w==O and not zero(x[0],x[1],y[0],y[1])): return -T
        im=[]
        for p in perms:
            p=p+(n,); a,b,c=[(p[v[0]],v[1]) for v in (x,y,w)]; im.append((a,b,c))
            if comm: im.append((b,a,c))
        q=min(im)
        if q not in V: V[q]=next(cnt)
        return V[q]
    def con(a,b):
        if -T in (a,b): return -T
        if a==T: return b
        if b==T: return a
        q=(min(a,b),max(a,b))
        if q not in mem:
            m=mem[q]=next(cnt); S.add_clause([-m,a]); S.add_clause([-m,b]); S.add_clause([m,-a,-b])
        return mem[q]
    X=vals(N-1)[1:]
    for x,y in I.product(X,X):
        m=x[1]+y[1]
        if m>N or x[0]==y[0]: continue
        S.add_clause([lit(x,y,w) for w in vals(m)])
        if x[1]==y[1] and ((x[0],y[0]) in opp or (y[0],x[0]) in opp): S.add_clause([lit(x,y,O)])
    for x,y,z in I.product(X,repeat=3):
        m=x[1]+y[1]+z[1]
        if m>N: continue
        for w in vals(m):
            L=[con(lit(x,y,u),lit(u,z,w)) for u in vals(x[1]+y[1])]; R=[con(lit(y,z,u),lit(x,u,w)) for u in vals(y[1]+z[1])]
            for P,Z in ((L,R),(R,L)):
                for p in P:
                    if p!=-T: S.add_clause([-p]+Z)
    ok=S.solve(); S.delete(); return ok
eq=lambda i,r,j,s:r==s
def first(*a,Ns,**kw):
    for N in Ns:
        if not solve(a[0],N,*a[1:],**kw): return 'impossible at total %d'%N
    return 'possible to total %d'%max(Ns)
AC=[(0,2),(1,2)]; ALL=[(0,1)]+AC
if __name__=='__main__':
    for nm,opp in (('a-c and b-c',AC),('all pairs',ALL)):
        for D in (0,1,2):
            print('B. three kinds, must cancel: %s; only if sizes differ by <= %d:'%(nm,D),*['order %s: %s'%('free' if c else 'not asked',first(3,opp,lambda i,r,j,s,D=D:abs(r-s)<=D,Ns=range(3,7),comm=c)) for c in (True,False)],' %.0fs'%(time.time()-t0),flush=True)
    for r,s in ((2,1),(3,1),(4,1),(3,2),(4,2),(5,1)):
        z=lambda i,p,j,q:{p,q}!={r,s}
        print('B. interchangeable, all pairs cancel, no 0 in a%d + b%d: '%(r,s),first(3,ALL,z,Ns=range(r+s,7),comm=True,sym=True),flush=True)
    for nm,opp in (('a-b, c-d',[(0,1),(2,3)]),('a-c, b-c, d-c',[(0,2),(1,2),(3,2)]),('a-c, c-b, b-d',[(0,2),(1,2),(1,3)]),('a-b, b-c, c-d, d-a',[(0,1),(1,2),(2,3),(3,0)]),('all pairs',list(I.combinations(range(4),2)))):
        print('B. FOUR kinds, only equal sizes cancel, must cancel: %s:'%nm,first(4,opp,eq,Ns=range(3,6),comm=True),' %.0fs'%(time.time()-t0),flush=True)
    print('B. FIVE kinds, only equal sizes cancel, must cancel: a-c, b-c, d-e:',first(5,[(0,2),(1,2),(3,4)],eq,Ns=range(3,5),comm=True),' %.0fs'%(time.time()-t0),flush=True)
    # ---------- C
    sys.path.insert(0,'../digger/scripts'); sys.dont_write_bytecode=True; import smallest_open_sum as D
    def brute(N,m,lit,vals):
        def f(x,y):
            r=set()
            for w in vals(x[1]+y[1]):
                q=lit(x,y,w)
                if q is True or (q is not False and q in m): r.add(w)
            return r
        X=vals(N-1)[1:]; n=b=0
        for t in I.product(X,repeat=3):
            if sum(v[1] for v in t)<=N: L,R=two(f,*t); n+=1; b+=L!=R
        return n,b,all(f(x,y) for x in X for y in X if x[1]+y[1]<=N)
    for N,sym,fb,nm in ((6,True,lambda x,y,w:False,'nothing forbidden'),(5,True,lambda x,y,w:w==D.O and abs(x[1]-y[1])>2,'0 only if sizes differ by <= 2'),(5,False,lambda x,y,w:w==D.O and max(x[1],y[1])>3*min(x[1],y[1]),'ratio <= 3')):
        ok,m,lit,vals,_=D.solve(N,fb,sym); print('C. digger, totals <= %d, %s: %s; (triples, failures, no empty sum) ='%(N,nm,'yes' if ok else 'no'),brute(N,m,lit,vals) if ok else '',flush=True)
    s=Cadical153(bootstrap_with=[[1],[]]); print('C. an empty clause gives:',s.solve(),' (must be False)')
