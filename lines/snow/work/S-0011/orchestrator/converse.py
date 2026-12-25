# Test of converse.md. (a) different labels: rebuild the whole machine from chances of records under pushes only. (b) two equal labels: only the lumped pair is found.
# Records enter only through words of tables, as in step 1: value = 1 * (product) * rest state at x.
import numpy as np
r=np.random.default_rng(11)
def machine(n,labels):
    u,d,a=[np.array(v) for v in zip(*labels)];A=[]
    for x in(0,1):
        K=np.exp(r.normal(0,1,(n,n)));np.fill_diagonal(K,0);A.append(K-np.diag(K.sum(0)))
    U=lambda f:np.diag(u*np.exp(a*f));D=lambda f:np.diag(d*np.exp(-(1-a)*f))
    W=np.block([[A[0]-U(0),D(0)],[U(0),A[1]-D(0)]]);M=W.copy();M[-1]=1;b=np.zeros(2*n);b[-1]=1;p=np.linalg.solve(M,b)
    return u,d,a,A,U,D,p[:n],p[n:]
def rebuild(n,labels):
    "only the numbers val(word) are used below, never u, d, a, A or p themselves"
    u,d,a,A,U,D,p0,p1=machine(n,labels);one=np.ones(n)
    F=np.linspace(-1.5,1.5,4)
    # reachable tables at x=0, as words: jump up at push f and down at push g; and differences of slopes of a short stay
    T=[D(g)@U(f) for f in F for g in F]+[(A[0]-U(f))-(A[0]-U(g)) for f in F for g in F if f<g]+[D(k)@((A[1]-D(f))-(A[1]-D(g)))@U(k) for k in F[:2] for f in F for g in F if f<g]
    S=[np.eye(n)]+T;B0=[T[0],T[5],T[16],T[21],T[22],T[-1]];S+=[p@q for p in B0 for q in B0]+[p@q@o for p in B0[2:4] for q in B0[2:4] for o in B0]   # fixed choice: each of the three kinds, pairs and triples. (A first version drew words at random, missed the square of the second kind and found rank 2 for a=1.)
    Lw=np.array([one@s for s in S]);Rw=np.array([t@p0 for t in S]).T;table=lambda z:Lw@z@Rw   # table(z)[i,j] = 1*S_i*z*S_j*rest state = one number for one word
    H=table(np.eye(n));G=table(A[0]-U(0))   # chances (and slopes) of records only
    w,V=np.linalg.eigh(H);k=(w>1e-11*w.max()).sum();Q=V[:,-k:]/np.sqrt(w[-k:])                                    # H is symmetric: diagonal tables commute, weights p0>0
    g=Q.T@G@Q                                                                                                    # hidden motion at x=0, up to a turn
    t=[Q.T@table(z)@Q for z in T];c=r.normal(size=len(t));_,B=np.linalg.eigh(sum(ci*(ti+ti.T)/2 for ci,ti in zip(c,t)))
    g=B.T@g@B;e=B.T@Q.T@H[:,0];rate=g*e[:,None]/e[None,:]                                                            # e = root of the rest weights
    true=A[0]-U(0);return k,np.sort(rate.ravel()),np.sort(true.ravel()),np.sort(e*e),p0
print("(a) all labels different: rank found, largest relative error of the hidden flips at x=0 rebuilt from records under pushes")
for n,name,L in((2,"u differs only, a=1/2",[(1,2,.5),(3,2,.5)]),(3,"same products, same a",[(1,2,.5),(2,1,.5),(4,.5,.5)]),(3,"a differs only",[(1,2,.2),(1,2,.5),(1,2,.9)]),(3,"same products, a=0",[(1,2,0),(2,1,0),(4,.5,0)]),(3,"same products, a=1",[(1,2,1),(2,1,1),(4,.5,1)]),(4,"mixed",[(1,2,.2),(1,2,.8),(2,1,.2),(3,3,.5)])):
    k,x,y,_,_=rebuild(n,L);print("  %d hidden states, %-24s rank %d   error %.1e"%(n,name,k,np.max(abs(x-y)/abs(y).max()) if k==n else np.nan))
L0=[[(np.exp(r.normal()),np.exp(r.normal()),r.random()) for _ in range(n)] for n in(2,3) for _ in range(200)];E=[]
for L in L0:
    k,x,y,_,_=rebuild(len(L),L);E.append((k==len(L),np.max(abs(x-y)/abs(y).max()) if k==len(L) else 9))
print("  400 random machines with 2 or 3 hidden states: full rank in %d ; of these, error below 1e-3 in %d (the others: see converse_four.py)"%(sum(e[0] for e in E),sum(e[1]<1e-3 for e in E)))
gap=lambda L:min(max(abs(np.log(p[0]/q[0])),abs(np.log(p[1]/q[1])),abs(p[2]-q[2])) for i,p in enumerate(L) for q in L[:i])
print("  closest pair of labels in the cases without full rank:",[round(gap(L),3) for L,e in zip(L0,E) if not e[0]],"; median of all cases %.2f"%np.median([gap(L) for L in L0]))
print("(b) two equal labels among n: rank found")
for n,L in((3,[(1,2,.5),(1,2,.5),(3,1,.5)]),(4,[(1,2,.5),(1,2,.5),(3,1,.5),(3,1,.5)])):
    k,_,_,e,p0=rebuild(n,L);print("  %d hidden states: rank %d, weights found"%(n,k),np.round(e,6),"; true weights",np.round(p0,6))
