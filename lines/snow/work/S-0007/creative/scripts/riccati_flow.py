# Grow a round sheet ring by ring (coordinates: potential u of a source in the middle, stream function w): conductance 1 outwards, T(u,w)=sigma^2 around.
# R' = 1 + R d/dw T d/dw R for the rim response R. Independent of the finite-element programs. Then P=exp(-2 pi G) on 7..24 rim points:
# largest value of a.P.a over |a|=1, sum a=0, zero diagonal (<=0 means Conjecture K holds). Start: even middle (T constant T0).
import numpy as np
r=np.random.default_rng(20261225)
def run(N,sgn,amp,T0=1.,steps=1500,L=2.5,pts=(8,16)):
    k=np.r_[0,np.repeat(np.arange(1,N+1),2)];w=np.arange(4*N)*2*np.pi/(4*N);F=np.zeros((4*N,2*N+1));F[:,0]=1/np.sqrt(2*np.pi)
    for j in range(1,N+1):F[:,2*j-1]=np.cos(j*w)/np.sqrt(np.pi);F[:,2*j]=np.sin(j*w)/np.sqrt(np.pi)
    D=np.zeros((4*N,2*N+1))
    for j in range(1,N+1):D[:,2*j-1]=-j*np.sin(j*w)/np.sqrt(np.pi);D[:,2*j]=j*np.cos(j*w)/np.sqrt(np.pi)
    dw=w[1];R=np.diag(np.r_[0,1/(np.sqrt(T0)*k[1:])]);h=L/steps
    c=r.normal(0,1,(4,5,2));f=lambda t:sum((c[a,b,0]*np.cos((b)*w)+c[a,b,1]*np.sin(b*w))*np.cos((a+.5)*2*t+a) for a in range(4) for b in range(5))
    I=np.eye(2*N+1);I[0,0]=0
    for s in range(steps):                                # implicit midpoint in the fast directions: exact step of the linear flow
        t=(s+.5)*h;T=T0*np.exp(sgn*amp*np.minimum(1,2*t/L*2)*np.maximum(0,f(t))/2);A=(D*(T*dw)[:,None]).T@D
        # phi'=j , j'=A phi  -> Cayley step
        m=2*N+1;M=np.block([[np.zeros((m,m)),np.eye(m)],[A,np.zeros((m,m))]])[1:,1:] if False else None
        X=I-0*I;B=np.linalg.inv(np.eye(m)-h*h/4*A);C11=B@(np.eye(m)+h*h/4*A);C12=h*B;C21=h*A@B;C22=C11.T
        R1=C11@R+C12;J=C21@R+C22;Rn=np.zeros_like(R);Rn[1:,1:]=(R1@np.linalg.pinv(J))[1:,1:];R=(Rn+Rn.T)/2
    G=F@R@F.T;out=[]
    for n in pts:
        i=np.arange(0,4*N,4*N//n);P=np.exp(-2*np.pi*G[np.ix_(i,i)]);np.fill_diagonal(P,0);Q=np.linalg.qr(np.c_[np.ones(n),np.eye(n)[:,:n-1]])[0][:,1:];e=np.linalg.eigvalsh(Q.T@P@Q)/abs(P).max();out.append((e[-1],int((e>1e-3).sum())))
    return out
for N in(24,48):
    r=np.random.default_rng(3);print("waves",N,"even:",[("%.1e"%a,b) for a,b in run(N,1,0,steps=400)])
    for sgn,nm in((1,"sigma>=1"),(-1,"sigma<=1")):
        print("  ",nm,[[("%.1e"%a,b) for a,b in run(N,sgn,1.5,steps=400)] for _ in range(3)],flush=True)
