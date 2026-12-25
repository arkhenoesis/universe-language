"""Critic 2, S-0002: edges of the first half, by own code (no solver: the even-parity weights are built by hand from corners).
Lists with several equal largest v, zeros, n = 1, n = 2, many v = 1/2; climbing against the top eigenvalue and against
'first two add to 1'; the entropy comparison with ties; entropy against Q for larger parts."""
import itertools, time
import numpy as np
rng=np.random.default_rng(8); t0=time.time()
def Q(v): return max(0.,2*max(v)-sum(v))
h=lambda x:0. if x<=0 or x>=1 else float(-x*np.log2(x)-(1-x)*np.log2(1-x))
def whole(v):
    """even-parity whole of v plus partner Q: take away corner pieces '1/2 on a set' greedily, keeping the list neutral"""
    u=np.array(list(v)+[Q(v)],float); n=len(u); w=np.zeros(2**n); left=1.
    # u = sum_c p_c * (1/2 on set c); two-element sets are enough when the sum of p_c is allowed to use what is left
    for _ in range(200):
        a=np.argsort(-u,kind='stable'); S=[i for i in a if u[i]>1e-15]
        if len(S)<2: break
        M=u.max(); rest=left
        # largest step t on the set c (all entries at the ceiling left/2, plus the two largest) that keeps 0<=u<=left/2 and neutrality
        done=False
        for c in ([S[:2]]+[S[:k] for k in range(3,len(S)+1)]):
            c=list(c); inside=np.isin(np.arange(n),c)
            t=2*u[c].min()
            for i in range(n):
                if not inside[i]: t=min(t,left-2*u[i])
            if len(c)>=2:
                s=u.sum()
                for i in range(n):              # neutrality afterwards: 2u_i <= s
                    d=2*(.5 if inside[i] else 0)-.5*len(c)      # change of (s-2u_i) per t is +d
                    if d<0: t=min(t,(s-2*u[i])/-d)
            if t>1e-15:
                ev=[x for r in range(0,len(c)+1,2) for x in itertools.combinations(c,r)]
                for x in ev: w[sum(1<<(n-1-i) for i in x)]+=t/len(ev)
                u[c]-=t/2; left-=t; done=True; break
        if not done: raise RuntimeError((v,u,left))
    w[0]+=left; psi=np.sqrt(w); return psi
def check(v):
    n=len(v)+1; psi=whole(v); T=psi.reshape((2,)*n); e=0
    for i,x in enumerate(v):
        m=np.moveaxis(T,i,0).reshape(2,-1); r=m@m.T; e=max(e,abs(np.linalg.eigvalsh(r)[0]-x))
    s=np.sort(np.linalg.svd(psi.reshape(-1,2),compute_uv=False)**2)[::-1]; return max(e,abs(s[0]-1+Q(v)),abs(s.sum()-1))
L=[(0,),(.3,),(.5,),(0,0),(.5,.5),(.5,0),(.3,.3),(.5,.5,.5),(.5,)*7,(.5,.5,0,0),(.4,.4,.4,.1),(.5,.25,.25),(.5,.2,.2,0),(.2,.2,0),(.5,.5,.3,.3,.3)]
fail=0; worst=0
for v in L+[tuple(np.round(rng.random(int(rng.integers(1,7)))*5)/10) for _ in range(1500)]:
    try: worst=max(worst,check(v))
    except RuntimeError: fail+=1
print("built wholes, edge lists and round lists with ties:",len(L)+1500,"largest deviation",f"{worst:.1e}","not built by my greedy way",fail)
bad=0; sp=0; units=0
for _ in range(100000):
    v=np.round(rng.random(int(rng.integers(1,6)))*rng.choice([5,50]))/rng.choice([10,100]); v=np.minimum(v,.5); k=v.argmax(); old=h(v[k])-sum(h(x) for i,x in enumerate(v) if i!=k); q=Q(v)
    sp+=(q==0 or q<1e-12) and old>1e-9; bad+=old>h(q)+1e-9; units+= q>1e-9 and old>q
print("entropy test, lists with ties: speaks while Q silent",sp,"; above h(Q)",bad,"; its NUMBER above the number Q",units)
print("larger parts, all fully mixed, sizes 2,2,5: Q",round(Q([.5,.5,.8]),4),"entropy test",round(np.log2(5)-2,4),"bits")
print("seconds",round(time.time()-t0,1))
