"""Own test of Theorem K on sheets that vary in both directions. Orchestrator. Growth coordinates of proof.md, step 1:
F_uu + d_w(T F_w) = 0, T = sigma^2, even core. Rim map L (potential -> current) in waves |m| <= M obeys L' = -L^2 - d T d.
G = kernel of L^-1. Its log part -(k(x)+k(y))/(2 pi) ln|2 sin| is split off by hand, so the diagonal of P = exp(-2 pi G) is exactly 0.
K: for ANY contacts the matrix P (diagonal 0) has exactly one positive eigenvalue. Printed: second largest eigenvalue / largest."""
import numpy as np
def rim(T,s0,u,M,steps):
    m=np.arange(-M,M+1); nx=8*M; x=2*np.pi*np.arange(nx)/nx; W=np.exp(1j*np.outer(x,m))
    def A(v):      # matrix of  - d T d  in waves
        t=np.fft.fft(T(v,x))/nx; return np.multiply.outer(m,m)*t[(m[:,None]-m[None,:])%nx]
    L=np.diag(s0*np.abs(m)).astype(complex); h=u/steps; f=lambda L,B:B-L@L
    for i in range(steps):
        B0,B1,B2=A(i*h),A((i+.5)*h),A((i+1)*h)
        a=f(L,B0); b=f(L+h/2*a,B1); c=f(L+h/2*b,B1); d=f(L+h*c,B2); L=L+h/6*(a+2*b+2*c+d)
    q=m!=0; R=np.linalg.inv(L[np.ix_(q,q)]); k=lambda y:1/np.sqrt(T(u,y))
    t=np.fft.fft(k(x))/nx; K=t[(m[:,None]-m[None,:])%nx]; D=np.where(q,1/np.maximum(abs(m),1),0)
    S=((K*D[None,:]+D[:,None]*K)/2)[np.ix_(q,q)]; return m[q],R-S,k
def P(y,data):
    m,E,k=data; W=np.exp(1j*np.outer(y,m)); G=(W@E@W.conj().T).real/(2*np.pi); r=np.abs(2*np.sin((y[:,None]-y[None,:])/2)); np.fill_diagonal(r,1)
    kk=k(y); Q=r**(kk[:,None]+kk[None,:])*np.exp(-2*np.pi*G); np.fill_diagonal(Q,0); return Q
def second(Q):
    d=1/np.sqrt(np.maximum(Q.max(1),1e-300)); e=np.linalg.eigvalsh(Q*d[:,None]*d[None,:]); return e[-2]/e[-1]
if __name__=='__main__':
    rng=np.random.default_rng(11)
    def sheet(kind,C):
        c=rng.normal(size=(5,4)); w=rng.uniform(0,2*np.pi,5); 
        def g(u,x):
            z=sum(c[j,0]*np.cos((j+1)*x+w[j]+c[j,1]*3*u)*np.sin((j+1)*2.*u+c[j,2]) for j in range(5)); return .5*(1+np.tanh(1.5*z))
        up=lambda u:np.clip(u/.15,0,1)**2*(3-2*np.clip(u/.15,0,1))        # starts even
        if kind=='good': return lambda u,x:(1.02+(C-1)*up(u)*g(u,x))**2
        if kind=='poor inside': return lambda u,x:(1.02-(1-1/C)*up(u)*up(np.maximum(.8-u,0))*g(u,x))**2      # rim itself 1.02
    y=np.sort(rng.uniform(0,2*np.pi,24))
    for M in(24,36): print('even s=1.02, waves',M,'second/first eigenvalue %.2e'%second(P(y,rim(lambda u,x:1.02**2+0*x,1.02,.8,M,40*M//8))))
    for kind,C,n in(('good',2,6),('good',6,6),('poor inside',2,6),('poor inside',1.2,6)):
        out=[]
        for t in range(n):
            T=sheet(kind,C); y=np.sort(rng.uniform(0,2*np.pi,24)) if t%2 else np.sort(rng.normal(3,.5,24))
            st=int(5*C); out.append([second(P(y,rim(T,1.02,.8,M,int(M*st*(1 if kind=='good' else 1.5))))) for M in(24,36)])
        out=np.array(out); print('%-12s contrast %-4g second/first eigenvalue, 24 contacts, waves 24 -> 36:'%(kind,C),' '.join('%.1e->%.1e'%tuple(o) for o in out))
