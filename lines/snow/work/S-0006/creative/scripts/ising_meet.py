# Zero field Ising with couplings >= 0, exact sums. P = products of pair correlations for the three pairings.
# h = (P1+P2+P3 - <0123>)/2. Expected: 0 <= h <= min P ; tree: h = the two tied ones ; flat, contacts on the rim: h = crossing pairing.
import itertools,math,random
random.seed(20261225)
def study(n,E):
    Z=0;c={}
    ks=[(0,1),(2,3),(0,2),(1,3),(0,3),(1,2),(0,1,2,3)]
    for s in itertools.product((1,-1),repeat=n-1):
        s=(1,)+s;w=math.exp(sum(J*s[a]*s[b] for a,b,J in E));Z+=w
        for k in ks:c[k]=c.get(k,0)+w*math.prod(s[i] for i in k)
    c={k:v/Z for k,v in c.items()};P=[c[ks[0]]*c[ks[1]],c[ks[2]]*c[ks[3]],c[ks[4]]*c[ks[5]]]
    return P,c[ks[6]],(sum(P)-c[ks[6]])/2
bad=0;m=[]
for _ in range(400):
    n=random.randint(4,8);E=[(a,b,random.expovariate(2)) for a,b in itertools.combinations(range(n),2) if random.random()<.6]
    P,f,h=study(n,E);bad+=not(-1e-12<=h<=min(P)+1e-12)
    if min(P)>1e-6:m.append(h/min(P))
print("random magnets 400, outside 0<=h<=min P:",bad,"  h/min P from %.4f to %.4f"%(min(m),max(m)))
j=lambda:random.uniform(.2,1)
def show(t,n,E):
    P,f,h=study(n,E);print("%-34s P ="%t,[round(x,5) for x in P],"four together %.5f h/minP %.4f"%(f,h/min(P)))
show("tree 01|23",6,[(0,4,j()),(1,4,j()),(4,5,j()),(5,2,j()),(5,3,j())])
show("flat, on the rim",7,[(i,(i+1)%4,j()) for i in range(4)]+[(i,4,j()) for i in range(4)]+[(5,0,j()),(5,1,j()),(5,4,j()),(6,2,j()),(6,3,j()),(6,4,j())])
for n in(6,10,14,17): show("all with all, J=0.5/n, n=%d"%n,n,[(a,b,.5/n) for a,b in itertools.combinations(range(n),2)])
