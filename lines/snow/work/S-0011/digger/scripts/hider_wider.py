"""Digger, S-0011. A driven ring A,B,C behind a switch, where A and B leave to C at DIFFERENT rates,
and a balanced twin A' - C - B' (no loop) that gives the same record under every push.
A and B share the switch rates (u,d); C has (k u, k d); the hidden flips do not see the switch.
Twin: the time spent in {A,B} is a mix of two exponentials; A' and B' are its two parts."""
import numpy as np
rng=np.random.default_rng(20261225)
def expm(M):
    w,V=np.linalg.eig(M); return ((V*np.exp(w))@np.linalg.inv(V)).real
def rest(L):
    w,V=np.linalg.eig(L); p=V[:,np.argmin(abs(w))].real; return p/p.sum()
def heat(K,p):
    s=0
    for i in range(3):
        for j in range(i):
            a,b=K[i,j]*p[j],K[j,i]*p[i]
            if a>0 and b>0: s+=(a-b)*np.log(a/b)
    return s
def gen(K): return K-np.diag(K.sum(0))
def full(K,U,D):
    n=3; L=np.zeros((6,6)); G=gen(K)
    L[:n,:n]=G-np.diag(U); L[n:,n:]=G-np.diag(D); L[n:,:n]=np.diag(U); L[:n,n:]=np.diag(D); return L
def record(K,U,D,stays,push,a):
    """chance density of a row of stays; a new push in every stay"""
    p=rest(full(K,U,D)); v=p[:3].copy(); x=0; G=gen(K); out=1.
    for t,f in zip(stays,push):
        up=U*np.exp(a*f); dn=D*np.exp(-(1-a)*f); R=up if x==0 else dn
        v=R*(expm((G-np.diag(R))*t)@v); s=v.sum(); out*=s; v/=s; x=1-x
    return out
n=0; tried=0; worst=0; H=[]; T=[]; diff=[]; ctrl=0
while n<300:
    tried+=1
    ab,ba,ac,bc,ca,cb=np.exp(rng.normal(0,1.2,6))          # xy = rate x -> y
    K=np.zeros((3,3)); K[1,0]=ab;K[0,1]=ba;K[2,0]=ac;K[2,1]=bc;K[0,2]=ca;K[1,2]=cb
    M=np.array([[-ab-ac,ba],[ab,-ba-bc]]); w,V=np.linalg.eig(M)
    start=np.array([ca,cb])/(ca+cb); c=np.linalg.solve(V,start)*V.sum(0)   # weights of the two parts
    if min(c)<=1e-6: continue                               # no mix with weights above 0: no such twin
    r=-w; Kt=np.zeros((3,3)); Kt[2,0],Kt[2,1]=r; Kt[0,2],Kt[1,2]=(ca+cb)*c
    u,d,k,kk,a=*np.exp(rng.normal(0,.7,3)),0,rng.random()
    U=u*np.array([1,1,k]); D=d*np.array([1,1,k])
    st=rng.exponential(1/(u+d),12); pu=rng.normal(0,1.5,12)
    q1,q2=record(K,U,D,st,pu,a),record(Kt,U,D,st,pu,a)
    worst=max(worst,abs(q1/q2-1)); H.append(heat(K,rest(gen(K)))); T.append(heat(Kt,rest(gen(Kt)))); diff.append(abs(np.log(ac/bc)))
    U2=U.copy(); U2[1]*=1.3                                  # control: B gets another up rate
    ctrl+=abs(record(K,U2,D,st,pu,a)/record(Kt,U2,D,st,pu,a)-1)>1e-3; n+=1
print(f"machines tried {tried}, with a balanced twin {n}")
print(f"largest relative gap between ring and twin, rows of 12 stays, new push in each stay: {worst:.1e}")
print(f"heat of the ring: median {np.median(H):.3f}, largest {max(H):.2f}; of the twin: largest {max(T):.1e}")
print(f"leaving rates A->C and B->C differ by a factor: median {np.exp(np.median(diff)):.1f}, smallest {np.exp(min(diff)):.3f}")
print(f"control, B with an up rate 1.3 times larger: gap above 0.001 in {ctrl} of {n}")
