"""Critic 2, S-0009: identity (3) of proof.md, step 4, on UNEVEN sheets. Not derived from orchestrator/grow.py or the creative scripts.
Sheet in growth coordinates: F_uu + d_w(T F_w) = 0. Inside u < 0: T = s0^2 (even core). Ring 0 < u: T = TB(w), uneven; so at u = U the rim conductance is sqrt(TB(w)).
Solved without steps in u: in the ring the equation separates; eigenfunctions of -(TB f')' = lam^2 f; the core enters as a reflection matrix, damped like exp(-2 lam U).
Kernel G = sum f_j(x) f_j(y)/lam_j (its log singularity in closed form) + smooth correction.
LEFT side of (3): d/du <a,P_u a> by central differences of independently solved sheets of size U-h, U+h (h, h/2, extrapolated). Formula (1) is not used.
RIGHT side: integrals over grids of N points, z on the points half way between (principal values become plain sums). N = 100..1600; limit by extrapolation.
Run: identity3.py [case]"""
import numpy as np, sys, time
from scipy.linalg import eigh
t0=time.time(); PI=np.pi
class Ring:
    def __init__(S,sig,s0,J=700,small=90):
        """sig(w) = sqrt(TB) on the ring. Coordinate s with dw = sig ds; psi = sqrt(sig) f obeys -psi'' + V psi = lam^2 psi, V = (sqrt sig)''/sqrt sig (derivatives in s)."""
        S.sig=sig; n=8192; w=np.arange(n)*2*PI/n; q=1/sig(w); c=np.fft.rfft(q)/n; S.Ls=2*PI*c[0].real; S.om=2*PI/S.Ls
        S.c=c[1:200]
        g=np.arange(n)*S.Ls/n; S.wg=S.w_of_s(g); r=np.sqrt(sig(S.wg)); k=np.fft.rfftfreq(n,1/n)*S.om; f=np.fft.rfft(r); f[1000:]=0
        V=np.fft.irfft(-k**2*f,n)/r; vh=np.fft.fft(V)/n
        # real basis: 1/sqrt L, sqrt(2/L) cos, sqrt(2/L) sin ; complex matrix first
        m=np.arange(-J,J+1); H=np.diag((S.om*m)**2).astype(complex); d=m[:,None]-m[None]; H+=vh[d%n]; H=(H+H.conj().T)/2
        lam2,Y=eigh(H); S.J=J; S.m=m; S.lam2=lam2
        S.zero=lam2[0]; lam=np.sqrt(lam2[1:]); Y=Y[:,1:]; S.lam=lam
        # inverse root minus the even one, as a matrix in waves (smooth: decays like m^-3)
        S.C=(Y/lam)@Y.conj().T; ev=np.where(m==0,0,1/np.maximum(np.abs(S.om*m),1e-30)); S.C-=np.diag(ev)
        # low eigenfunctions f_j as functions of w on the fine grid, for the core matrix
        S.k=small; S.Yl=Y[:,:small]; 
        # core: R0 = 1/(s0|p|) in waves of w.  matrix element <f_i, R0 f_j>_dw = sum_p conj(fi^) fj^ /(s0 |p|) * 2 pi
        nn=4096; ww=np.arange(nn)*2*PI/nn; F=S.f_low(S.s_of_w(ww)); Fh=np.fft.fft(F,axis=0)/nn; p=np.abs(np.fft.fftfreq(nn,1/nn)); p[0]=np.inf
        R0=2*PI*(Fh.conj().T/(s0*p))@Fh; L=lam[:small]; A=R0*L[None]; I=np.eye(small); S.rho=np.linalg.solve(I+A,A-I)
    def w_of_s(S,s):     # Newton on s(w) = int_0^w dw/sig
        w=np.array(s,float)*2*PI/S.Ls
        for _ in range(60):
            d=S.s_of_w(w)-s; w=w-d*S.sig(w)*.9
            if np.abs(d).max()<1e-13: break
        return w
    def s_of_w(S,w):
        j=np.arange(1,len(S.c)+1); w=np.asarray(w,float); e=np.exp(1j*np.outer(w,j)); return S.Ls*w/(2*PI)+2*((e-1)@(S.c/(1j*j))).real
    def f_low(S,s):      # f_j(w(s)) for j < small
        E=np.exp(1j*S.om*np.outer(s,S.m))/np.sqrt(S.Ls); return (E@S.Yl)/np.sqrt(S.sig(S.w_of_s(s)))[:,None]
    def df_low(S,s):     # d/ds of sqrt(sig) f only is not enough: derivative of f itself with respect to s, by the product rule
        E=np.exp(1j*S.om*np.outer(s,S.m))/np.sqrt(S.Ls); r=np.sqrt(S.sig(S.w_of_s(s))); return ((E*(1j*S.om*S.m))@S.Yl)/r[:,None]-(E@S.Yl)*(S.dr(s)/r**2)[:,None]
    def dr(S,s):         # d/ds sqrt(sig(w(s)))
        h=1e-4; f=lambda x:np.sqrt(S.sig(S.w_of_s(x))); return (8*(f(s+h)-f(s-h))-(f(s+2*h)-f(s-2*h)))/(12*h)
    def corr(S,U):       # R(U) = lam^-1 + M ,  M from the reflection
        L=S.lam[:S.k]; d=np.exp(-L*U); Z=d[:,None]*S.rho*d[None]; I=np.eye(S.k); M=(I+Z)@np.linalg.solve(I-Z,np.diag(1/L))-np.diag(1/L); S.asym=np.abs(M-M.conj().T).max(); return (M+M.conj().T)/2
    def prep(S,s,z):
        """grids s (points x) and z (points between); all pieces that do not depend on U."""
        e=lambda t:np.exp(1j*S.om*np.outer(t,S.m))/np.sqrt(S.Ls)
        Ex,Ez=e(s),e(z); rx=np.sqrt(S.sig(S.w_of_s(s))); rz=np.sqrt(S.sig(S.w_of_s(z))); lg=lambda D:-np.log(np.abs(2*np.sin(PI*D/S.Ls))+(D==0))/PI
        D=s[:,None]-s[None]; Dz=s[:,None]-z[None]
        S.Gxx=(lg(D)+((Ex@S.C)@Ex.conj().T).real)/np.outer(rx,rx)
        Hxz=lg(Dz)+((Ex@S.C)@Ez.conj().T).real; dH=1/np.tan(PI*Dz/S.Ls)/S.Ls+((Ex@S.C)@(Ez*(1j*S.om*S.m)).conj().T).real
        S.Gxz=Hxz/np.outer(rx,rz); S.dGxz=dH/np.outer(rx,rz)-Hxz/rx[:,None]*(S.dr(z)/rz**2)[None]
        S.fx,S.fz,S.dfz=S.f_low(s),S.f_low(z),S.df_low(z)
    def kernels(S,U,only_xx=False):
        M=S.corr(U); A=S.fx@M; Gx=S.Gxx+(A@S.fx.conj().T).real; 
        if only_xx: return Gx
        return Gx,S.Gxz+(A@S.fz.conj().T).real,S.dGxz+(A@S.dfz.conj().T).real      # last: derivative in s at z
