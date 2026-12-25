"""Critic, S-0011: statement 0 of converse.md, own code. Only 'words' of the record without a push are used: 1 * (tables in an allowed order) * rest state.
(a) products all different: do the words give the net flow on every edge, and is it forward word minus the same word read backwards? (b) two equal products: only sums over the class come out."""
import numpy as np
r=np.random.default_rng(3)
def machine(n,pi=None):
    u,d=np.exp(r.normal(0,.7,(2,n)));d=d if pi is None else np.array(pi)/u;A=[]
    for x in(0,1):K=np.exp(r.normal(0,1,(n,n)));np.fill_diagonal(K,0);A.append(K-np.diag(K.sum(0)))
    U,D=np.diag(u),np.diag(d);W=np.block([[A[0]-U,D],[U,A[1]-D]]);M=W.copy();M[-1]=1;p=np.linalg.solve(M,np.eye(2*n)[-1]);return u,d,A,p[:n],p[n:]
def back(u,d,A,p0,p1):                                                    # the reversed machine, built edge by edge
    v=[d*p1/p0,u*p0/p1];K=[a.T*q[:,None]/q[None,:] for a,q in zip(A,(p0,p1))]
    for k,new,old in zip(K,v,(u,d)):k+=np.diag(new-old)                   # the whole leaving rate stays the same, the switch part of it does not
    return v[0],v[1],K,p0,p1
def pick(pi,T):                                                           # for each value of the product: polynomial of the table T without constant term, 1 at this value, 0 at the others
    v=np.unique(np.round(pi,9));o=[]
    for l in v:
        P=T/l
        for m in v:
            if m!=l:P=P@(T-m*np.eye(len(T)))/(l-m)
        o.append(P)
    return o
def flows(M,pi):
    u,d,A,p0,p1=M;n=len(u);U,D=np.diag(u),np.diag(d);one=np.ones(n);P0=pick(pi,D@U);P1=pick(pi,U@D)
    return np.array([one@b@U@a@p0 for a,b in zip(P0,P1)]),[np.array([[one@b@G@a@p for a in P] for b in P]) for G,P,p in((A[0]-U,P0,p0),(A[1]-D,P1,p1))]
e=f=s=0
for q in range(3000):
    n=2+q%3;M=machine(n);u,d,A,p0,p1=M;B=back(*M);pi=u*d
    if np.diff(np.sort(np.log(pi))).min()<.1:continue
    s+=1;e=max(e,abs(B[0]*B[1]/pi-1).max(),abs(B[2][0].sum(0)).max(),abs(B[2][1].sum(0)).max());o=np.argsort(pi);X,Y=flows(M,pi),flows(B,pi);J=(u*p0-d*p1)[o];f=max(f,abs(X[0]-Y[0]-J).max())
    for x,p in((0,p0),(1,p1)):N=A[x]*p;N=(N-N.T)[np.ix_(o,o)];f=max(f,abs(X[1][x]-Y[1][x]-N).max())
print("(a) %d machines, 2 to 4 hidden states, products differ by 10 %% or more: reversed machine has the same products and its columns close: %.0e; (words forward - words backward) against the net flow on every edge: %.0e"%(s,e,f))
g=0
for _ in range(1000):
    M=machine(4,[1,1,2,3.5]);u,d,A,p0,p1=M;X,Y=flows(M,u*d),flows(back(*M),u*d);J=u*p0-d*p1;C=np.array([[1,1,0,0],[0,0,1,0],[0,0,0,1.]]);g=max(g,abs(X[0]-Y[0]-C@J).max())
    for x,p in((0,p0),(1,p1)):N=A[x]*p;g=max(g,abs(X[1][x]-Y[1][x]-C@(N-N.T)@C.T).max())
print("(b) 1000 machines, products 1,1,2,3.5: words give the net flows summed over the class {1,2}, to %.0e"%g)
