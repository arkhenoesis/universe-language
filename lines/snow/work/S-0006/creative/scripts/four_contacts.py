# Four contacts 0,1,2,3 on a network of conductances. Count spanning forests exactly (fractions).
# q = products of the reduced couplings L for the pairings 01|23, 02|13, 03|12. p = weight of forests that realise the pairing.
# Claim: q - p is the same number h for all three pairings, and 0 <= h <= min q.
import itertools,random
from fractions import Fraction as F
random.seed(20261225)
PAIR=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def forests(n,edges):
    out={}
    for k in range(n+1):
        if n-k not in(3,4) and n-k!=2: continue
        for sub in itertools.combinations(edges,k):
            par=list(range(n))
            def f(x):
                while par[x]!=x:x=par[x]
                return x
            w=F(1);ok=True
            for a,b,c in sub:
                a,b=f(a),f(b)
                if a==b: ok=False;break
                par[a]=b;w*=c
            if not ok: continue
            key=tuple(f(x) for x in range(4))
            if any(f(x) not in key for x in range(n)): continue
            m={};key=tuple(m.setdefault(x,len(m)) for x in key)
            out[key]=out.get(key,0)+w
    return out
def study(n,edges):
    o=forests(n,edges);F0=o.get((0,1,2,3),0)
    def L(i,j):
        m={};k=tuple(m.setdefault(i if x==j else x,len(m)) for x in range(4));return F(o.get(k,0))/F0
    def P(p):
        (a,b),(c,d)=p;l=[0]*4;l[c]=l[d]=1;l[a]=l[b]=0
        m={};k=tuple(m.setdefault(x,len(m)) for x in l);return F(o.get(k,0))/F0
    return [L(*a)*L(*b) for a,b in PAIR],[P(p) for p in PAIR]
r=lambda:F(random.randint(1,9),random.randint(1,4))
bad=0;N=0;mus=[]
while N<300:
    n=random.choice((4,5,6));E=[(a,b,r()) for a,b in itertools.combinations(range(n),2) if random.random()<.65]
    if len(E)>12: continue
    o=forests(n,E)
    if not o.get((0,1,2,3)): continue
    q,p=study(n,E);h=[x-y for x,y in zip(q,p)];N+=1
    bad+=not(h[0]==h[1]==h[2] and 0<=h[0]<=min(q))
    if min(q)>0: mus.append(h[0]/min(q))
print("random networks",N,"failures of 'same h, 0<=h<=min q':",bad,"  h/min q from",float(min(mus)),"to",float(max(mus)))
show=lambda t,x:print("%-38s q ="%t,[round(float(v),4) for v in x[0]],"p =",[round(float(v),4) for v in x[1]],"h = %.4f"%float(x[0][0]-x[1][0]))
show("tree 01|23, two inner points",study(6,[(0,4,r()),(1,4,r()),(4,5,r()),(5,2,r()),(5,3,r())]))
show("ring 0-1-2-3 with a hub (flat)",study(5,[(i,(i+1)%4,r()) for i in range(4)]+[(i,4,r()) for i in range(4)]))
show("four contacts joined directly (K4)",study(4,[(a,b,r()) for a,b in itertools.combinations(range(4),2)]))
# zero voltage across 2,3 when current goes 0->1 : q[1]=q[2]. silent: tree. loud: balanced bridge
one=F(1);tree=[(0,4,one),(1,4,one),(4,5,one),(5,2,one),(5,3,one)];br=[(0,2,one),(2,1,one),(0,3,one),(3,1,one)]
for name,n,E in(("tree",6,tree),("balanced bridge",4,br)):
    q,p=study(n,E);print(name,"signal",float(q[1]-q[2]),"hidden equal weights p",[float(x) for x in p[1:]],end="  after +10% in each single part: ")
    print([round(float((lambda z:z[0][1]-z[0][2])(study(n,[(a,b,c*(F(11,10) if i==j else 1)) for j,(a,b,c) in enumerate(E)]))),4) for i in range(len(E))])
