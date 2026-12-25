"""Own test of Conjecture K (creative researcher, S-0007/creative/ideas8.md) on round sheets made of rings. No grid.
K: conductance >= 1 everywhere => exp(pi d_ij), zero diagonal, has exactly one positive eigenvalue for all rim contacts
<=> P(x,y) = exp(-2 pi G(x,y)) obeys sum a_x a_y P <= 0 whenever sum a = 0.
Rings: P depends on the angle only, so K <=> every Fourier coefficient P_n, n >= 1, is <= 0.
Rim response of wave k: L_k = k s_rim q_k (q_k from the rings, exact recursion). 2 pi G = 2 sum cos(k t)/L_k, so
P = A(z)A(1/z), A = exp(-sum z^k/L_k) = sum alpha_j z^j, P_n = sum_j alpha_j alpha_(j+n)."""
import numpy as np
from numpy.fft import rfft,irfft
rng=np.random.default_rng(9)
J=4096
k=np.arange(1,J+1)
def response(r,s):
    """r: outer radii of the inner rings, increasing, <1; s: conductances from the core outwards, len(r)+1"""
    q=np.full(J,s[0],float)
    rr=list(r)+[1.]
    for i in range(1,len(s)):
        x=np.exp(2*k*np.log(rr[i-1]/rr[i])); m=(s[i]-q)/(s[i]+q)   # wave r^k + m*(..)r^-k : response s(1-m x)/(1+m x)
        q=s[i]*(1-m*x)/(1+m*x)
    return k*q
def coeff(L):
    c=np.r_[0,-1/L]; al=np.zeros(J+1); al[0]=1            # alpha' = c' alpha
    kc=np.arange(J+1)*c
    for n in range(1,J+1): al[n]=kc[1:n+1]@al[n-1::-1][:n]/n
    F=rfft(al,4*(J+1)); return irfft(abs(F)**2,4*(J+1)),al
def report(r,s,nmax=200):
    P,al=coeff(response(r,s)); tail=al[J//2:]@al[J//2:]          # size of what is cut off (order)
    return P[1:nmax+1].max(),int(P[1:nmax+1].argmax())+1,P[1],tail
if __name__=='__main__':
    print('even s=1: P1, largest of P2..P200:',coeff(response([],[1.]))[0][1],abs(coeff(response([],[1.]))[0][2:201]).max())
    print('even s=2: largest P_n (must be < 0):',report([],[2.])[0])
    bad=0; worst=(-9,)
    for t in range(150):
        n=rng.integers(1,7); C=10**rng.uniform(0,4); r=np.sort(rng.uniform(.02,.9999,n)) if t%2 else np.sort(1-10**rng.uniform(-3.,-.05,n))
        s=1+(C-1)*rng.uniform(0,1,n+1)**rng.choice([1,6]); 
        if t%3==0: s=np.where(rng.random(n+1)<.5,1.,s)
        m,i,p1,tail=report(r,s); bad+=m>max(1e-12,3*tail); w=(m/abs(p1),m,i,tail,r.round(4).tolist(),s.round(3).tolist())
        if m/abs(p1)>worst[0]: worst=w
    print('150 sheets of rings, conductance >= 1, contrast up to 1e4: with a positive coefficient beyond the cut-off:',bad); print('nearest to breaking (largest P_n/|P_1|, P_n, n, cut-off, radii, conductances):',worst)
    c=0
    for t in range(60):
        n=rng.integers(1,5); r=np.sort(rng.uniform(.1,.99,n)); s=1-rng.uniform(0,.6,n+1); m=report(r,s); c+=m[0]>3*m[3]+1e-12
    print('60 sheets with conductance <= 1 (0.4 to 1): positive coefficient in',c)
    for eps in(.9,.7,.5):
        m=report([.6,.7],[1.,eps,1.]); print('even sheet with one poor ring (%.1f, radius .6 to .7): largest P_n %.2e at n=%d'%(eps,m[0],m[1]))
    for eps in(1.1,2,100):
        m=report([.6,.7],[1.,eps,1.]); print('even sheet with one better ring (%.1f): largest P_n %.2e at n=%d'%(eps,m[0],m[1]))
