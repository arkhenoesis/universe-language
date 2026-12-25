"""Critic 2, S-0009. The digger's five-contact table, again with 60 digits, and the planar network written down.
r (four digits) is read as exact.  L_ij = r_ij^2 = exp(pi d_ij).
Network: five contacts, each with an own resistor s_i to one node of a ring of five resistors x_1..x_5 (x_i between node i and i+1). It is flat.
For a ring the quartet i<j<k<l with arc sums p,q,s,t (T = sum) has R_a = q t/T, R_b = p s/T (one line of algebra, checked below)."""
import mpmath as mp, itertools as I
mp.mp.dps=60
r={(1,2):'0.5755',(1,3):'1.0568',(1,4):'1.0979',(1,5):'0.6378',(2,3):'0.6388',(2,4):'1.0999',(2,5):'1.0578',(3,4):'1.2747',(3,5):'1.9415',(4,5):'1.2747'}
d=mp.zeros(5)
for (i,j),v in r.items(): d[i-1,j-1]=d[j-1,i-1]=2*mp.log(mp.mpf(v))/mp.pi
def quart(d,q):
    i,j,k,l=q; S=d[i,k]+d[j,l]; return (S-d[i,l]-d[j,k])/2,(S-d[i,j]-d[k,l])/2
def report(d,nm):
    print(nm)
    for q in I.combinations(range(5),4):
        A,B=quart(d,q); f=lambda v:mp.exp(-mp.pi*v*A)+mp.exp(-mp.pi*v*B)-1
        print('  quartet',[a+1 for a in q],'R',mp.nstr(A,10),mp.nstr(B,10),' v =',mp.nstr(mp.findroot(f,(mp.mpf('0.01'),mp.mpf(100)),solver='anderson',tol=1e-40,maxsteps=500) if A>0 and B>0 else mp.nan,10),' exp-sum - 1 =',mp.nstr(f(1),6))
    L=mp.matrix(5,5)
    for i,j in I.product(range(5),repeat=2):
        if i!=j: L[i,j]=mp.exp(mp.pi*d[i,j])
    # scale so that the numbers are comparable: divide by exp(pi(e_i+e_j)), e from the row means
    m=[sum(d[i,j] for j in range(5) if j!=i)/3 for i in range(5)]; av=sum(m)/8; e=[a-av for a in m]
    M=mp.matrix(5,5)
    for i,j in I.product(range(5),repeat=2):
        if i!=j: M[i,j]=mp.exp(mp.pi*(d[i,j]-e[i]-e[j]))
    print('  eigenvalues of L      :',[mp.nstr(x,10) for x in mp.eigsy(L,eigvals_only=True)]); print('  eigenvalues, scaled   :',[mp.nstr(x,10) for x in mp.eigsy(M,eigvals_only=True)])
    print('  det L = %s (one positive eigenvalue of 5 needs det > 0)'%mp.nstr(mp.det(L),10)); return L
L=report(d,'the table')
# leading minors as a second way (Jacobi on a form without diagonal: use the 4-dim form on sum zero after sending contact 5 to infinity)
B=mp.matrix(3,3)
for i,j in I.product(range(3),repeat=2):
    f=lambda a,b:mp.mpf(0) if a==b else L[a,b]/(L[a,4]*L[b,4]); B[i,j]=f(i,3)+f(j,3)-f(i,j)
print('  second way: matrix f_i4+f_j4-f_ij must be >= 0 for K; leading determinants',[mp.nstr(mp.det(B[:n,:n]),8) for n in (1,2,3)])
def ring(x):
    T=sum(x); o=mp.zeros(5)
    for i,j in I.combinations(range(5),2): a=sum(x[i:j]); o[i,j]=o[j,i]=a*(T-a)/T
    return o
# five numbers x from five independent quartet numbers
R=[quart(d,q) for q in I.combinations(range(5),4)]
def eqs(*x): o=ring(list(x)); S=[quart(o,q) for q in I.combinations(range(5),4)]; return [S[0][0]-R[0][0],S[0][1]-R[0][1],S[1][1]-R[1][1],S[3][0]-R[3][0],S[3][1]-R[3][1]]
import random; random.seed(1); sol=None
for t in range(400):
    try:
        x=mp.findroot(eqs,[mp.mpf(random.uniform(.02,3)) for _ in range(5)],tol=1e-45,maxsteps=60)
        if min(x)>0: sol=list(x); break
    except Exception: pass
print('ring x_12, x_23, x_34, x_45, x_51 =',[mp.nstr(v,12) for v in sol] if sol else None)
if sol:
    o=ring(sol); D=d-o; s=[(D[i,(i+1)%5]+D[i,(i+2)%5]-D[(i+1)%5,(i+2)%5])/2 for i in range(5)]
    print('own resistors s_i (one common number may be added):',[mp.nstr(v,8) for v in s],' largest misfit of all ten d_ij: %s'%mp.nstr(max(abs(D[i,j]-s[i]-s[j]) for i,j in I.combinations(range(5),2)),3))
    # measure the network by solving Kirchhoff: nodes 0-4 contacts, 5-9 ring; own resistors s_i+140
    K=mp.zeros(10); E=[(i,5+i,s[i]+140) for i in range(5)]+[(5+i,5+(i+1)%5,sol[i]) for i in range(5)]
    for a,b,z in E: g=1/z; K[a,a]+=g; K[b,b]+=g; K[a,b]-=g; K[b,a]-=g
    Gi=K[:9,:9]**-1; Gf=lambda a,b:Gi[a,b] if a<9 and b<9 else mp.mpf(0)
    print('all ten resistors positive:',min(z for _,_,z in E)>0,'; own resistors s_i + 140; Kirchhoff - (table + 280): largest misfit',mp.nstr(max(abs(Gf(i,i)+Gf(j,j)-2*Gf(i,j)-d[i,j]-280) for i,j in I.combinations(range(5),2)),3))
# a clean example of the same sort: a ring alone, contacts at its five corners, no own resistors
for v in (('0.3','0.3','30','30','0.3'),('0.6','0.6','0.6','0.6','0.6')):
    report(ring([mp.mpf(a) for a in v]),'ring x_12, x_23, x_34, x_45, x_51 = '+', '.join(v))
# what K sees and the quartets do not: smallest m for which exp(pi m d) has two positive eigenvalues -> some spot conducts worse than m; the quartets only say: worse than the least v
for v in (('0.3','0.3','30','30','0.3'),('0.3','0.3','3000','3000','0.3')):
    d=ring([mp.mpf(a) for a in v])
    def two(m):
        f=lambda a,b:mp.mpf(0) if a==b else mp.exp(mp.pi*m*(d[a,b]-d[a,4]-d[b,4])); B=mp.matrix(3,3)
        for i,j in I.product(range(3),repeat=2): B[i,j]=f(i,3)+f(j,3)-f(i,j)
        return min(mp.eigsy(B,eigvals_only=True))<0
    lo,hi=mp.mpf('0.3'),mp.mpf(1)
    for _ in range(60):
        c=(lo+hi)/2
        if two(c): hi=c
        else: lo=c
    print('ring',', '.join(v),': K fails for every m tried down to m = %s ; least v of the quartets %s'%(mp.nstr(hi,8),mp.nstr(min(mp.findroot(lambda w:mp.exp(-mp.pi*w*A)+mp.exp(-mp.pi*w*C)-1,(mp.mpf('0.01'),mp.mpf(500)),solver='anderson',tol=1e-40,maxsteps=900) for A,C in (quart(d,q) for q in I.combinations(range(5),4))),8)), ' two at m=1:',two(mp.mpf(1)))
