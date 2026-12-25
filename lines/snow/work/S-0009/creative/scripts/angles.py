# Five contacts. Send contact o to infinity: r_ij = sqrt(L_ij/(L_io L_jo)) for the other four are lengths. Quartets with o = the triangles (faces).
# K <=> the four points close to a real tetrahedron <=> at a corner p the three face angles obey a<=b+c (all ways) and a+b+c<=2 pi.
import numpy as np
from itertools import combinations,permutations
def test(L,o,p):
    q=[i for i in range(5)if i not in(o,p)];r=lambda i,j:np.sqrt(L[i,j]/(L[i,o]*L[j,o]));A=[]
    for i,j in combinations(q,2):
        c=(r(p,i)**2+r(p,j)**2-r(i,j)**2)/(2*r(p,i)*r(p,j))
        if abs(c)>1:return None,q
        A.append(np.arccos(c))
    a,b,c=A;return (min(a+b-c,a+c-b,b+c-a,2*np.pi-a-b-c),A),q
if __name__=="__main__":
    R={(1,2):.5755,(1,3):1.0568,(1,4):1.0979,(1,5):.6378,(2,3):.6388,(2,4):1.0999,(2,5):1.0578,(3,4):1.2747,(3,5):1.9415,(4,5):1.2747}
    L=np.zeros((5,5))
    for(i,j),v in R.items():L[i-1,j-1]=L[j-1,i-1]=v*v
    print("the digger's table: slack of the angle law for each (contact at infinity, corner), degrees")
    for o,p in permutations(range(5),2):
        t,q=test(L,o,p)
        if o<p:print("  inf %d corner %d: slack %+.2f, angles"%(o+1,p+1,np.degrees(t[0])),dict(zip([(i+1,j+1)for i,j in combinations(q,2)],np.degrees(t[1]).round(2).tolist())))
    for i,j in combinations(range(5),2):         # how far must one resistance move until K holds?
        f=[x for x in np.linspace(-.3,.3,24001)if(lambda M:np.linalg.eigvalsh(M)[-2]<=0)((lambda M:(M.__setitem__((i,j),L[i,j]*np.exp(np.pi*x)),M.__setitem__((j,i),L[i,j]*np.exp(np.pi*x)),M)[2])(L.copy()))]
        print("  move d_%d%d alone:"%(i+1,j+1),"nearest repair %+.4f (allowed window %.4f to %.4f)"%(min(f,key=abs),min(f),max(f))if f else"no repair")
    r=np.random.default_rng(5);n=bad=ok=0
    while n<20000:                                # equivalence test on random tables with all quartets fine
        x=r.normal(size=(5,r.integers(2,5)));D=((x[:,None]-x[None])**2).sum(-1)*np.exp(r.uniform(0,.6)*(lambda z:z+z.T)(r.normal(size=(5,5))));np.fill_diagonal(D,0)
        t,_=test(D,0,1)
        if t is None:continue
        n+=1;K=np.linalg.eigvalsh(D)[-2]<=0;ok+=K;bad+=K!=(t[0]>=0)
    print("random tables: %d, with K %d, angle law and K disagree: %d"%(n,ok,bad))
