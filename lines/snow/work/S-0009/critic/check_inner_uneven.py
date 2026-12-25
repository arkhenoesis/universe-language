"""Critic 2. Law and growth formula with two or more INNER contacts on sheets uneven in both directions. Own method.
Even core (unit disc, conductance s), ring u in [0,U] around it with T = sigma^2(u,w). F_uu = A F, A = -d T d in waves |m| <= M.
The ring is integrated from OUTSIDE IN (K' = K^2 - A, K(U) = 0: what the ring takes from the core), then joined to the closed formulas of the core.
So the inner numbers never use the growth formula (b). Rim-rim numbers: from inside out (grow.py of the orchestrator, already checked against my identity3.py).
Gauge: sink spread evenly over w, mean of G on the rim 0."""
import sys,time;sys.path.insert(0,'../orchestrator')
import numpy as np
from itertools import combinations
from grow import rim
def ringK(T,U,M,steps):
    m=np.arange(-M,M+1);nx=8*M;x=2*np.pi*np.arange(nx)/nx;n=len(m)
    def A(v): t=np.fft.fft(T(v,x))/nx;return np.multiply.outer(m,m)*t[(m[:,None]-m[None,:])%nx]
    h=U/steps;K=np.zeros((n,n),complex);Ks=[K];f=lambda K,A:-(K@K-A)          # backwards in u
    AA=[A(U-i*h/2) for i in range(2*steps+1)]
    for i in range(steps):
        a=f(K,AA[2*i]);b=f(K+h/2*a,AA[2*i+1]);c=f(K+h/2*b,AA[2*i+1]);d=f(K+h*c,AA[2*i+2]);K=K+h/6*(a+2*b+2*c+d);Ks.append(K)
    Ks=Ks[::-1];Y=np.eye(n,dtype=complex);H=2*h                                 # F_u = -K F outwards, step 2h
    for i in range(0,steps,2):
        a=-Ks[i]@Y;b=-Ks[i+1]@(Y+H/2*a);c=-Ks[i+1]@(Y+H/2*b);d=-Ks[i+2]@(Y+H*c);Y=Y+H/6*(a+2*b+2*c+d)
    return m,Ks[0],Y
def inner(X,s,U,m,K,Y):
    """X: complex points in the unit disc. returns G(inner,inner) and wave coefficients of G(x_i,.) on the rim"""
    n=len(X);G0=np.zeros((n,n))
    for i,j in combinations(range(n),2): G0[i,j]=G0[j,i]=-(np.log(abs(X[i]-X[j]))+np.log(abs(1-X[i]*np.conj(X[j]))))/(2*np.pi*s)
    k=np.abs(m);q=m!=0;v=np.zeros((n,len(m)),complex)                       # -ln|z-x|/(pi s) = sum r^k/(k pi s) cos k(w-th)
    for i in range(n): v[i,q]=abs(X[i])**k[q]*np.exp(-1j*m[q]*np.angle(X[i]))/(2*np.pi*s*k[q])
    R0=np.diag(np.where(q,1/(s*np.maximum(k,1)),0));J=np.linalg.solve(np.eye(len(m))+K@R0,K@v.T)
    F=v.T-R0@J;return G0-2*np.pi*(v.conj()@J).real+U/(2*np.pi),(Y@F)
def hmean(k):
    # the split-off log part has a mean over the rim, h(x)+h(y); it must go out, else rim and inner contacts have different gauges
    n=2048;c=np.fft.fft(k(2*np.pi*np.arange(n)/n))/n;j=np.arange(1,400);return lambda y:2*(np.exp(1j*np.outer(np.atleast_1d(y),j))@(c[j]/(2*j))).real/(2*np.pi)
def table(X,y,s,U,D,parts=False):
    (m,K,Y),(mr,E,k)=D;Gi,V=inner(X,s,U,m,K,Y);a=len(X);b=len(y);G=np.zeros((a+b,a+b));G[:a,:a]=Gi
    W=np.exp(1j*np.outer(y,m));G[a:,:a]=(W@V).real;G[:a,a:]=G[a:,:a].T
    W=np.exp(1j*np.outer(y,mr));g=(W@E@W.conj().T).real/(2*np.pi);r=np.abs(2*np.sin((y[:,None]-y[None])/2));np.fill_diagonal(r,1);kk=k(y)
    G[a:,a:]=g-(kk[:,None]+kk[None])/(2*np.pi)*np.log(r);h=hmean(k)(y);G[a:,a:]-=h[:,None]+h[None];P=np.exp(-2*np.pi*G);np.fill_diagonal(P,0);return (G,V,m) if parts else P
def second(P):
    d=1/np.sqrt(P.max(1));e=np.linalg.eigvalsh(P*d[:,None]*d[None]);return e[-2]/e[-1]
def data(T,s,U,M): return ringK(T,U,M,2*int(np.ceil(1.5*M*U*3))),rim(T,s,U,M,int(np.ceil(3*M*U*3)))
def ring(r,lo,hi,U,s,blend=True):
    c=r.normal(size=(4,3));w=r.uniform(0,6.28,(4,2))
    def T(u,x):
        z=sum(c[j,0]*np.cos((j+1)*x+w[j,0]+3*c[j,1]*u)*np.cos(5*(j+1)*u*c[j,2]+w[j,1]) for j in range(4));f=lo+(hi-lo)*.5*(1+np.tanh(1.3*z))
        e=np.clip(u/(.2*U),0,1);e=e*e*(3-2*e);return (s+(f-s)*e)**2
    return T
