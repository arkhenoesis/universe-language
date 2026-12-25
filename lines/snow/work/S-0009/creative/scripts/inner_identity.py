# The growth formula with contacts left behind inside. Even sheet (conductance s) of radius e^(u/s'), inner contacts fixed, one of them (p) as sink.
# Claim: d/du G^p(x,y) = - integral T g_x g_y dz + (same number for all pairs), g = d/dz G^p, for pairs inside-inside, inside-rim, rim-rim.
import numpy as np
s=1.7;zi=np.array([.30+.1j,-.42+.2j,.15-.5j]);M=2048;w=np.arange(M)*2*np.pi/M
g0=lambda z,y,R:-(np.log(abs(z-y))+np.log(abs(1-z*np.conj(y)/R**2)))/(2*np.pi*s)        # disc of radius R, sink spread on the rim, up to f+f
def Gp(x,y,p,R):return g0(x,y,R)-g0(x,p,R)-g0(p,y,R)-np.log(1-abs(p)**2/R**2)/(2*np.pi*s)     # last: own mirror part of p
# growth variable u: T=s^2 on w in [0,2pi) and dR/R = s du
h=1e-4;R=.93;p=zi[0];th=[.7,2.9]
pts=lambda R:[zi[1],zi[2],R*np.exp(1j*th[0]),R*np.exp(1j*th[1])];names=["in1","in2","rim1","rim2"]
def dz(x):F=lambda t:Gp(x,R*np.exp(1j*t),p,R);return F
half=(np.arange(M)+.5)*2*np.pi/M
base=None
for i in range(4):
    for j in range(i):
        a,b=pts(R*np.exp(s*h)),pts(R*np.exp(-s*h));L=(Gp(a[i],a[j],p,R*np.exp(s*h))-Gp(b[i],b[j],p,R*np.exp(-s*h)))/(2*h)
        res=[]
        for q in(i,j):
            x=pts(R)[q];z=R*np.exp(1j*w);gz=lambda v:(1/(-2*np.pi*s))*np.real(1j*z/(z-v)+(-1j*np.conj(z)*v/R**2)/(1-np.conj(z)*v/R**2))
            if q>=2:                                                      # rim point: principal value by a grid half a step off
                sh=th[q-2];res.append(("rim",sh))
            else:res.append(("in",x))
        # integral by a grid that is half a step away from both rim points: take z = th+(k+1/2)step only if one rim point; two: Fourier
        n=np.arange(1,900)
        def four(q):                                                     # Fourier sine/cos data of g_q in z, exact
            x=pts(R)[q];r=abs(x)/R;t=np.angle(x);P=abs(p)/R;tp=np.angle(p);return -(1/(np.pi*s))*1j*(-(r**n)*np.exp(-1j*n*t)+(P**n)*np.exp(-1j*n*tp))
        A,B=four(i),four(j);c=.9995**(n**1.0) if 0 else 1;I=np.pi*np.real(A*np.conj(B))
        k=(n<700)*1.;ces=np.where((i>=2)&(j>=2),(1-n/900)**3,1.);S=(I*ces).sum();d=L+s*s*S;base=d if base is None else base;print("%4s-%-4s d/du G %+.6f  -int T g g %+.6f  difference %+.6f"%(names[j],names[i],L,-s*s*S,d))
