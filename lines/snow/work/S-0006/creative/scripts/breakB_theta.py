# Sheet with g insulating holes. Fay's identity (positive real prime forms on the outer rim) reads, for every real x in R^g,
#   P T13(x) = U T12(x) + V T14(x),  T12=th(x+u12)th(x-u12) and so on, u13=(s+t)/2, u14=(t-s)/2, u12=1/2+(r-q)/2,
# s,r,t,q >= 0 the shares of the four rim arcs seen from each hole, s+r+t+q=1 for each hole. P=U+V is the van der Pauw law.
# If some x has T12>=T13 and T14>=T13 then P>=U+V: the bound. If some x has both <, then the opposite.
# th(x) = sum over whole m of exp(-pi (x+m)M(x+m)), M with off-diagonal <= 0 (holes couple through the sheet).
import numpy as np,itertools
r=np.random.default_rng(20261225)
def run(g,M,arcs,X):
    m=np.array(list(itertools.product(range(-4,5),repeat=g)),float)
    def lth(x):
        y=(x-np.round(x))[:,None]+m[None];e=-np.pi*np.einsum("nki,ij,nkj->nk",y,M,y);k=e.max(1);return k+np.log(np.exp(e-k[:,None]).sum(1))
    s,R,t,q=arcs;T=lambda u:lth(X+u)+lth(X-u);a=T((s+t)/2);return T(.5+(R-q)/2)-a,T((t-s)/2)-a
for g,N in((1,400),(2,400)):
    k={1:400,2:32,3:14}[g];ax=(np.arange(k)+.5)/k/1.;X=np.array(list(itertools.product(ax,repeat=g)))
    no=bothless=0;w=9;w2=9
    for _ in range(N):
        B=-r.exponential(1,(g,g))*r.choice([.1,1,3]);B=(B+B.T)/2;np.fill_diagonal(B,0);M=np.diag(-B.sum(1)+r.exponential(1,g))+B;M*=10**r.uniform(-.7,.5)
        arcs=r.dirichlet(np.full(4,r.choice([.4,1,3])),g).T
        A,C=run(g,M,arcs,X);mn=np.minimum(A,C).max();mx=np.maximum(A,C).min();no+=mn<-1e-3;bothless+=mx<-1e-9;w=min(w,mn);w2=min(w2,mx)
    print("holes %d: %d random cases; no x with both >= : %d (least best %.4f) ; some x with both < : %d (%.4f)"%(g,N,no,w,bothless,w2),flush=True)