if __name__=='__main__':
    t0=time.time();r=np.random.default_rng(9)
    U=.5;s=1.3;T=ring(r,1.,2.4,U,s);X=np.array([.8,.55*np.exp(2j),.75*np.exp(4j),-.1+.2j]);y=np.array([.4,3.3])
    print("even sheet 1.3 against closed formula:",end=' ')
    D=data(lambda u,x:1.3**2+0*x,s,U,32);G,_,_=table(X,y,s,U,D,True);q=np.exp(-s*U);Z=np.r_[X*q,np.exp(1j*y)];H=np.array([[0 if i==j else -(np.log(abs(a-b))+np.log(abs(1-a*np.conj(b))))/(2*np.pi*s) for j,b in enumerate(Z)] for i,a in enumerate(Z)]);print("%.1e"%abs(G-H-np.diag(np.diag(G-H))).max())
    for M in(32,48):                                                              # growth formula: 4 inner; and rim point y0, inner x1,x2,p
        h=.001;tt=[table(X,y,s,U+e,data(T,s,U+e,M),True) for e in(-h,h)];G,V,m=table(X,y,s,U,data(T,s,U,M),True)
        x=2*np.pi*np.arange(2048)/2048;g=(np.exp(1j*np.outer(x,m))@(1j*m[:,None]*V)).real.T;TT=T(U,x)
        c=lambda G,a,p,b,d:G[a,b]-G[a,d]-G[p,b]+G[p,d]
        print("growth formula, uneven sheet, waves",M,"| four inner: difference quotient %.7f, formula %.7f"%((c(tt[1][0],0,3,1,2)-c(tt[0][0],0,3,1,2))/(2*h),-(TT*(g[0]-g[3])*(g[1]-g[2])).mean()*2*np.pi),
          "| three inner, one rim: %.7f"%((c(tt[1][0],0,3,1,4)-c(tt[0][0],0,3,1,4))/(2*h)),end=' ')
        # rim point y0: g_y(z) = d/dz G(y,z) has a pole; use operator form: integral T g_i d/dz G(y,.) = -( R (T g_i)' )(y)
        mr,E,k=rim(T,s,U,M,int(3*M*U*3));f=TT*(g[0]-g[3]);co=np.fft.fft(f)/2048
        z=np.linspace(0,2*np.pi,2048,endpoint=False);df=np.fft.ifft(1j*np.fft.fftfreq(2048,1/2048)*np.fft.fft(f)).real
        W=np.exp(1j*np.outer(np.r_[y[0]],mr));S=(W@E@(np.array([np.fft.fft(df)[int(a)%2048]/2048 for a in mr]))).real[0]
        # add the split-off log part: -(k(x)+k(y))/(2 pi) ln|2 sin|
        p=np.array([0 if a==0 else -1/(2*abs(a)) for a in mr]);cf=lambda f:np.array([np.fft.fft(f)[int(a)%2048]/2048 for a in mr])
        L=lambda f:(np.exp(1j*mr*y[0])@(p*cf(f))).real
        S+=-(k(y[:1])[0]*L(df)+L(k(z)*df))-(hmean(k)(z)*df).mean()*2*np.pi;print("formula %.7f"%(-(TT*(g[0]-g[3])*g[1]).mean()*2*np.pi-S),"(%.0f s)"%(time.time()-t0))
    # the law itself: sheets with least conductance 1, near the border; 2 to 4 inner and 0 to 4 rim contacts; control with a poorer ring
    for name,lo,hi,core in(('good 1.00-1.15, core 1.00',1.,1.15,1.),('good 1.0-3.0, core 1.05',1.,3.,1.05),('control 0.80-1.05, core 1.00',.8,1.05,1.)):
        n=bad=un=few=0;worst=-9;left=[]
        for sh in range(6):
            U=r.choice([.25,.5]);T=ring(r,lo,hi,U,core);DD=[data(T,core,U,M) for M in(20,28)];F=None
            for _ in range(150):
                a=r.integers(2,5);b=r.integers(max(0,4-a),5);X=np.sqrt(r.uniform(0,.9,a))*np.exp(1j*r.uniform(0,6.283,a));y=np.sort(r.uniform(0,6.283,b))
                if b>1 and min(np.diff(np.r_[y,y[0]+2*np.pi]))<.25: continue
                v,w=[second(table(X,y,core,U,D)) for D in DD];e=3*abs(v-w)+1e-12;n+=1;bad+=w>e;few+=(w>e and b<=3);un+=abs(w)<=e;
                if abs(w)<=e and lo>=1:                       # once more with more waves
                    F=F or [data(T,core,U,M) for M in(40,56)];left.append(tuple(second(table(X,y,core,U,D)) for D in F))
                worst=max(worst,w-e if w>e else w)
        print(name,'| tables',n,'broken',bad,'(with at most 3 rim contacts:',few,') unresolved',un,'again with 40, 56 waves:',[('%+.1e %+.1e'%t) for t in left],'largest second/first eigenvalue %+.2e'%worst,'(%.0f s)'%(time.time()-t0),flush=True)