def lhs(S,N,U,a,h):
    s=np.arange(N)*S.Ls/N; wt=S.sig(S.w_of_s(s))*S.Ls/N
    def Q(u):
        P=np.exp(-2*PI*S.kernels(u,True)); np.fill_diagonal(P,0); q=a*wt; return q@P@q
    d=lambda h:(Q(U+h)-Q(U-h))/(2*h); return (4*d(h/2)-d(h))/3
def rhs(S,N,U,a):
    s=np.arange(N)*S.Ls/N; z=s+S.Ls/N/2; sx,sz=S.sig(S.w_of_s(s)),S.sig(S.w_of_s(z)); H=S.Ls/N; q=a*sx*H
    Gx,Gz,dG=S.kernels(U); P=np.exp(-2*PI*Gx); np.fill_diagonal(P,0); Pz=np.exp(-2*PI*Gz)
    v=q[:,None]*dG; c=v.sum(0)                              # v = a(x) G_s(x,z);  g_x(z) dz-weights: T g g dw = sig * G_s G_s ds
    bPb=np.einsum('ij,ij->j',v,P@v)-2*c*(v*Pz).sum(0)       # weight b_z = a g - c delta_z , P(z,z) = 0
    Pa=q@Pz; k=np.fft.fftfreq(N,1/N)*S.om; k[N//2]=0; dPa=np.fft.ifft(1j*k*np.fft.fft(Pa)).real
    one=q@P@q; two=2*PI*(sz*bPb).sum()*H; three=-2*(sz*c*dPa).sum()*H
    return one,two,three
cases={
 'mild':   (lambda w:1.3+.15*np.cos(w)+.1*np.sin(2*w),1.2,.4),
 'strong': (lambda w:np.exp(.45+.35*np.cos(w-.4)+.2*np.sin(2*w)),1.1,.3),
 'below1': (lambda w:np.exp(.1+.3*np.cos(w)+.15*np.sin(3*w)),1.5,.3),
 'even':   (lambda w:1.4+0*w,1.1,.4)}
if __name__=='__main__':
    for nm in (sys.argv[1:] or cases):
        sig,s0,U=cases[nm]; S=Ring(sig,s0); w=np.linspace(0,2*PI,2000); print('CASE %s: rim conductance %.3f..%.3f, core %.2f, ring thickness U=%.2f; zero eigenvalue %.1e'%(nm,sig(w).min(),sig(w).max(),s0,U,S.zero),flush=True)
        for seed in (1,2,3):
            rng=np.random.default_rng(seed); co=rng.normal(size=(2,4))/np.arange(1,5); fa=lambda w:sum(co[0,j]*np.cos((j+1)*w)+co[1,j]*np.sin((j+1)*w) for j in range(4)); out=[]
            for N in (100,200,400,800,1600):
                if N==1600 and seed>1: continue
                s=np.arange(N)*S.Ls/N; S.prep(s,s+S.Ls/N/2); a=fa(S.w_of_s(s)); l=lhs(S,N,U,a,.02); r=rhs(S,N,U,a); out.append((N,l,r))
                print('  weight %d N=%4d  left %+.8f  right %+.8f = %+.5f %+.5f %+.5f   gap/size %+.2e'%(seed,N,l,sum(r),*r,(l-sum(r))/max(map(abs,r))),' asym %.0e  %.0fs'%(S.asym,time.time()-t0),flush=True)
            g=np.array([l-sum(r) for _,l,r in out])/max(map(abs,out[-1][2])); d=np.diff(g); ra=d[-2]/d[-1]; lim=g[-1]+d[-1]/(ra-1); ra2=d[-3]/d[-2]; lim2=g[-2]+d[-2]/(ra2-1)
            print('     order of the gap %.2f; extrapolated gap/size %+.1e (one level earlier %+.1e)'%(np.log2(ra),lim,lim2),flush=True)
